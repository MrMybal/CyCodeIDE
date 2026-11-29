"""Inert state/trust boundary checks. No engine, application or native fixture runs."""
import base64
import json
from pathlib import Path
import tempfile
import unittest
from configure_cyinstaller import configure
from migrate_cyinstaller_state import migrate


class CyInstallerIntegration(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.source=self.root/'old-install/data'
        (self.source/'settings').mkdir(parents=True)
        (self.source/'settings/ui-preferences.json').write_text('{"automation":{"localAccessProfile":"protected"}}','utf-8')
        (self.source/'automation').mkdir();(self.source/'automation/history.json').write_text('saved conversation','utf-8')
        for name in ['updates','bridge']:
            (self.source/name).mkdir();(self.source/name/'old.txt').write_text('inert old private state','utf-8')
        self.install=self.root/'installation';(self.install/'_cyinstall').mkdir(parents=True)
        self.config=self.root/'config';self.data=self.root/'data';self.backup=self.root/'backup'
        self.record=self.install/'_cyinstall/app-install.json'
        self.record.write_text(json.dumps({'app_id':'mrmybal.cycodeide','install_dir':str(self.install),
            'paths':{'config':str(self.config),'data':str(self.data)}}),'utf-8')

    def test_plan_has_no_side_effects(self):
        self.assertEqual(migrate(self.source,self.record,self.backup),2)
        self.assertFalse(self.backup.exists());self.assertFalse(self.config.exists());self.assertFalse(self.data.exists())

    def test_copy_keeps_source_and_backup_but_excludes_old_transports_and_updater(self):
        migrate(self.source,self.record,self.backup,True,True)
        self.assertEqual((self.config/'ui-preferences.json').read_bytes(),(self.source/'settings/ui-preferences.json').read_bytes())
        self.assertEqual((self.data/'automation/history.json').read_text('utf-8'),'saved conversation')
        self.assertTrue((self.backup/'updates/old.txt').is_file())
        self.assertTrue((self.source/'bridge/old.txt').is_file())
        self.assertFalse((self.data/'updates').exists());self.assertFalse((self.data/'bridge').exists())
        self.assertIn('protected',(self.config/'ui-preferences.json').read_text('utf-8'))

    def test_conflict_refuses_before_backup_or_partial_copy(self):
        self.config.mkdir();(self.config/'ui-preferences.json').write_text('new settings','utf-8')
        with self.assertRaises(FileExistsError):migrate(self.source,self.record,self.backup,True,True)
        self.assertFalse(self.backup.exists());self.assertEqual((self.config/'ui-preferences.json').read_text('utf-8'),'new settings')

    def test_existing_backup_and_overlap_are_refused(self):
        self.backup.mkdir()
        with self.assertRaises(FileExistsError):migrate(self.source,self.record,self.backup,True,True)
        with self.assertRaises(ValueError):migrate(self.source,self.record,self.source/'backup',True,True)

    def test_backup_inside_old_installation_is_refused(self):
        with self.assertRaises(ValueError):migrate(self.source,self.record,self.source.parent/'backup',True,True)
        self.assertFalse((self.source.parent/'backup').exists())

    def test_apply_requires_closed_applications(self):
        with self.assertRaises(ValueError):migrate(self.source,self.record,self.backup,True,False)
        self.assertFalse(self.backup.exists())

    def test_foreign_record_refused(self):
        value=json.loads(self.record.read_text('utf-8'));value['app_id']='mrmybal.other'
        self.record.write_text(json.dumps(value),'utf-8')
        with self.assertRaises(ValueError):migrate(self.source,self.record,self.backup,True,True)
        self.assertFalse(self.backup.exists())

    def test_portable_copy_uses_relative_data_and_preserves_old_state(self):
        marker=self.install/'_cyinstall/portable.json'
        marker.write_text('{"portable_format":1,"app_id":"mrmybal.cycodeide"}','utf-8')
        self.record.write_text(json.dumps({'app_id':'mrmybal.cycodeide','portable':True,'install_dir':'.',
            'paths':{'config':'data/settings','data':'data'}}),'utf-8')
        self.assertEqual(migrate(self.source,self.record,self.backup,True,True),2)
        self.assertTrue((self.install/'data/settings/ui-preferences.json').is_file())
        self.assertTrue((self.install/'data/automation/history.json').is_file())
        self.assertTrue((self.source/'automation/history.json').is_file())

    def test_portable_copy_rejects_path_escape(self):
        self.record.write_text(json.dumps({'app_id':'mrmybal.cycodeide','portable':True,'install_dir':'.',
            'paths':{'config':'../outside','data':'data'}}),'utf-8')
        with self.assertRaises(ValueError):migrate(self.source,self.record,self.backup,True,True)
        self.assertFalse(self.backup.exists())

    def test_key_import_cannot_replace_trust_or_accept_secret(self):
        manifest=self.root/'manifest.json';manifest.write_text('{"signing":{"publisher_key":"@PUBLISHER_KEY@"}}','utf-8')
        public=self.root/'publisher.pub';key='ed25519:'+base64.b64encode(b'A'*32).decode()
        public.write_text(key,'utf-8');configure(public,manifest)
        self.assertEqual(json.loads(manifest.read_text('utf-8'))['signing']['publisher_key'],key)
        public.write_text('ed25519:'+base64.b64encode(b'B'*32).decode(),'utf-8')
        with self.assertRaises(ValueError):configure(public,manifest)
        public.write_text('ed25519-secret:INERT-NOT-A-KEY','utf-8')
        with self.assertRaises(ValueError):configure(public,manifest)
        self.assertEqual(json.loads(manifest.read_text('utf-8'))['signing']['publisher_key'],key)


if __name__=='__main__':unittest.main()
