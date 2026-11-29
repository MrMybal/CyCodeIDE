"""Prepare the exact official CyDoc package, never modify developer checkouts."""
import hashlib,io,json,os,shutil,subprocess,tarfile
from pathlib import Path
WORK=Path(__file__).resolve().parent

def prepare(source=None):
    lock=json.loads((WORK/'cydoc.lock.json').read_text('utf-8'))
    archive=WORK/'internal'/('cydoc-'+lock['version']+'.tgz')
    node=shutil.which('node');npm=shutil.which('npm.cmd' if os.name=='nt' else 'npm')
    if not node or not npm:raise RuntimeError('Node.js 22+ and npm are required for generation only')
    major=int(subprocess.check_output([node,'--version'],text=True).strip().lstrip('v').split('.')[0])
    if major<22:raise RuntimeError('CyDoc generation requires Node.js 22+')
    if not archive.exists():
        source=Path(source or WORK.parents[1]/'CyDoc')
        if not source.exists():
            source=WORK/'internal/cydoc-git'
            if not source.exists():subprocess.run(['git','clone','--no-checkout',lock['repository'],str(source)],check=True)
        data=subprocess.check_output(['git','-c','safe.directory='+source.as_posix(),'-C',str(source),'archive',lock['revision']])
        checkout=WORK/'internal'/('cydoc-source-'+lock['revision'][:7])
        if checkout.exists():raise RuntimeError('Preserve an existing source build; review it before preparing another package')
        checkout.mkdir(parents=True)
        with tarfile.open(fileobj=io.BytesIO(data)) as packed:
            for member in packed.getmembers():
                if not (checkout/member.name).resolve().is_relative_to(checkout.resolve()) or member.issym() or member.islnk():raise ValueError('Unsafe source archive')
            packed.extractall(checkout,filter='data')
        subprocess.run([npm,'ci','--no-audit','--no-fund'],cwd=checkout,check=True)
        subprocess.run([npm,'pack','--pack-destination',str(archive.parent)],cwd=checkout,check=True)
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=lock['packageSha256']:raise ValueError('CyDoc package integrity differs from the reviewed lock')
    package=WORK/'node_modules/cydoc'
    if not (package/'package.json').is_file():subprocess.run([npm,'ci','--ignore-scripts','--no-audit','--no-fund'],cwd=WORK,check=True)
    if json.loads((package/'package.json').read_text('utf-8'))['version']!=lock['version']:raise ValueError('Run npm ci in .CyDocBuild to install the locked reader')
    return node,package
