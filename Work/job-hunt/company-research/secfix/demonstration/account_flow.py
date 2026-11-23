"""Local synthetic account evidence and routing demonstration. Standard library only."""
import argparse
import hashlib
import json
import sqlite3
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def domain_of(value):
    parsed = urlsplit(value if "://" in value else "https://" + value)
    if parsed.username or parsed.password or parsed.port:
        raise ValueError("Credentials and ports are not accepted for account domains")
    domain = (parsed.hostname or "").lower().rstrip(".")
    if domain.startswith("www."):
        domain = domain[4:]
    if not domain or "." not in domain or any(c.isspace() for c in domain):
        raise ValueError("Account domain missing or malformed")
    # Keep subdomains: do not assume distinct entities share one buying committee.
    return domain


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE IF NOT EXISTS events (
            event_id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, domain TEXT NOT NULL,
            payload TEXT NOT NULL, decision TEXT NOT NULL, reason TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS accounts (
            domain TEXT PRIMARY KEY, decision TEXT NOT NULL, reason TEXT NOT NULL,
            owner TEXT, event_id TEXT NOT NULL, observed_at TEXT NOT NULL,
            source_url TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS outbox (
            event_id TEXT PRIMARY KEY, domain TEXT NOT NULL, owner TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending', attempts INTEGER NOT NULL DEFAULT 0,
            last_error TEXT);
        CREATE TABLE IF NOT EXISTS assignments (
            domain TEXT PRIMARY KEY, owner TEXT NOT NULL, event_id TEXT NOT NULL);
    """)
    return db


def decide(event, today):
    if event.get("suppressed"):
        return "suppressed", "Suppression flag requires no sales assignment", None
    observed = date.fromisoformat(event["observed_at"])
    age = (today - observed).days
    if age < 0:
        raise ValueError("Evidence date is in the future")
    if not event.get("source_url") or not event.get("evidence"):
        return "needs review", "Evidence text and source reference required", None
    source = urlsplit(event["source_url"])
    if source.scheme not in ("https", "http") or not source.hostname:
        raise ValueError("Evidence source must be a web reference")
    if age > 90:
        return "needs review", "Evidence older than demonstration freshness window", None
    if event.get("enterprise_security_request") is True:
        return "review now", "Explicit enterprise security request in synthetic evidence", "review owner"
    return "watch", "No explicit enterprise security request; funding alone is insufficient", None


def ingest(db, event, today):
    event_id = event.get("event_id")
    if not isinstance(event_id, str) or not event_id.strip():
        raise ValueError("Event identity required")
    # Policy date participates in replay identity: avoid silently reusing a stale decision.
    payload = json.dumps(event, sort_keys=True, separators=(",", ":"))
    fingerprint = hashlib.sha256((today.isoformat() + payload).encode()).hexdigest()
    previous = db.execute("SELECT fingerprint FROM events WHERE event_id=?", (event_id,)).fetchone()
    if previous:
        if previous[0] != fingerprint:
            raise ValueError("Conflicting event replay; supply a new event identity")
        return "replayed"
    domain = domain_of(event.get("domain", ""))
    decision, reason, owner = decide(event, today)
    observed = date.fromisoformat(event["observed_at"]).isoformat()
    current = db.execute("SELECT observed_at FROM accounts WHERE domain=?", (domain,)).fetchone()
    if current and observed < current[0]:
        decision, reason, owner = "ignored older event", "Newer account evidence already exists", None
    with db:
        db.execute("INSERT INTO events VALUES (?,?,?,?,?,?)", (event_id, fingerprint, domain, payload, decision, reason))
        if decision != "ignored older event":
            db.execute("""INSERT INTO accounts VALUES (?,?,?,?,?,?,?)
                ON CONFLICT(domain) DO UPDATE SET decision=excluded.decision,
                reason=excluded.reason,owner=excluded.owner,event_id=excluded.event_id,
                observed_at=excluded.observed_at,source_url=excluded.source_url""",
                (domain, decision, reason, owner, event_id, observed, event.get("source_url", "")))
            # New evidence supersedes undelivered and delivered local assignments alike.
            db.execute("UPDATE outbox SET status='superseded' WHERE domain=? AND status='pending'", (domain,))
            if owner:
                db.execute("INSERT INTO outbox(event_id,domain,owner) VALUES (?,?,?)", (event_id, domain, owner))
            else:
                db.execute("DELETE FROM assignments WHERE domain=?", (domain,))
    return decision


def deliver(db, sink=None):
    """Sink must accept idempotency key event_id; default sink writes local assignments."""
    for row in db.execute("SELECT * FROM outbox WHERE status='pending' ORDER BY rowid").fetchall():
        with db:
            db.execute("UPDATE outbox SET attempts=attempts+1 WHERE event_id=?", (row['event_id'],))
        try:
            if sink:
                sink(dict(row))
            else:
                with db:
                    db.execute("""INSERT INTO assignments VALUES (?,?,?)
                        ON CONFLICT(domain) DO UPDATE SET owner=excluded.owner,event_id=excluded.event_id""",
                        (row['domain'], row['owner'], row['event_id']))
            with db:
                db.execute("UPDATE outbox SET status='delivered',last_error=NULL WHERE event_id=?", (row['event_id'],))
        except Exception as error:
            with db:
                db.execute("UPDATE outbox SET last_error=? WHERE event_id=?", (str(error), row['event_id']))


def snapshot(db):
    return {name: [dict(row) for row in db.execute("SELECT * FROM " + name + " ORDER BY " + key)]
            for name, key in [('accounts','domain'),('assignments','domain'),('outbox','event_id')]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=Path(__file__).with_name('fixture.json'))
    parser.add_argument('--database', type=Path, required=True)
    parser.add_argument('--as-of', required=True, type=date.fromisoformat)
    args = parser.parse_args()
    db = connect(args.database)
    for event in json.loads(args.input.read_text()):
        ingest(db, event, args.as_of)
    deliver(db)
    print(json.dumps(snapshot(db), indent=2))
    db.close()


if __name__ == '__main__':
    main()
