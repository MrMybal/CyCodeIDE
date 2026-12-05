#pragma once
#include "cycode/CyInstallerClient.h"
#include <cycode/Automation.h>
#include <cycode/Paths.h>
#include <algorithm>
#include <iostream>
#include <cstdlib>

namespace cycode {
// Keep the public Core CLI; the IDE supplies only its installation's data root.
inline int runHostCli(std::vector<std::string> arguments, const std::filesystem::path &installation) {
    try {
        if(arguments.size()>1 && arguments[1]=="--sdk")arguments.erase(arguments.begin()+1);
        if(std::find(arguments.begin(),arguments.end(),"--data-dir")==arguments.end()) {
            CyInstallerClient client(installation);
            if(client.installation()==CyInstallerClient::Installation::repair)
                throw std::runtime_error(client.diagnostic());
            arguments.insert(arguments.end(),{"--data-dir",pathUtf8(client.dataDirectory()/"jobs")});
        }
        const bool configured=std::any_of(arguments.begin(),arguments.end(),[](const auto& arg){
            return arg=="--mcp-documentation" || arg=="--mcp-documentation-defaults" || arg=="--no-mcp-documentation";
        }) || std::getenv("CYCODE_MCP_DOCUMENTATION") || std::getenv("CYCODE_MCP_NO_DOCUMENTATION");
        const auto index=installation/"app/assistant-documentation.json";
        if(!configured && std::filesystem::is_regular_file(index))
            arguments.insert(arguments.end(),{"--mcp-documentation",pathUtf8(index)});
        return automation::runCli(arguments);
    } catch(const std::exception &error) {
        std::cerr<<"CyCodeIDE CLI: "<<error.what()<<'\n';return 1;
    }
}
}
