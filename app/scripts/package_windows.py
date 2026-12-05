"""Prepare a complete payload, then delegate releases to CyInstaller.

Never install, launch a payload, publish a release or change GitHub Actions.
"""
import argparse
import hashlib
import importlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from stage_runtime import distribution_source_digest

ROOT = Path(__file__).resolve().parents[2]
PRODUCT = 'CyCodeIDE'
REPOSITORY = 'MrMybal/CyCodeIDE'


def package_path(name, release, product):
    return name in {'CyInsightLib.dll','libCyInsightLib.so'} or release.package_path(name,product=product)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(root, *args):
    return subprocess.check_output(['git', '-c', 'safe.directory='+root.as_posix(),
                                   '-C', str(root), *args]).decode('utf-8').strip()


def configuration(build):
    info = json.loads((build/'ide-distribution-Release.json').read_text(encoding='utf-8'))
    app_version = re.search(r'project\(CyCodeIDE VERSION ([0-9.]+)',
                            (ROOT/'CMakeLists.txt').read_text(encoding='utf-8')).group(1)
    platform=info.get('platform')
    if platform not in {'windows-x64','linux-x64'}:raise ValueError('Unsupported distribution platform')
    windows=platform=='windows-x64'
    expected = {'product': PRODUCT, 'repository': REPOSITORY, 'version': app_version,
                'configuration': 'Release', 'platform': platform, 'updates': 'ON',
                'schemaVersion': 2, 'appId': 'mrmybal.cycodeide', 'updateBackend': 'CyInstaller'}
    if 'helper' in info or any(info.get(key) != value for key, value in expected.items()):
        raise ValueError('Build a matching Release with CyCodeIDE updates enabled before packaging')
    stage = build/('app/Release' if windows else 'app')
    for key, name in [('executable', 'CyCodeIDE.exe' if windows else 'CyCodeIDE')]:
        if Path(info[key]).resolve() != (stage/name).resolve():
            raise ValueError('Build metadata does not belong to this distribution directory')
    core = Path(info['coreRoot']).resolve(strict=True)
    lock = json.loads((ROOT/'app/core-source.lock.json').read_text(encoding='utf-8'))
    if git(core, 'rev-parse', 'HEAD') != lock['revision'] or git(core, 'status', '--porcelain'):
        raise ValueError('Package authoring requires the exact clean pinned Core sources')
    receipt_path=build/'ide-distribution-Release.receipt.json'
    if not receipt_path.is_file():
        raise ValueError('Complete the final IDE link/staging before packaging')
    receipt=json.loads(receipt_path.read_text(encoding='utf-8'))
    if receipt.get('metadata')!=info or receipt.get('sourceDigest')!=distribution_source_digest(ROOT):
        raise ValueError('Rebuild: package identity or compiler inputs changed after the last final link')
    for name in (['CyCodeIDE.exe','cycode_cli.exe'] if windows else ['CyCodeIDE','cycode_cli']):
        if digest((stage/name).read_bytes())!=receipt.get('binaries',{}).get(name):
            raise ValueError('Rebuild: distribution executable changed after the final link')
    return app_version, core, stage


def gather(core, stage, app_version, build, output, mcp_bundle, tools_root, release, installer, product):
    entries = {}
    platform=json.loads((build/'ide-distribution-Release.json').read_text('utf-8'))['platform']
    windows=platform=='windows-x64'

    def include(source, name):
        source = Path(source)
        if not source.is_file() or source.is_symlink() or not (package_path(name, release, product) or (not windows and name in {'CyCodeIDE','cycode_cli'})):
            raise ValueError('Missing, redirected or unsafe package file: '+name)
        data = source.read_bytes()
        if name in entries and entries[name] != data:
            raise ValueError('Conflicting package source: '+name)
        entries[name] = data

    for name in (['CyCodeIDE.exe', 'cycode_cli.exe'] if windows else ['CyCodeIDE','cycode_cli']):
        include(stage/name, name)
    for name in (['CyCodeIDE.exe'] if windows else []):
        if release.executable_version(stage/name) != release.version_tuple(app_version):
            raise ValueError('IDE/helper executable version does not match the package')
    for name in ['LICENSE', 'COPYRIGHT', 'CHANGELOG.md', 'README.md', 'README.fr.md', 'VERSION.md', 'VERSION.fr.md']:
        include(ROOT/name, name)
    # Keep the distributed README/version links useful offline; historical
    # extraction evidence remains linked to the exact corresponding source.
    for name in ['Manual.md', 'Manual.fr.md', 'Updates.md', 'Updates.fr.md', 'Releases/v0.2.3.md', 'Releases/v0.2.3.fr.md', 'Releases/v0.2.4.md', 'Releases/v0.2.4.fr.md', 'Releases/v0.2.5.md', 'Releases/v0.2.5.fr.md', 'Releases/v0.2.6.md', 'Releases/v0.2.6.fr.md', 'Releases/v0.2.7.md', 'Releases/v0.2.7.fr.md', 'AssistantMCP.md', 'AssistantMCP.fr.md', 'SyntaxLanguages.md']:
        include(ROOT/'Docs'/name, 'app/Docs/'+name)
        if name.startswith('AssistantMCP'):
            entries['app/Docs/'+name] = entries['app/Docs/'+name].replace(b'](../VERSION', b'](../../VERSION')
        elif name == 'SyntaxLanguages.md':
            entries['app/Docs/'+name] = entries['app/Docs/'+name].replace(b'](../AGENTS.md)', b'](https://github.com/MrMybal/CyCodeIDE/blob/main/AGENTS.md)')
        elif name.startswith('Releases/'):
            entries['app/Docs/'+name] = entries['app/Docs/'+name].replace(b'](../../VERSION', b'](../../../VERSION')
    include(ROOT/'.cyinstaller/README.md','app/Docs/CyInstallerAuthoring.md')
    entries['app/Docs/CyInstallerAuthoring.md']=entries['app/Docs/CyInstallerAuthoring.md'].replace(b'](../Docs/Updates.md)',b'](Updates.md)')
    for guide in ['Updates.md','Updates.fr.md']:
        entries['app/Docs/'+guide]=entries['app/Docs/'+guide].replace(b'](../.cyinstaller/README.md)',b'](CyInstallerAuthoring.md)')
    source_root='https://github.com/MrMybal/CyCodeIDE/blob/'+git(ROOT,'rev-parse','HEAD')
    source_url=source_root+'/Docs/Extraction.md'
    for guide in ['Manual.md', 'Manual.fr.md']:
        entries['app/Docs/'+guide]=entries['app/Docs/'+guide].replace(b'](../.CyDocBuild/README.md)', (']('+source_root+'/.CyDocBuild/README.md)').encode('utf-8')).replace(b'](../VERSION', b'](../../VERSION')
    for name in ['README.md','README.fr.md','VERSION.md','VERSION.fr.md']:
        text=entries[name].decode('utf-8')
        for guide in ['Updates.md','Updates.fr.md']:
            text=text.replace('](Docs/'+guide,'](app/Docs/'+guide)
        text=text.replace('](Docs/Releases/','](app/Docs/Releases/').replace('](Docs/Extraction.md)',']('+source_url+')')
        text=text.replace('Docs/AssistantMCP','app/Docs/AssistantMCP')
        text=text.replace('Docs/Manual','app/Docs/Manual')
        text=text.replace('](.CyDocBuild/README.md)',']('+source_root+'/.CyDocBuild/README.md)')
        text=text.replace('](Docs/SyntaxLanguages.md)','](app/Docs/SyntaxLanguages.md)')
        text=text.replace('](AGENTS.md)',']('+source_root+'/AGENTS.md)')
        text=text.replace('](app/AGENTS.md)',']('+source_root+'/app/AGENTS.md)')
        entries[name]=text.encode('utf-8')
    for name in ['CyCode.png', 'CyCode.ico', 'CyCode-document.png', 'CyCode-document.ico']:
        include(ROOT/'icons'/name, 'icons/'+name)
    for name in ['CyTool.json', 'contracts.py', 'tool.py', 'requirements.txt',
                 'native_sdk.py', 'native_client.py', 'sdk_cli.py', 'MCPMethods.json', 'IDEAutomationMethods.json', 'ide-operations.json',
                 'cymcp-source.lock.json', 'THIRD_PARTY_NOTICES.md', 'CORE_THIRD_PARTY_NOTICES.md']:
        include(stage/'app'/name, 'app/'+name)
    for name in ['core_host.py', 'manager-runtime.lock.json', 'runtime-tools.lock.json']:
        include(core/'app'/name, 'app/'+name)
    include(stage/'app/assistant-documentation.json','app/assistant-documentation.json')
    for library in stage.iterdir():
        if library.is_file() and ('insight' in library.name.lower()) and library.suffix in {'.dll','.so','.dylib'}:
            include(library,library.name)
    for name in ['core-source.lock.json', 'editor-source.lock.json', 'cyui-source.lock.json']:
        include(ROOT/'app'/name, 'app/'+name)
    for folder in ['locales', 'licenses', 'resources/fonts', 'Documentation']:
        source = stage/'app'/folder
        if not source.is_dir():
            raise ValueError('Missing complete distribution resources: '+folder)
        for path in sorted(source.rglob('*')):
            if path.is_file():
                include(path, 'app/'+folder+'/'+path.relative_to(source).as_posix())
    doc_spec = importlib.util.spec_from_file_location('ide_documentation_checks', ROOT/'.CyDocBuild/verify.py')
    documentation = importlib.util.module_from_spec(doc_spec)
    doc_spec.loader.exec_module(documentation)
    documentation.verify(stage/'app/Documentation', core)
    manual=json.loads((stage/'app/Documentation/DocData/manifest.json').read_text('utf-8'))
    if manual.get('name')!=PRODUCT or manual.get('version')!=app_version:
        raise ValueError('Rebuild the offline manual for this IDE identity/version')
    for provider in ['sample', 'unreal', 'svn', 'perforce', 'mercurial', 'diversion']:
        suffix='.dll' if windows else '.so'
        file='cycode_'+provider+suffix
        include(core/'runtime/plugins'/file, 'extensions/'+file)
        include(core/'app/plugins'/provider/'plugin.json', 'extensions/'+provider+'.json')
    include(stage/'app/scripts/migrate_legacy_jobs.py','app/scripts/migrate_legacy_jobs.py')
    include(ROOT/'app/scripts/migrate_cyinstaller_state.py','app/scripts/migrate_cyinstaller_state.py')
    # Core indexed search keeps its reviewed ripgrep fallback. Python is stdlib
    # only, retained exclusively for importing legacy jobs and compatibility CLIs.
    tools = tools_root or core/'runtime/tools'
    stamp = json.loads((tools/'ripgrep.json').read_text(encoding='utf-8'))
    locked = json.loads((core/'app/runtime-tools.lock.json').read_text(encoding='utf-8'))['ripgrep']
    if (stamp['archiveSha256'] != locked['platforms'][platform]['sha256'] or
            stamp['binarySha256'] != digest((tools/('rg.exe' if windows else 'rg')).read_bytes())):
        raise ValueError('Use the Core checksum-verified ripgrep runtime')
    include(tools/('rg.exe' if windows else 'rg'),'tools/'+('rg.exe' if windows else 'rg'))
    for name in ['COPYING', 'LICENSE-MIT', 'UNLICENSE']:
        include(tools/'licenses/ripgrep'/name, 'tools/licenses/ripgrep/'+name)
    if windows:
        bundle = importlib.import_module('manager_bundle')
        lock = json.loads((core/'app/manager-runtime.lock.json').read_text(encoding='utf-8'))
        location = mcp_bundle or core/'runtime/manager-bundles'/bundle.lock_digest(lock)
        runtime = bundle.load_bundle(location, lock)
        if entries.keys() & runtime.keys():
            raise ValueError('MCP bundle collides with another package component')
        entries.update(runtime)
        # Core's installer helper stages the entire CMake install tree before
        # selecting CRT DLLs. Keep that disposable scratch on the system temp volume.
        with tempfile.TemporaryDirectory(prefix='cycodeide-runtime-') as scratch:
            entries.update(installer.system_runtime(build, 'Release', Path(scratch)))
    entries['PACKAGE.md'] = (f'# CyCodeIDE {app_version} — {platform}\n\n'
        'This is the complete application payload, not a managed installation.\n'
        'CyInstaller release/setup supplies its own engine and registration; never manufacture _cyinstall/.\n'
        'The native Core, providers, assistant and offline manual are included.\n'
        'Compilers, language servers, VCS clients and an OpenGL driver remain external requirements.\n'
        'Managed updates use the installed CyInstaller engine and public GitHub releases verified by SHA-256.\n'
        'Existing users first install the verified offline setup into a separate empty directory.\n'
        'Back up old state outside both installations; follow app/Docs/Updates.md.\n'
        'No user settings, credentials, build trees or workspace samples are included.\n').encode('utf-8')
    return entries


def validate_entries(entries, release, product):
    linux='CyCodeIDE' in entries
    required=(release.REQUIRED-{'CyCode.exe','CyCodeUpdater.exe'})|{'CyCodeIDE.exe'}
    if linux:required={name.replace('.exe','') for name in required if not name.startswith('tools/python/')}
    if not required <= entries.keys():raise ValueError('Incomplete application payload')
    unique=set()
    for name,data in entries.items():
        if not (package_path(name,release,product) or (linux and name in {'CyCodeIDE','cycode_cli'})) or name.lower() in unique:
            raise ValueError('Unsafe or duplicate payload path: '+name)
        if name in {'manifest.json','CyCodeIDEUpdater.exe'} or name.startswith(('_cyinstall/','data/','runtime/')):
            raise ValueError('The payload must not contain an updater, receipt or user state')
        unique.add(name.lower())


def verify_engine(executable):
    executable=Path(executable).resolve(strict=True)
    record=json.loads((executable.parent/'engine-build.json').read_text('utf-8'))
    locked=json.loads((ROOT/'.cyinstaller/engine-source.lock.json').read_text('utf-8'))
    if record['revision']!=locked['revision'] or record['version']!=locked['version']:
        raise ValueError('Build the exact trusted CyInstaller source with build_cyinstaller.py')
    if executable.name not in {'cyinstall.exe','cyinstall'}:raise ValueError('Select the production CyInstaller CLI')
    for name in (['cyinstall.exe','cyinstall-ui.exe'] if executable.suffix=='.exe' else ['cyinstall','cyinstall-ui']):
        path=executable.parent/name
        if path.is_symlink() or digest(path.read_bytes())!=record['binaries'][name]:
            raise ValueError('CyInstaller engine changed after its production build')
    return executable,record


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build',required=True,type=Path)
    parser.add_argument('--output',type=Path,required=True,help='NEW output directory; never replaces a previous package')
    parser.add_argument('--mcp-bundle',type=Path)
    parser.add_argument('--tools-root',type=Path)
    parser.add_argument('--payload-only','--portable-only',dest='payload_only',action='store_true',
                        help='Prepare a folder only; never executes CyInstaller')
    parser.add_argument('--cyinstall',type=Path,help='Trusted CLI built by build_cyinstaller.py; matching UI stays beside it')
    parser.add_argument('--key',type=Path,help='Private publisher.key outside all repositories and payloads')
    parser.add_argument('--previous',type=Path,help='Previous CyInstaller update.json, never a legacy update manifest')
    parser.add_argument('--allow-local-changes',action='store_true')
    args=parser.parse_args()
    build,output=args.build.resolve(),args.output.resolve()
    if output.exists() or output.with_name(output.name+'.work').exists():
        raise FileExistsError('Preserve previous evidence; use a new output directory')
    if output.is_relative_to(build) or build.is_relative_to(output):
        raise ValueError('Keep authored output separate from the build directory')
    app_version,core,stage=configuration(build)
    dirty=bool(git(ROOT,'status','--porcelain'))
    if dirty and not args.allow_local_changes:raise ValueError('Commit reviewed sources or explicitly author a local review payload')
    engine_record=None
    if not args.payload_only:
        if not args.cyinstall:raise ValueError('Release authoring requires --cyinstall; use --payload-only to prepare safely')
        engine,engine_record=verify_engine(args.cyinstall)
        manifest=json.loads((ROOT/'.cyinstaller/cyinstaller.json').read_text('utf-8'))
        mode=manifest.get('signing',{}).get('mode','ed25519')
        if mode=='github':
            if args.key:raise ValueError('GitHub signing mode must not receive --key')
        else:
            if not args.key:raise ValueError('This manifest requires an explicit signing key')
            key=args.key.resolve(strict=True)
            if any((parent/'.git').exists() for parent in key.parents) or key.is_relative_to(output) or key.is_relative_to(stage):
                raise ValueError('Keep private keys outside the repository and payload')
            if manifest['signing'].get('publisher_key')=='@PUBLISHER_KEY@':raise ValueError('Configure the selected signing identity before release')
        if args.previous and not args.previous.is_file():raise FileNotFoundError('Previous CyInstaller update.json is unavailable')
    sys.path.insert(0,str(core/'app/scripts'))
    release=importlib.import_module('release_package');installer=importlib.import_module('windows_installer')
    product=release.UpdateProduct(PRODUCT,REPOSITORY)
    entries=gather(core,stage,app_version,build,output,args.mcp_bundle,args.tools_root,release,installer,product)
    revision=git(ROOT,'rev-parse','HEAD')
    provenance={'product':PRODUCT,'repository':REPOSITORY,'appId':'mrmybal.cycodeide','version':app_version,
                'updateBackend':'CyInstaller','sourceCommit':revision,'sourceDirty':dirty,'license':'MIT',
                'dependencies':{name:json.loads((ROOT/'app'/(name+'-source.lock.json')).read_text('utf-8')) for name in ['core','editor','cyui']}}
    provenance['dependencies']['cymcp']=json.loads((core/'app/cymcp-source.lock.json').read_text('utf-8'))
    provenance['dependencies']['cyinstaller']=json.loads((ROOT/'.cyinstaller/engine-source.lock.json').read_text('utf-8'))
    entries['app/BUILD-INFO.json']=(json.dumps(provenance,indent=2)+'\n').encode('utf-8')
    validate_entries(entries,release,product)
    payload=output/'payload';payload.mkdir(parents=True)
    for name,data in entries.items():
        path=payload/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
        if not (stage/'CyCodeIDE.exe').is_file() and (name in {'CyCodeIDE','cycode_cli','tools/rg'} or name.endswith('.so')):path.chmod(0o755)
    artifacts=[]
    if not args.payload_only:
        signed=output/'signed'
        command=[str(engine),'--json','release','--manifest',str(ROOT/'.cyinstaller/cyinstaller.json'),
                 '--changelog',str(ROOT/'CHANGELOG.md'),'--app-dir',str(payload),'--version',app_version,
                 '--platform',('win-x64' if (stage/'CyCodeIDE.exe').is_file() else 'linux-x64'),'--out',str(signed)]
        if mode!='github':command.extend(['--key',str(key)])
        if args.previous:command.extend(['--previous',str(args.previous.resolve())])
        release_env=dict(os.environ)
        if mode=='github':
            release_env.pop('CYINSTALLER_SIGNING_KEY',None)
            release_env.pop('CYINSTALLER_ROTATE_FROM_KEY',None)
        subprocess.run(command,check=True,cwd=ROOT,env=release_env)
        artifacts=sorted(path for path in signed.iterdir() if path.is_file())
    result={'product':PRODUCT,'version':app_version,'updateBackend':'CyInstaller','sourceCommit':revision,
            'sourceDirty':dirty,'files':len(entries),'payload':str(payload),'published':False,'payloadExecuted':False,
            'artifacts':[str(p) for p in artifacts],'sha256':{p.name:digest(p.read_bytes()) for p in artifacts},
            'engine':engine_record}
    (output/'package-review.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
