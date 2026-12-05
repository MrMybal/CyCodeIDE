#pragma once
#include <cymcp/insight.hpp>
#include <cymcp/core.hpp>
#include <memory>
#include <cstdlib>
#if CYMCP_INSIGHT_ENABLED
#include <CyInsightLib/CyInsight.hpp>
#endif
namespace cycode {
class ApplicationTrace {
#if CYMCP_INSIGHT_ENABLED
    std::unique_ptr<cyi::Session> session_;
#endif
public:
    ApplicationTrace() {
#if CYMCP_INSIGHT_ENABLED
        const auto* file=std::getenv("CYCODE_IDE_TRACE_FILE");
        if(file && *file) {
            auto session=std::make_unique<cyi::Session>();
            cyi::Config config;config.file=file;config.live=false;
            config.max_threads=128;config.events_per_thread=4096;
            std::string error;
            if(!session->Start(config,error))throw cymcp::Error("TraceUnavailable","Cannot start the application trace");
            session_=std::move(session);
        }
#endif
    }
    ~ApplicationTrace() {
#if CYMCP_INSIGHT_ENABLED
        if(session_)session_->Stop();
#endif
    }
};
}
