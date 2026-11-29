"""Verify offline resources, public addresses, translations and native help routes."""
import hashlib,importlib.util,json,re
from pathlib import Path
from urllib.parse import unquote,urlsplit
WORK=Path(__file__).resolve().parent

def verify(site,core):
    spec=importlib.util.spec_from_file_location('_core_doc_checks',core/'app/.CyDocBuild/verify.py')
    checks=importlib.util.module_from_spec(spec);spec.loader.exec_module(checks)
    site=site.resolve();data=site/'DocData';manifest=json.loads((data/'manifest.json').read_text('utf-8'))
    config=json.loads((WORK/'cydoc.config.json').read_text('utf-8'))
    assert manifest['name']=='CyCodeIDE' and manifest['version']==config['version']
    assert manifest['defaultLocale']=='en' and {x['code'] for x in manifest['locales']}=={'en','fr'}
    pages={(p['locale'],p['id']):p for p in manifest['pages']};assert len(pages)==len(manifest['pages'])
    assert {i for l,i in pages if l=='en'}=={i for l,i in pages if l=='fr'}
    parsed={key:checks.References(page['html']) for key,page in pages.items()}
    aliases=manifest.get('aliases',{})
    def resolve(identity,anchor=''):
        seen=set()
        while identity in aliases:
            assert identity not in seen;seen.add(identity)
            target=aliases[identity].split('#',1);identity=target[0];anchor=anchor or (target[1] if len(target)>1 else '')
        return identity,anchor
    def target(locale,value):
        identity,_,anchor=value.partition('#');identity,anchor=resolve(identity,anchor)
        assert (locale,identity) in parsed,(locale,value)
        assert not anchor or anchor in parsed[locale,identity].ids,(locale,value)
    def local(value,base=data):
        url=urlsplit(value);assert not url.scheme and not url.netloc,('Remote runtime resource',value)
        path=(base/unquote(url.path)).resolve();assert path.is_relative_to(site) and path.is_file() and not path.is_symlink(),value
    routes=0
    for key,page in pages.items():
        assert page.get('kind')!='source' and not page.get('source') and not page.get('sourcePageId')
        assert not page['id'].lower().endswith('docai') and page.get('audience','user')=='user'
        assert page['title'] and page['description'] and page['text'].strip()
        if page.get('parent'):assert (key[0],page['parent']) in pages
        for direction in ['previous','next']:
            if page.get(direction):target(key[0],page[direction])
        for asset in parsed[key].assets:local(asset)
        for link in parsed[key].links:
            if not link.startswith('#/'):continue
            route=[unquote(x) for x in link[2:].split('?')[0].split('/')]
            target(route[0],route[1]+('#'+route[2] if len(route)>2 else ''));routes+=1
    for identity in {i for l,i in pages if l=='en'}:
        assert parsed['en',identity].headings==parsed['fr',identity].headings,('Translated section IDs',identity)
        assert pages['en',identity]['html']!=pages['fr',identity]['html'],('Untranslated page',identity)
    baseline=json.loads((WORK/'compatibility.json').read_text('utf-8'))
    for key,anchors in baseline['pages'].items():
        locale,identity=key.split('/',1);assert (locale,identity) in pages,('Removed page',key)
        assert set(anchors)<=parsed[locale,identity].ids,('Removed headings',key,set(anchors)-parsed[locale,identity].ids)
    for key,identifiers in baseline.get('media',{}).items():
        locale,identity=key.split('/',1);present=re.findall(r'\bdata-cydoc-id="([^"]+)"',pages[locale,identity]['html'])
        assert set(identifiers)<=set(present),('Removed media ID',key)
    for alias,value in baseline['aliases'].items():assert aliases.get(alias)==value,('Changed alias',alias)
    for alias in aliases:
        for locale in ['en','fr']:target(locale,alias)
    for value in checks.References((site/'Documentation.html').read_text('utf-8')).assets:local(value,site)
    expected={'media-'+module+'.js' for module in config['modules']}
    assert {p.name for p in data.glob('media-*.js')}==expected
    assert not list(site.rglob('*three*'))
    report=json.loads((data/'translation-report.json').read_text('utf-8'));assert not report['missing'] and not report['outdated']
    assert (site/'DocAI.md').is_file()
    owned=json.loads((data/'export-files.json').read_text('utf-8'))['files']
    for name,digest in owned.items():
        path=site/name;local(name,site);assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,name
        assert not any(part in {'internal','.CyDocBuild','node_modules','runtime'} for part in Path(name).parts)
    for name in ['CyDoc.txt','Marked.txt','PrismJS.txt','esbuild.txt']:assert (data/'licenses'/name).stat().st_size>100
    topics,literals=checks.verify_native_help(parsed,ui_sources=WORK.parent/'app/src',app=core/'app')
    print(f"CyCodeIDE: {len(pages)} EN/FR pages; {routes} routes; {len(baseline['pages'])} legacy page addresses retained; {topics} native help topics; image/gallery/graph; offline resources verified.")
    return {'pages':len(pages),'routes':routes,'legacyPages':len(baseline['pages']),'nativeHelpTopics':topics,'literalHelpRoutes':literals,'modules':config['modules']}
