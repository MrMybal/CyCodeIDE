"""Import only the public CyInstaller signing key; never read the private key."""
import argparse
import base64
import json
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[2]

def configure(public_key,manifest):
    public_key=Path(public_key)
    if public_key.suffix.lower() in {'.key','.pfx','.p12'}:raise ValueError('Select the public key file, not private signing material')
    key=public_key.read_text('utf-8').strip()
    if not re.fullmatch(r'ed25519:[A-Za-z0-9+/]{43}=',key) or len(base64.b64decode(key[8:],validate=True))!=32:
        raise ValueError('Use publisher.pub, never publisher.key')
    path=Path(manifest);value=json.loads(path.read_text('utf-8'))
    if value['signing']['publisher_key'] not in ('@PUBLISHER_KEY@',key):
        raise ValueError('An established signing identity must not be silently rotated')
    value['signing']['publisher_key']=key
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--public-key',type=Path,required=True)
    parser.add_argument('--manifest',type=Path,default=ROOT/'.cyinstaller/cyinstaller.json')
    args=parser.parse_args();configure(args.public_key,args.manifest)
    print('Public identity configured; no private key was read.')
