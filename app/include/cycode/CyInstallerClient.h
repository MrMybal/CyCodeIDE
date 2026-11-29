#pragma once
#include "cycode/Process.h"
#include <nlohmann/json.hpp>
#include <cstdint>
#include <memory>

namespace cycode {
// Process adapter only. Version selection, trust, payloads and rollback belong
// exclusively to the installed CyInstaller engine. Never searches PATH.
class CyInstallerClient {
  public:
    static constexpr const char *appId = "mrmybal.cycodeide";
    enum class Installation { development, unmanaged, repair, managed };
    struct Result {
        int code = -1;
        nlohmann::json value;
        std::string error;
        bool ok() const { return error.empty(); }
    };
    explicit CyInstallerClient(std::filesystem::path root);
    ~CyInstallerClient();
    CyInstallerClient(const CyInstallerClient &) = delete;
    Installation installation() const { return installation_; }
    const std::string &diagnostic() const { return diagnostic_; }
    const std::filesystem::path &configDirectory() const { return config_; }
    const std::filesystem::path &dataDirectory() const { return data_; }
    bool managed() const { return installation_ == Installation::managed; }
    Result run(const std::vector<std::string> &, const std::atomic<bool> * = nullptr) const;
    static Result parse(const ProcessResult &, bool startup = false);
    bool showWindow(bool rollback = false);
    bool windowRunning();
    void requireRepair(std::string diagnostic);
  private:
    std::filesystem::path root_, cli_, ui_, config_, data_;
    Installation installation_ = Installation::unmanaged;
    std::string diagnostic_;
    void *windowHandle_ = nullptr;
    int64_t windowPid_ = 0;
};
} // namespace cycode
