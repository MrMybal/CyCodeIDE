"""Build CyCodeIDE's own CyDoc reader and authored overlays; no native app/test run."""
import argparse,hashlib,importlib.util,json,re,shutil,subprocess,sys,tempfile
from pathlib import Path
WORK=Path(__file__).resolve().parent;ROOT=WORK.parent
sys.path.insert(0,str(WORK))
from prepare import prepare
from verify import verify

def inventory(folder):return {p.relative_to(folder).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob('*') if p.is_file()}
def publish(site,destination):
    destination=destination.resolve();files=inventory(site);old={};marker='DocData/export-files.json'
    if destination.exists() and any(destination.iterdir()):
        record=destination/marker
        if not record.is_file():raise ValueError('Preserve unrecognized output; use a new directory: '+str(destination))
        old=json.loads(record.read_text('utf-8'))['files']
        for name,digest in old.items():
            path=destination/name
            if not path.resolve().is_relative_to(destination) or path.is_symlink() or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('Preserve modified/missing output: '+name)
    for name in files:
        path=destination/name
        if not path.resolve().is_relative_to(destination) or path.is_symlink():raise ValueError('Unsafe export destination')
        if path.exists() and name not in old and name!=marker:raise ValueError('Preserve unrelated output: '+name)
    for name in files:
        path=destination/name;path.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(site/name,path)
    for name in set(old)-set(files):
        path=destination/name;assert path.resolve().is_relative_to(destination);path.unlink()

def build(core,build_dir=None,outputs=None):
    node,package=prepare();corework=core/'app/.CyDocBuild'
    config=json.loads((WORK/'cydoc.config.json').read_text('utf-8'))
    version=re.search(r'project\(CyCodeIDE VERSION ([0-9.]+)',(ROOT/'CMakeLists.txt').read_text('utf-8')).group(1)
    if config['version']!=version:raise ValueError('Align the manual version with the application CMake version')
    private=WORK/'internal';private.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='export-',dir=private) as folder:
        staging=Path(folder).resolve();assert staging.is_relative_to(private.resolve())
        author=staging/'.CyDocBuild';author.mkdir();manual=author/'manual';shutil.copytree(corework/'manual',manual)
        for source in (WORK/'manual').rglob('*.md'):
            destination=manual/source.relative_to(WORK/'manual');destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,destination)
        shutil.copyfile(core/'app/CyTool.json',staging/'CyTool.json');shutil.copyfile(corework/'api-fr.json',author/'api-fr.json')
        spec=importlib.util.spec_from_file_location('_canonical_api',corework/'api.py');api=importlib.util.module_from_spec(spec);spec.loader.exec_module(api);api.WORK=author;api.generate()
        importer=(package/json.loads((package/'package.json').read_text('utf-8'))['exports']['./api-import']).resolve().as_uri()
        generator=(corework/'generate_api.mjs').read_text('utf-8').replace("'cydoc/api-import'",json.dumps(importer))
        (author/'generate_api.mjs').write_text(generator,encoding='utf-8');subprocess.run([node,str(author/'generate_api.mjs')],check=True)
        runtime=dict(config,content='manual',assets=str(WORK/'assets'),out='../Documentation')
        (author/'cydoc.config.json').write_text(json.dumps(runtime,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        subprocess.run([node,str(package/'tools/cli.mjs'),'check',str(author/'cydoc.config.json')],check=True)
        site=staging/'Documentation';licenses=site/'DocData/licenses';licenses.mkdir(exist_ok=True)
        for name,source in {'CyDoc.txt':package/'LICENSE','Marked.txt':WORK/'node_modules/marked/LICENSE.md','PrismJS.txt':WORK/'node_modules/prismjs/LICENSE','esbuild.txt':WORK/'node_modules/esbuild/LICENSE.md'}.items():shutil.copyfile(source,licenses/name)
        sidecar=WORK/'DocAI.md'
        if sidecar.is_file():
            with (site/'DocAI.md').open('a',encoding='utf-8') as out:out.write('\n\n'+sidecar.read_text('utf-8'))
        # Bounded text resources for agents: keep the complete bilingual manual
        # readable on demand without embedding reader JavaScript in tool results.
        manifest=json.loads((site/'DocData/manifest.json').read_text('utf-8'))
        for language in ('en','fr'):
            pages=[page for page in manifest['pages'] if page['locale']==language]
            text='\n\n'.join('# '+page['title']+'\nRoute: #/'+language+'/'+page['id']+'\n\n'+page['text'] for page in pages)+'\n'
            if len(text.encode('utf-8'))>8*1024*1024:raise ValueError('Agent manual exceeds the configured text resource limit')
            (site/('DocData/agent-manual-'+language+'.md')).write_text(text,encoding='utf-8')
        marker=site/'DocData/export-files.json';lock=json.loads((WORK/'cydoc.lock.json').read_text('utf-8'))
        marker.write_text(json.dumps({'format':2,'generator':'CyDoc','version':lock['version'],'revision':lock['revision'],'files':inventory(site)},indent=2)+'\n',encoding='utf-8')
        report=verify(site,core)
        for destination in outputs or [ROOT/'Documentation']:publish(site,Path(destination))
        report.update(cydocVersion=lock['version'],revision=lock['revision'],nativeUiTested=False,desktopControlUsed=False)
        (private/'verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('CyCodeIDE offline export generated with CyDoc 0.2.0; no desktop or native application launched.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--core',type=Path,default=ROOT/'runtime/deps/cycode');parser.add_argument('--build-dir',type=Path);parser.add_argument('--output',type=Path,action='append');args=parser.parse_args();build(args.core.resolve(),args.build_dir,args.output)
