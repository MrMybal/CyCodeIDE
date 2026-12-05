"""Compile the pinned CyInstaller CLI/UI; never execute them or launch tests."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]


def git(source,*arguments):
    return subprocess.check_output(['git','-c','safe.directory='+source.as_posix(),'-C',str(source),*arguments],text=True).strip()


def record_build(source,build):
    lock=json.loads((ROOT/'.cyinstaller/engine-source.lock.json').read_text('utf-8'))
    if git(source,'rev-parse','HEAD')!=lock['revision']:
        raise ValueError('Preserve local work and select the exact pinned CyInstaller implementation')
    changed=git(source,'diff','HEAD','--name-only','--','CMakeLists.txt','src','cmake','client','schema','catalog','assets','licenses','LICENSE')
    if changed:raise ValueError('CyInstaller implementation has local modifications; no reset or patch is allowed')
    cache=(build/'CMakeCache.txt').read_text('utf-8')
    if not re.search(r'^CYI_BUILD_TESTS:BOOL=OFF$',cache,re.M):raise ValueError('The engine must be built with tests OFF')
    windows='CMAKE_SYSTEM_NAME:INTERNAL=Windows' in cache or 'CMAKE_GENERATOR:INTERNAL=Visual Studio' in cache
    destination=build/('bin/Release' if windows else 'bin')
    binaries={}
    for name in (['cyinstall.exe','cyinstall-ui.exe'] if windows else ['cyinstall','cyinstall-ui']):
        file=destination/name
        if file.is_symlink() or not file.is_file():raise ValueError('Missing production engine; do not retry or relocate a blocked binary')
        binaries[name]=hashlib.sha256(file.read_bytes()).hexdigest()
    record={**lock,'binaries':binaries,'nativeTestsExecuted':False,'sourceImplementationModified':False}
    (destination/'engine-build.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    return destination


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=ROOT.parent/'CyInstaller')
    parser.add_argument('--build',type=Path,default=ROOT/'runtime/cyinstaller-engine')
    parser.add_argument('--record-existing',action='store_true',help='Verify source/cache and hash a completed production build, without executing a binary')
    args=parser.parse_args();source=args.source.resolve();build=args.build.resolve()
    lock=json.loads((ROOT/'.cyinstaller/engine-source.lock.json').read_text('utf-8'))
    if not source.exists():
        source=ROOT/'runtime/deps'/('cyinstaller-'+lock['revision'])
        if not source.exists():
            subprocess.run(['git','clone','--no-checkout',lock['repository'],str(source)],check=True)
            subprocess.run(['git','-c','safe.directory='+source.as_posix(),'-C',str(source),'checkout','--detach',lock['revision']],check=True)
    if args.record_existing:
        print(record_build(source,build));return
    if git(source,'rev-parse','HEAD')!=lock['revision'] or git(source,'diff','HEAD','--name-only','--','CMakeLists.txt','src','cmake','client','schema','catalog','assets','licenses','LICENSE'):
        raise ValueError('Preserve the modified checkout and select the pinned clean implementation')
    cmake=shutil.which('cmake')
    if not cmake:raise FileNotFoundError('CMake must be on PATH')
    build.mkdir(parents=True,exist_ok=True)
    with (build/'production-build.log').open('w',encoding='utf-8') as stream:
        for command in [[cmake,'-S',str(source),'-B',str(build),'-DCYI_BUILD_TESTS=OFF','-DCYI_BUILD_UI=ON','-DCYI_BUILD_STUDIO=OFF'],
                        [cmake,'--build',str(build),'--config','Release','--parallel','4','--target','cyinstall','cyinstall-ui']]:
            subprocess.run(command,check=True,stdout=stream,stderr=subprocess.STDOUT)
    print(record_build(source,build))
    print('Production build completed; no native executable or test was launched.')


if __name__=='__main__':main()
