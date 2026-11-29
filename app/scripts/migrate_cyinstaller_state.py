"""Plan/copy compatible legacy state after a separate CyInstaller setup.

Never moves or deletes the source; never imports old updater state or live bridge
credentials. Requires a NEW external backup and refuses all destination conflicts.
"""
import argparse
import json
from pathlib import Path
import shutil

CONFIG=('ui-preferences.json','configuration.json','language-servers','snippets','workspaces')
DATA=('automation',)


def disjoint(paths):
    for i,a in enumerate(paths):
        for b in paths[i+1:]:
            if a.is_relative_to(b) or b.is_relative_to(a):raise ValueError('Source, backup and managed destinations must not overlap')


def plan(source,record,backup):
    source=Path(source).resolve(strict=True);backup=Path(backup).resolve()
    record=Path(record).resolve(strict=True)
    if record.name!='app-install.json' or record.parent.name!='_cyinstall':raise ValueError('Use the engine-created installation record')
    value=json.loads(record.read_text('utf-8'))
    if value['app_id']!='mrmybal.cycodeide':raise ValueError('Foreign CyInstaller application')
    portable=value.get('portable',False)
    installation=(record.parent.parent if portable and value['install_dir']=='.' else Path(value['install_dir'])).resolve(strict=True)
    if record.parent.parent!=installation:raise ValueError('Record does not belong to this installation')
    config=Path(value['paths']['config']);data=Path(value['paths']['data'])
    if portable:
        if config.is_absolute() or data.is_absolute():raise ValueError('Portable paths must remain relative')
        config=(installation/config).resolve();data=(installation/data).resolve()
        if not config.is_relative_to(installation) or not data.is_relative_to(installation) or config==data:raise ValueError('Invalid portable data boundary')
        disjoint([source,backup,installation])
    else:
        config=config.resolve();data=data.resolve();disjoint([source,backup,installation,config,data])
    if source.name.lower()=='data':
        legacy_install=source.parent
        if any(path.is_relative_to(legacy_install) for path in [backup,installation,config,data]):
            raise ValueError('The backup and new managed locations must be outside the old installation')
    if backup.exists():raise FileExistsError('Keep the previous backup and choose a NEW backup directory')
    for path in source.rglob('*'):
        if path.is_symlink():raise ValueError('Review source links before copying state')
    copies=[]
    for old,names,destination in [(source/'settings',CONFIG,config),(source,DATA,data)]:
        for name in names:
            file=old/name
            if not file.exists():continue
            target=destination/name
            if target.exists():raise FileExistsError('Managed state already exists; resolve conflicts explicitly: '+str(target))
            copies.append((file,target))
    return source,backup,copies


def migrate(source,record,backup,apply=False,old_closed=False):
    source,backup,copies=plan(source,record,backup)
    if not apply:return len(copies)
    if not old_closed:raise ValueError('Close both applications/updaters and pass --confirm-apps-closed')
    # Copy only; the full independent backup remains even if later copying fails.
    shutil.copytree(source,backup)
    for old,target in copies:
        target.parent.mkdir(parents=True,exist_ok=True)
        if old.is_dir():shutil.copytree(old,target)
        else:
            with target.open('xb') as out,old.open('rb') as incoming:shutil.copyfileobj(incoming,out)
    return len(copies)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-data',type=Path,required=True)
    parser.add_argument('--installation-record',type=Path,required=True)
    parser.add_argument('--backup',type=Path,required=True)
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--confirm-apps-closed',action='store_true')
    args=parser.parse_args()
    count=migrate(args.source_data,args.installation_record,args.backup,args.apply,args.confirm_apps_closed)
    print(('Compatible state copied: ' if args.apply else 'Planned compatible state groups: ')+str(count))
