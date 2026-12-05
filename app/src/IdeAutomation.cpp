#include "cycode/IdeAutomation.h"
#include "cycode/McpAccess.h"
#include <cycode/AtomicFile.h>
#include <cycode/Paths.h>
#include <cycode/NativeFileLease.h>
#include <algorithm>
#include <fstream>
#include <cymcp/insight.hpp>

namespace cycode {
namespace {
std::string documentationUri(const std::filesystem::path& file) {
    const auto text=pathUtf8(std::filesystem::absolute(file).lexically_normal());
    std::string uri="file://";if(text.empty() || text.front()!='/')uri+='/';
    constexpr char hex[]="0123456789ABCDEF";
    for(unsigned char c:text) {
        if(c=='\\')c='/';
        if((c>='a'&&c<='z')||(c>='A'&&c<='Z')||(c>='0'&&c<='9')||c=='/'||c==':'||c=='-'||c=='_'||c=='.'||c=='~')uri+=char(c);
        else{uri+='%';uri+=hex[c>>4];uri+=hex[c&15];}
    }
    return uri;
}
}

struct IdeAutomation::Impl {
    struct Request {
        std::string method;
        Json arguments;
        cymcp::CallContext context;
        std::promise<Json> result;
    };
    std::mutex mutex;
    std::deque<std::shared_ptr<Request>> requests;
    std::atomic_bool stopping{false};
    std::filesystem::path file, history;
    std::unique_ptr<NativeFileLease> slotLease;
    std::unique_ptr<automation::Host> host;
    std::unique_ptr<cymcp::McpServer> mcp;
    std::shared_ptr<cymcp::Registry> assistantTools;
    std::atomic_uint64_t chatRequest{0};
    std::unique_ptr<cymcp::LocalHttpServer> reader, editor;
    Json connection;
    bool published=false;

    Json enqueue(const std::string& method, const Json& arguments, const cymcp::CallContext& context) {
        auto request=std::make_shared<Request>();
        request->method=method;request->arguments=arguments;request->context=context;
        auto result=request->result.get_future();
        {
            std::lock_guard lock(mutex);
            if(stopping)throw cymcp::Error("Unavailable","The IDE instance is closing");
            if(requests.size()>=128)throw cymcp::Error("Busy","The IDE command queue is full");
            requests.push_back(request);
        }
        // Cancellation is checked by the UI immediately before execution. Once
        // execution starts, return its actual receipt, even if cancellation races.
        return result.get();
    }
    void stop() {
        if(stopping.exchange(true))return;
        std::deque<std::shared_ptr<Request>> pending;
        {std::lock_guard lock(mutex);pending.swap(requests);}
        for(auto& request:pending)request->result.set_exception(std::make_exception_ptr(
            cymcp::Error("Unavailable","The IDE instance is closing; the action was not executed")));
        if(mcp)mcp->cancel_all();
        if(host)host->stop();
        if(reader)reader->stop();
        if(editor)editor->stop();
        if(published)try {
            std::error_code ignored;
            if(!std::filesystem::is_symlink(file,ignored) && std::filesystem::is_regular_file(file,ignored) && std::filesystem::file_size(file,ignored)<=65536) {
                std::ifstream input(file,std::ios::binary);
                const auto existing=Json::parse(input,nullptr,false);
                if(existing==connection)std::filesystem::remove(file,ignored);
            }
        }catch(...){/* Preserve a changed descriptor rather than removing another owner's file. */}
    }
    ~Impl(){stop();}
};

IdeAutomation::IdeAutomation(const std::filesystem::path& nativeDescriptor,
    const std::filesystem::path& catalogue,const std::filesystem::path& state,
    const std::filesystem::path& descriptor,const Json& preferences):impl_(std::make_unique<Impl>()) {
    auto& runtime=*impl_;runtime.file=descriptor;
    cymcp::private_directory(state);
    // A stable free slot preserves completed jobs/history across restarts while
    // independent windows never share a live scheduler or conversation file.
    std::filesystem::path selected;
    for(unsigned slot=0;slot<64;++slot) {
        auto candidate=state/"slots"/std::to_string(slot);cymcp::private_directory(candidate);
        auto lease=std::make_unique<NativeFileLease>(candidate/"window.lock");
        if(lease->acquired()){selected=candidate;runtime.slotLease=std::move(lease);break;}
    }
    if(selected.empty())throw cymcp::Error("Busy","All IDE automation slots have a live owner");
    runtime.history=selected/"conversations";
    automation::Options options;options.state=selected/"jobs";options.catalogue=catalogue;
    options.profile="compact";
#ifdef CYMCP_HAS_CODE_MODE
    options.codeMode=preferences.value("codeMode",true);
#endif
    const bool documentation=preferences.value("documentation",true);
    if(documentation) {
        const auto configured=preferences.value("documentationIndex",std::string{});
        automation::configureDocumentation(options,configured.empty()
            ? catalogue.parent_path()/"assistant-documentation.json" : utf8Path(configured));
        if(configured.empty())for(auto& link:options.gateway.documentation)
            if(link.format=="cydoc")link.uri=documentationUri(catalogue.parent_path()/"Documentation/Documentation.html")+"#/"+link.language+"/overview";
    }
    options.codeModeOptions.workers=1; // UI effects are serialized by the application's queue.

    options.localAccessProfile=mcpAccessProfile(preferences);
    const auto access=cymcp::local_access_settings(options.localAccessProfile);
    const auto enabled=preferences.value("enabled",true);
    options.gateway.inline_bytes=std::clamp(preferences.value("inlineBytes",16384),1024,1024*1024);
    options.gateway.resources.result_ttl=std::chrono::seconds(std::clamp(preferences.value("resultTtlSeconds",300),30,86400));
    options.cacheTtl=std::chrono::milliseconds(std::clamp(preferences.value("cacheTtlMs",30000),0,300000));
    auto size=[&](const char* key,std::size_t value,std::size_t low,std::size_t high){return std::clamp(preferences.value(key,value),low,high);};
    options.gateway.resources.chunk_bytes=size("chunkBytes",32768,1024,1024*1024);
    options.gateway.resources.max_stored_bytes=size("resultMemoryBytes",64ULL*1024*1024,1024*1024,1024ULL*1024*1024);
    options.gateway.resources.max_disk_bytes=size("resultDiskBytes",1024ULL*1024*1024,16ULL*1024*1024,8ULL*1024*1024*1024);
    options.jobDiskBytes=size("jobDiskBytes",1024ULL*1024*1024,16ULL*1024*1024,8ULL*1024*1024*1024);
    options.jobRamBytes=size("jobRamBytes",512ULL*1024*1024,16ULL*1024*1024,8ULL*1024*1024*1024);
    options.workers=size("workers",4,1,8);options.queueCapacity=size("queueCapacity",128,1,1024);
    options.notifications=preferences.value("notifications",false);
    if(preferences.value("diskResults",false))options.spoolDirectory=selected/"results";
    if(preferences.value("telemetry",false))options.telemetryFile=selected/"performance.jsonl";
    auto native=automation::nativeEndpoint(nativeDescriptor);
    runtime.host=std::make_unique<automation::Host>([this,native](const std::string& method,const Json& p,const cymcp::CallContext& c){
        if(method.starts_with("ide."))return impl_->enqueue(method,p,c);
        return native(method,p,c);
    },options);
    runtime.host->addPrincipal("ide-read",{});
    permissions(false,false);
    runtime.mcp=runtime.host->mcpServer("CyCodeIDE");
    runtime.assistantTools=std::make_shared<cymcp::Registry>(cymcp::Policy::allow_all());
    // Core owns the categorized gateway and retained results. Chat forwards through
    // its in-process MCP adapter, preserving the original principal/cancellation.
    runtime.mcp->handle({{"jsonrpc","2.0"},{"id","chat-init"},{"method","initialize"},
        {"params",{{"protocolVersion","2025-11-25"},{"capabilities",Json::object()},
        {"clientInfo",{{"name","CyCodeIDE chat"},{"version",CYCODE_IDE_VERSION}}}}}});
    const auto tools=runtime.mcp->handle({{"jsonrpc","2.0"},{"id","chat-schema"},{"method","tools/list"}}).at("result").at("tools");
    for(const auto& definition:tools) {
        cymcp::Operation op;
        op.name=definition.at("name");op.description=definition.value("description",std::string{});
        op.input_schema=definition.at("inputSchema");
        op.output_schema=definition.value("outputSchema",Json::object());
        op.read_only=definition.value("annotations",Json::object()).value("readOnlyHint",false);
        op.handler=[this,name=op.name](const Json& args,const cymcp::CallContext& actor)->Json {
            CYMCP_INSIGHT_SCOPE("CyCodeIDE.Assistant/ToolCall");
            actor.cancellation.check();
            auto reply=impl_->mcp->handle({{"jsonrpc","2.0"},{"id",++impl_->chatRequest},
                {"method","tools/call"},{"params",{{"name",name},{"arguments",args}}}},actor);
            if(reply.contains("error"))throw cymcp::Error("McpError","The Core MCP adapter rejected the request");
            const auto& result=reply.at("result");
            if(result.value("isError",false)) {
                const auto failure=Json::parse(result.at("content").at(0).at("text").get<std::string>());
                throw cymcp::Error(failure.value("code","ToolError"),failure.value("message","The operation failed"));
            }
            return result.contains("structuredContent")?result.at("structuredContent"):
                Json::parse(result.at("content").at(0).at("text").get<std::string>());
        };
        runtime.assistantTools->add(std::move(op));
    }
    auto endpoint=[this](const std::string& role){
        return [this,role](const Json& input,const cymcp::CallContext& incoming)->Json {
            auto actor=incoming;actor.principal=role;
            if(input.contains("jsonrpc"))return impl_->mcp->handle(input,actor);
            try {
                return {{"protocolVersion","1.0"},{"id",input.value("id",Json(nullptr))},
                    {"result",impl_->host->legacy(input.at("method"),input.value("params",Json::object()),actor)}};
            }catch(const cymcp::Error& error){
                auto failure=Json::parse(error.what(),nullptr,false);
                if(!failure.is_object() || !failure.contains("code") || !failure.contains("message"))
                    failure={{"code",error.code},{"message",error.what()}};
                return {{"id",input.value("id",Json(nullptr))},{"error",failure}};
            }catch(const std::exception&){
                return {{"id",input.value("id",Json(nullptr))},{"error",{{"code","InvalidRequest"},{"message","The automation request failed"}}}};
            }
        };
    };
    const auto readToken=enabled && access.require_token?cymcp::random_token(32):std::string{};
    const auto editToken=enabled && access.require_token?cymcp::random_token(32):std::string{};
    std::string read,edit;
    if(enabled) {
        auto server=[&](const std::string& credential,const std::string& role){
            const auto handler=endpoint(role);
            cymcp::LocalMcpEndpoint advertisement;
            advertisement.name="CyCodeIDE";
            // Match the SDK server/discover and initialize serverInfo version.
            advertisement.version=cymcp::version;
            advertisement.requires_token=[required=access.require_token]{return required;};
            // /mcp has its explicit handler; /v1 keeps the existing endpoint and
            // authentication. No workspace, credentials or tool schema is advertised.
            advertisement.handler=handler;
            if(access.require_token)return std::make_unique<cymcp::LocalHttpServer>(
                credential,handler,4,cymcp::provider_message_limit,std::move(advertisement));
            return std::make_unique<cymcp::LocalHttpServer>(
                cymcp::LocalHttpServer::UnauthenticatedLoopback{},handler,4,
                cymcp::provider_message_limit,std::move(advertisement));
        };
        runtime.reader=server(readToken,"ide-read");runtime.editor=server(editToken,"ide-edit");
        read="http://127.0.0.1:"+std::to_string(runtime.reader->start());
        edit="http://127.0.0.1:"+std::to_string(runtime.editor->start());
    }
    const auto url=[&](const std::string& base,const char* path){return base.empty()?std::string{}:base+path;};
    runtime.connection={{"protocol","cycode-core/1"},{"sdk","CyMCPSDK"},{"application","CyCodeIDE"},
        {"applicationVersion",CYCODE_IDE_VERSION},{"sdkVersion",cymcp::version},
        {"url",url(read,"/v1")},{"readUrl",url(read,"/v1")},{"editUrl",url(edit,"/v1")},
        {"mcpReadUrl",url(read,"/mcp")},{"mcpEditUrl",url(edit,"/mcp")},{"readToken",readToken},{"editToken",editToken},
        {"localAccessProfile",mcpAccessProfileId(options.localAccessProfile)},{"enabled",enabled},
        {"requireToken",access.require_token},{"controlOperations",access.control_operations},
        {"codeMode",options.codeMode},{"documentation",documentation}};
    AtomicFileOptions privateFile;privateFile.access=AtomicAccess::PrivateUser;
    writeFileAtomic(descriptor,runtime.connection.dump(2),privateFile);
    runtime.published=true;
}
IdeAutomation::~IdeAutomation()=default;
void IdeAutomation::stop(){impl_->stop();}
void IdeAutomation::permissions(bool edit,bool settings) {
    std::set<std::string> rights;
    if(edit)rights={"workspace.write","vcs.write","process.execute","plugins.execute"};
    if(settings)rights.insert("settings.write");
    impl_->host->addPrincipal("ide-edit",rights);impl_->host->addPrincipal("local",rights);
}
void IdeAutomation::drain(const std::function<Json(const std::string&,const Json&)>& handler) {
    for(unsigned count=0;count<8;++count) {
        std::shared_ptr<Impl::Request> request;
        {std::lock_guard lock(impl_->mutex);if(impl_->requests.empty())break;request=impl_->requests.front();impl_->requests.pop_front();}
        try{request->context.cancellation.check();request->result.set_value(handler(request->method,request->arguments));}
        catch(...){request->result.set_exception(std::current_exception());}
    }
}
std::shared_ptr<cymcp::Registry> IdeAutomation::registry() const{return impl_->assistantTools;}
std::shared_ptr<cymcp::ResourceRegistry> IdeAutomation::resources() const{return impl_->host->resources();}
Json IdeAutomation::descriptor() const{return impl_->connection;}
const std::filesystem::path& IdeAutomation::historyDirectory() const{return impl_->history;}
} // namespace cycode
