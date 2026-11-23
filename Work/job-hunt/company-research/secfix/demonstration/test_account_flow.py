"""Frozen expected outcomes and independent failure injection for local demonstration."""
import copy
import json
import tempfile
import unittest
from datetime import date
from pathlib import Path
from account_flow import connect, domain_of, ingest, deliver, snapshot

TODAY = date(2026, 11, 11)
FIXTURE = json.loads(Path(__file__).with_name('fixture.json').read_text())

class AccountFlowTests(unittest.TestCase):
    def setUp(self):
        self.db = connect(':memory:')
    def tearDown(self):
        self.db.close()
    def test_frozen_decisions_and_one_assignment(self):
        expected = ['review now','watch','needs review','needs review','suppressed','watch']
        self.assertEqual([ingest(self.db,event,TODAY) for event in FIXTURE], expected)
        deliver(self.db)
        self.assertEqual([(r['domain'],r['owner']) for r in snapshot(self.db)['assignments']], [('alpha.example','review owner')])
        self.assertEqual(len(snapshot(self.db)['accounts']),6)
    def test_replay_and_domain_normalization(self):
        event=FIXTURE[0]
        ingest(self.db,event,TODAY); deliver(self.db)
        before=snapshot(self.db)
        self.assertEqual(ingest(self.db,event,TODAY),'replayed')
        deliver(self.db)
        self.assertEqual(snapshot(self.db),before)
        self.assertEqual(domain_of('HTTPS://WWW.ALPHA.EXAMPLE/path'),'alpha.example')
        self.assertNotEqual(domain_of('subsidiary.alpha.example'),domain_of('alpha.example'))
    def test_conflicting_replay_rejected(self):
        ingest(self.db,FIXTURE[0],TODAY)
        changed=copy.deepcopy(FIXTURE[0]);changed['enterprise_security_request']=False
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            ingest(self.db,changed,TODAY)
        self.assertEqual(self.db.execute('SELECT count(*) FROM events').fetchone()[0],1)
    def test_failure_before_sink_write_remains_pending_and_recovers(self):
        ingest(self.db,FIXTURE[0],TODAY)
        def failed(row):raise OSError('Injected destination outage')
        deliver(self.db,failed)
        row=snapshot(self.db)['outbox'][0]
        self.assertEqual((row['status'],row['attempts']),('pending',1))
        self.assertEqual(snapshot(self.db)['assignments'],[])
        deliver(self.db)
        self.assertEqual(snapshot(self.db)['outbox'][0]['status'],'delivered')
        self.assertEqual(len(snapshot(self.db)['assignments']),1)
    def test_lost_acknowledgement_after_write_does_not_duplicate(self):
        ingest(self.db,FIXTURE[0],TODAY)
        def lost_ack(row):
            with self.db:
                self.db.execute('INSERT INTO assignments VALUES (?,?,?)',(row['domain'],row['owner'],row['event_id']))
            raise TimeoutError('Injected acknowledgement loss')
        deliver(self.db,lost_ack)
        self.assertEqual(snapshot(self.db)['outbox'][0]['status'],'pending')
        deliver(self.db)
        self.assertEqual(len(snapshot(self.db)['assignments']),1)
        self.assertEqual(snapshot(self.db)['outbox'][0]['attempts'],2)
    def test_stale_event_cannot_overwrite_newer_account(self):
        ingest(self.db,FIXTURE[0],TODAY)
        older=copy.deepcopy(FIXTURE[0]);older.update(event_id='older-event',observed_at='2026-11-01',suppressed=True)
        self.assertEqual(ingest(self.db,older,TODAY),'ignored older event')
        deliver(self.db)
        self.assertEqual(snapshot(self.db)['accounts'][0]['decision'],'review now')
    def test_suppression_cancels_pending_and_existing_assignment(self):
        ingest(self.db,FIXTURE[0],TODAY);deliver(self.db)
        suppressed=copy.deepcopy(FIXTURE[0]);suppressed.update(event_id='new-suppression',suppressed=True,observed_at='2026-11-11')
        ingest(self.db,suppressed,TODAY);deliver(self.db)
        self.assertEqual(snapshot(self.db)['assignments'],[])
        self.assertEqual(snapshot(self.db)['accounts'][0]['decision'],'suppressed')
    def test_invalid_data_leaves_no_partial_record(self):
        for edits in [{'domain':''},{'event_id':''},{'observed_at':'bad-date'},{'observed_at':'2026-11-12'},{'source_url':'file:///secret'}]:
            event=copy.deepcopy(FIXTURE[0]);event.update(edits)
            with self.assertRaises(ValueError):ingest(self.db,event,TODAY)
        self.assertEqual(self.db.execute('SELECT count(*) FROM events').fetchone()[0],0)
    def test_pending_delivery_survives_database_restart(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'state.sqlite';db=connect(path)
            ingest(db,FIXTURE[0],TODAY);db.close()
            db=connect(path);deliver(db)
            self.assertEqual(len(snapshot(db)['assignments']),1)
            self.assertEqual(snapshot(db)['outbox'][0]['status'],'delivered');db.close()

if __name__ == '__main__':unittest.main(verbosity=2)
