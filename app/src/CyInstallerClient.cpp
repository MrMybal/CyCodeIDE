#include "cycode/CyInstallerClient.h"
#include "cycode/Paths.h"
#include <fstream>
#include <cstdlib>
#include <sstream>
#ifdef _WIN32
#include <windows.h>
#else
#include <cerrno>
#include <spawn.h>
#include <sys/wait.h>
#include <unistd.h>
extern char **environ;
#endif

namespace cycode {
namespace {
using Json = nlohmann::json;
Json metadata(const std::filesystem::path &path) {
    if (!std::filesystem::is_regular_file(path) || std::filesystem::is_symlink(path) ||
        std::filesystem::file_size(path) > 256 * 1024)
        throw std::runtime_error("Missing or invalid CyInstaller installation metadata.");
    std::ifstream input(path);
    return Json::parse(input);
}
std::filesystem::path portablePath(const std::filesystem::path &root, const std::string &value) {
    const auto relative=utf8Path(value);
    if(relative.empty() || relative.is_absolute() || relative.has_root_name())
        throw std::runtime_error("Portable paths must be relative to this copy.");
    for(const auto &part:relative)if(part==".." || part==".")
        throw std::runtime_error("Portable paths cannot traverse directories.");
    const auto resolved=std::filesystem::weakly_canonical(root/relative);
    const auto local=resolved.lexically_relative(root);
    if(local.empty() || local=="." || *local.begin()=="..")
        throw std::runtime_error("A portable path escapes this copy.");
    return resolved;
}
#ifndef _WIN32
std::filesystem::path xdgDirectory(const char *variable, const char *fallback) {
    if(const auto value=std::getenv(variable);value && *value) {
        auto path=utf8Path(value);if(path.is_absolute())return path/"Cyberalien/CyCodeIDE-CyInstaller";
    }
    const auto home=std::getenv("HOME");
    if(!home || !*home || !utf8Path(home).is_absolute())throw std::runtime_error("Cannot resolve the user's XDG data directory.");
    return utf8Path(home)/fallback/"Cyberalien/CyCodeIDE-CyInstaller";
}
#endif
#ifdef _WIN32
// Windows argv quoting, not a shell command. UI launch deliberately survives
// normal application shutdown; synchronous CLI ownership stays in Core Process.
std::wstring quote(const std::wstring &arg) {
    std::wstring out=L"\"";size_t slashes=0;
    for (auto c:arg) {
        if(c==L'\\'){++slashes;continue;}
        out.append(c==L'"' ? slashes*2+1 : slashes,L'\\');slashes=0;out+=c;
    }
    out.append(slashes*2,L'\\');return out+L"\"";
}
#endif
}
CyInstallerClient::CyInstallerClient(std::filesystem::path root) : root_(std::filesystem::weakly_canonical(root)) {
#ifdef _WIN32
    cli_=root_/"_cyinstall/cyinstall.exe";ui_=root_/"_cyinstall/cyinstall-ui.exe";
#else
    cli_=root_/"_cyinstall/cyinstall";ui_=root_/"_cyinstall/cyinstall-ui";
#endif
    config_=root_/"data/settings";data_=root_/"data";
    if(std::filesystem::exists(root_/".git") || std::filesystem::is_regular_file(root_/"app/src/main.cpp")) {
        installation_=Installation::development;return;
    }
    if(!std::filesystem::exists(root_/"_cyinstall")) {
        for(auto p=root_.parent_path();!p.empty();) {
            if(std::filesystem::exists(p/".git")) {installation_=Installation::development;return;}
            const auto parent=p.parent_path();if(parent==p)break;p=parent;
        }
        return;
    }
    // A genuine portable receipt remains valid inside a user's Git workspace.
    installation_=Installation::repair;
    try {
        if(std::filesystem::is_symlink(root_/"_cyinstall"))throw std::runtime_error("The installed engine directory is redirected; repair is required.");
        const auto record=metadata(root_/"_cyinstall/app-install.json");
        const auto manifest=metadata(root_/"_cyinstall/cyinstaller.json");
        const bool portable=record.value("portable",false);
        const auto directory=utf8Path(record.at("install_dir").get<std::string>());
        if(record.at("app_id")!=appId || record.at("version")!=CYCODE_IDE_VERSION ||
           manifest.at("schema_version")!=1 || manifest.at("app").at("id")!=appId ||
           manifest.at("source").at("github")!="MrMybal/CyCodeIDE" ||
           (portable ? directory!="." : (!directory.is_absolute() || !std::filesystem::equivalent(root_,directory))))
            throw std::runtime_error("CyInstaller registration does not match this CyCodeIDE copy.");
        if(portable) {
            const auto marker=metadata(root_/"_cyinstall/portable.json");
            if(marker.value("portable_format",0)!=1 || marker.at("app_id")!=appId)
                throw std::runtime_error("Invalid CyCodeIDE portable marker.");
            config_=portablePath(root_,record.at("paths").at("config").get<std::string>());
            data_=portablePath(root_,record.at("paths").at("data").get<std::string>());
        } else {
#ifndef _WIN32
            if(std::filesystem::is_regular_file(root_/"_cyinstall/deb-install.json")) {
                config_=xdgDirectory("XDG_CONFIG_HOME",".config")/"config";
                data_=xdgDirectory("XDG_DATA_HOME",".local/share")/"data";
            } else
#endif
            {
                config_=utf8Path(record.at("paths").at("config").get<std::string>());
                data_=utf8Path(record.at("paths").at("data").get<std::string>());
                if(!config_.is_absolute() || !data_.is_absolute())
                    throw std::runtime_error("Installed configuration and data paths must be absolute.");
            }
        }
        if(config_.lexically_normal()==data_.lexically_normal())
            throw std::runtime_error("Configuration and data directories must be distinct.");
        if(!std::filesystem::is_regular_file(cli_) || !std::filesystem::is_regular_file(ui_) ||
           std::filesystem::is_symlink(cli_) || std::filesystem::is_symlink(ui_))
            throw std::runtime_error("The installed CyInstaller engine is missing. Repair this installation.");
        installation_=Installation::managed;
    } catch(const std::exception &e) {diagnostic_=e.what();}
}
CyInstallerClient::~CyInstallerClient() {
#ifdef _WIN32
    if(windowHandle_)CloseHandle(static_cast<HANDLE>(windowHandle_));
#else
    if(windowPid_>0)waitpid(static_cast<pid_t>(windowPid_),nullptr,WNOHANG);
#endif
}
void CyInstallerClient::requireRepair(std::string diagnostic) {
    installation_=Installation::repair;diagnostic_=std::move(diagnostic);
}
CyInstallerClient::Result CyInstallerClient::parse(const ProcessResult &process,bool startup) {
    Result result;result.code=process.exitCode;
    if(process.cancelled)result.error="CyInstaller request cancelled.";
    else if(process.timedOut)result.error="CyInstaller request timed out.";
    else if(process.truncated)result.error="CyInstaller response exceeded the output limit.";
    std::istringstream lines(process.output);std::string line;
    while(std::getline(lines,line)) {
        auto event=Json::parse(line,nullptr,false);
        if(event.is_object() && event.value("type",std::string{})=="result")result.value=std::move(event);
    }
    if(!result.error.empty())return result;
    if(!result.value.is_object() || !result.value.contains("code") ||
       !result.value["code"].is_number_integer() || result.value["code"]!=result.code) {
        result.error="CyInstaller ended without a valid final result (exit "+std::to_string(result.code)+").";
        if(!process.output.empty())result.error+="\n"+process.output.substr(process.output.size()>4096?process.output.size()-4096:0);
    } else if(result.code!=0 && result.code!=100 && result.code!=102 && !(startup && result.code==103))
        result.error=result.value.value("message",std::string("CyInstaller operation failed."));
    return result;
}
CyInstallerClient::Result CyInstallerClient::run(const std::vector<std::string> &arguments,const std::atomic<bool> *cancel) const {
    if(!managed())return {-1,{},"This installation requires a CyInstaller setup or repair."};
    std::vector<std::string> argv{pathUtf8(cli_),"--json"};argv.insert(argv.end(),arguments.begin(),arguments.end());
    const auto timeout=std::chrono::seconds(!arguments.empty() && arguments[0]=="check"?180:15);
    return parse(runProcess(argv,cli_.parent_path(),timeout,256*1024,cancel),
                 !arguments.empty() && arguments[0]=="startup");
}
bool CyInstallerClient::windowRunning() {
#ifdef _WIN32
    if(windowHandle_ && WaitForSingleObject(static_cast<HANDLE>(windowHandle_),0)==WAIT_OBJECT_0) {
        CloseHandle(static_cast<HANDLE>(windowHandle_));windowHandle_=nullptr;
    }
    return windowHandle_!=nullptr;
#else
    if(windowPid_>0) {
        const auto result=waitpid(static_cast<pid_t>(windowPid_),nullptr,WNOHANG);
        if(result>0 || (result<0 && errno==ECHILD))windowPid_=0;
    }
    return windowPid_>0;
#endif
}
bool CyInstallerClient::showWindow(bool rollback) {
    if(!managed() || windowRunning())return false;
#ifdef _WIN32
    const auto pid=GetCurrentProcessId();
#else
    const auto pid=getpid();
#endif
    std::vector<std::string> args{rollback?"startup":"update"};if(!rollback)args.push_back("ui");
    args.insert(args.end(),{"--wait-pid",std::to_string(pid),"--relaunch"});
#ifdef _WIN32
    auto command=quote(ui_.wstring());for(const auto &arg:args)command+=L" "+quote(utf8Path(arg).wstring());
    STARTUPINFOW startup{sizeof(startup)};PROCESS_INFORMATION process{};
    // Installed GUI: no shell or console, with an owned handle to prevent a
    // second window. Releasing the handle never terminates the updater.
    DWORD flags=CREATE_NEW_PROCESS_GROUP|CREATE_BREAKAWAY_FROM_JOB;
    BOOL ok=CreateProcessW(ui_.c_str(),command.data(),nullptr,nullptr,FALSE,flags,nullptr,ui_.parent_path().c_str(),&startup,&process);
    if(!ok && GetLastError()==ERROR_ACCESS_DENIED) {
        command=quote(ui_.wstring());for(const auto &arg:args)command+=L" "+quote(utf8Path(arg).wstring());
        ok=CreateProcessW(ui_.c_str(),command.data(),nullptr,nullptr,FALSE,CREATE_NEW_PROCESS_GROUP,nullptr,ui_.parent_path().c_str(),&startup,&process);
    }
    if(!ok)return false;
    CloseHandle(process.hThread);windowHandle_=process.hProcess;
#else
    std::vector<std::string> values{pathUtf8(ui_)};values.insert(values.end(),args.begin(),args.end());
    std::vector<char *> argv;for(auto &value:values)argv.push_back(value.data());argv.push_back(nullptr);
    posix_spawnattr_t attributes;posix_spawnattr_init(&attributes);
    posix_spawnattr_setflags(&attributes,POSIX_SPAWN_SETPGROUP);posix_spawnattr_setpgroup(&attributes,0);
    pid_t child=0;const int code=posix_spawn(&child,ui_.c_str(),nullptr,&attributes,argv.data(),environ);
    posix_spawnattr_destroy(&attributes);if(code)return false;windowPid_=child;
#endif
    return true;
}
} // namespace cycode
