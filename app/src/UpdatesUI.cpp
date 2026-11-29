#include "cycode/Application.h"
#include <SDL3/SDL.h>
#include <chrono>

namespace cycode {
bool Application::applicationUpdatePending() const {
    return installerFuture_.valid() || (installer_ && installer_->windowRunning());
}
void Application::installerRequest(std::vector<std::string> arguments,std::string operation) {
    if(smoke_ || testSession_ || applicationUpdatePending() || !installer_ || !installer_->managed())return;
    updateError_.clear();updateNotice_.clear();
    if(operation=="check")installerResult_=nullptr;
    installerOperation_=std::move(operation);
    installerCancellation_=std::make_shared<std::atomic<bool>>(false);
    const auto client=installer_;const auto cancel=installerCancellation_;
    installerFuture_=std::async(std::launch::async,[client,cancel,arguments=std::move(arguments)] {return client->run(arguments,cancel.get());});
}
void Application::initializeApplicationUpdates() {
#ifndef CYCODE_IDE_ENABLE_UPDATES
    return;
#endif
    if(smoke_ || testSession_ || applicationUpdatePending() || !installer_ || !installer_->managed())return;
    installerInitializationAttempted_=true;installerInitialized_=false;
    updateError_.clear();installerOperation_="initialize";
    installerCancellation_=std::make_shared<std::atomic<bool>>(false);
    const auto client=installer_;const auto cancel=installerCancellation_;
    const bool migrate=!installerPreferencesMigrated_,automatic=checkUpdatesAtStartup_;
    const bool migrateAutomatic=migrate && legacyUpdateCheckChoice_;
    const auto skipped=skippedUpdate_;
    installerFuture_=std::async(std::launch::async,[client,cancel,migrate,migrateAutomatic,automatic,skipped] {
        auto result=client->run({"confirm"},cancel.get());if(!result.ok())return result;
        if(migrate) {
            if(migrateAutomatic) {
                result=client->run({"config","set","auto_check",automatic?"true":"false"},cancel.get());if(!result.ok())return result;
            }
            if(!skipped.empty()) {
                result=client->run({"skip","--version",skipped},cancel.get());if(!result.ok())return result;
            }
        }
        return client->run({"config","get","auto_check"},cancel.get());
    });
}
void Application::checkApplicationUpdates(bool manual) {
    if(manual)showPanel("Application updates","updates");
#ifndef CYCODE_IDE_ENABLE_UPDATES
    updateNotice_=tr("Updates are unavailable in this development build.");return;
#endif
    if(!installerInitialized_)return;
    // CyInstaller alone interprets channels, skipped versions and the interval.
    installerRequest(manual?std::vector<std::string>{"check"}:std::vector<std::string>{"check","--auto"},"check");
}
void Application::openApplicationUpdateWindow() {
    if(smoke_ || testSession_ || applicationUpdatePending() || !installerInitialized_)return;
    if(!installer_ || !installer_->showWindow())updateError_=tr("Cannot open CyInstaller. Repair this installation or use the verified offline setup.");
    else {installerWindowObserved_=true;updateNotice_=tr("CyInstaller is open. Save your documents when it requests normal closure; Later keeps the IDE open.");}
}
void Application::updateApplicationUpdates() {
#ifndef CYCODE_IDE_ENABLE_UPDATES
    return;
#endif
    if(smoke_ || testSession_ || !installer_ || !installer_->managed())return;
    if(installerWindowObserved_ && !installer_->windowRunning() && !installerFuture_.valid()) {
        installerWindowObserved_=false;installerRequest({"config","get","auto_check"},"auto_check");
    }
    if(!installerInitializationAttempted_ && ImGui::GetTime()-updateStartupTime_>=1.5)initializeApplicationUpdates();
    if(installerFuture_.valid() && installerFuture_.wait_for(std::chrono::seconds(0))==std::future_status::ready) {
        try {
            const auto result=installerFuture_.get();
            if(!result.ok()) {updateError_=result.error;showPanel("Application updates","updates");}
            else if(installerOperation_=="initialize") {
                installerInitialized_=true;installerPreferencesMigrated_=true;
                checkUpdatesAtStartup_=result.value.at("value").get<bool>();saveSettings();
                if(!updatedFrom_.empty())cyui::notify(tr("Application updated. Startup confirmed."),cyui::Tone::success);
            } else if(installerOperation_=="auto_check") {
                checkUpdatesAtStartup_=result.value.at("value").get<bool>();saveSettings();
            } else if(installerOperation_=="reset_skip") {skippedUpdate_.clear();saveSettings();}
            else if(installerOperation_=="check") {
                installerResult_=result.value;
                if(result.code==100 || result.code==102) {
                    showPanel("Application updates","updates");
                    cyui::notify(tr("Application update available"),cyui::Tone::info);
                }
            }
        } catch(const std::exception &e) {updateError_=e.what();showPanel("Application updates","updates");}
        installerOperation_.clear();
    }
    if(installerInitialized_ && !updateStartupChecked_ && !applicationUpdatePending()) {
        updateStartupChecked_=true;
        if(checkUpdatesAtStartup_ && !quitRequested_)checkApplicationUpdates(false);
    }
}
// CyInstaller requests WM_CLOSE only after an update is accepted. SDL routes it
// through requestQuit(), the normal save/discard dialogs and this final gate.
// Never launch/apply a second updater here or force another IDE instance closed.
bool Application::finishQuit() {return true;}
void Application::applicationUpdatesContent() {
    cyui::textDim("CyCodeIDE %s | CyInstaller",CYCODE_IDE_VERSION);
#ifndef CYCODE_IDE_ENABLE_UPDATES
    cyui::callout(cyui::Tone::neutral,tr("Updates are unavailable in this development build."));
    return;
#endif
    if(!installer_ || !installer_->managed()) {
        const bool development=installer_ && installer_->installation()==CyInstallerClient::Installation::development;
        cyui::callout(cyui::Tone::neutral,tr(development?"Automatic updates are disabled in a development checkout.":
            "Install or repair CyCodeIDE with the verified CyInstaller setup to enable managed updates."));
        if(installer_ && !installer_->diagnostic().empty())ImGui::TextWrapped("%s",installer_->diagnostic().c_str());
        if(cyui::button(tr("Open GitHub Releases")))SDL_OpenURL("https://github.com/MrMybal/CyCodeIDE/releases");
        cyui::textDim("%s",tr("For the first migration, choose a separate empty folder and preserve the old data backup."));
        return;
    }
    const bool pending=applicationUpdatePending();
    if(!installerInitialized_ && !pending && cyui::button(tr("Retry CyInstaller initialization")))initializeApplicationUpdates();
    if(!installerInitialized_ && !pending && !updateError_.empty() && !skippedUpdate_.empty() &&
       cyui::button(tr("Discard incompatible legacy skipped version"))) {
        skippedUpdate_.clear();try {saveSettings();initializeApplicationUpdates();}
        catch(const std::exception &e) {updateError_=e.what();}
    }
    {
        cyui::ScopedDisabled disabled(pending || !installerInitialized_ || smoke_ || testSession_);
        if(cyui::button(tr("Check for updates")))checkApplicationUpdates(true);
        if(cyui::primaryButton(tr("Open CyInstaller update window")))openApplicationUpdateWindow();
        auto automatic=checkUpdatesAtStartup_;
        if(cyui::toggleSwitch(tr("Check for updates at startup"),&automatic))
            installerRequest({"config","set","auto_check",automatic?"true":"false"},"auto_check");
        if(cyui::button(tr("Reset skipped versions")))
            installerRequest({"config","set","skipped_versions",""},"reset_skip");
    }
    if(pending) {cyui::spinner("##cyinstaller");ImGui::SameLine();cyui::textDim("%s",tr("CyInstaller operation in progress..."));}
    if(installerFuture_.valid() && cyui::button(tr("Cancel update request")) && installerCancellation_)*installerCancellation_=true;
    if(!updateNotice_.empty())cyui::callout(cyui::Tone::neutral,updateNotice_.c_str());
    if(!updateError_.empty()) {cyui::callout(cyui::Tone::warning,tr("CyInstaller operation failed"));ImGui::TextWrapped("%s",updateError_.c_str());}
    if(installerResult_.is_object()) {
        if(installerResult_.value("offline",false))cyui::callout(cyui::Tone::warning,tr("Offline result from CyInstaller cache. A fresh online check has not succeeded."));
        if(installerResult_.value("cached",false))cyui::textDim("%s",tr("CyInstaller returned a cached observation."));
        ImGui::TextWrapped("%s",installerResult_.value("message",std::string{}).c_str());
        if(installerResult_.contains("latest_version"))cyui::textDim("%s",installerResult_["latest_version"].get<std::string>().c_str());
    }
    cyui::helpMarker(tr("CyInstaller manages channels, release notes, downloads, integrity checks, installation and rollback. Opening its window does not close the IDE."));
}
void Application::applicationUpdatesPanel() {
    panels_.try_emplace("updates",false);
    if(beginPanel("Application updates","updates")) {applicationUpdatesContent();ImGui::End();}
}
} // namespace cycode
