"""Run the local fixture with an isolated temporary database and verify safe replay."""
import json
import tempfile
from datetime import date
from pathlib import Path
from account_flow import connect, ingest, deliver, snapshot

def main():
    fixture = json.loads(Path(__file__).with_name('fixture.json').read_text())
    with tempfile.TemporaryDirectory(prefix='secfix-learning-') as folder:
        db = connect(Path(folder) / 'demonstration.sqlite')
        for event in fixture:
            ingest(db, event, date(2026, 11, 11))
        deliver(db)
        first = snapshot(db)
        for event in fixture:
            ingest(db, event, date(2026, 11, 11))
        deliver(db)
        assert snapshot(db) == first, 'Replay changed the output'
        print(json.dumps(first, indent=2))
        print('Replay check passed. Synthetic data only; no external systems touched.')
        db.close()

if __name__ == '__main__':
    main()
