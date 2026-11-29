#include "cycode/HostCli.h"

int cycodeideCoreCliMain(int argc, char **argv);
int main(int argc, char **argv) {
    std::vector<std::string> arguments;
    bool sdk = false;
    for(int i=0;i<argc;++i) {
        arguments.emplace_back(argv[i]);
        const auto &value=arguments.back();
        if(i && (value=="--sdk" || value=="--mcp" || value=="--sdk-download" || value=="--help" || value=="-h"))sdk=true;
    }
    if(!sdk)return cycodeideCoreCliMain(argc,argv);
    return cycode::runHostCli(std::move(arguments),std::filesystem::read_symlink("/proc/self/exe").parent_path());
}
