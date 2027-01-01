#!/usr/bin/env python3
"""R05.1 P0-03 atomic nonce consumption via SQLite UNIQUE insert (BEGIN IMMEDIATE).
Fixed location: production/.gate_nonces.db ; test mode may set GATE_NONCE_DB.
DB carries installation_id pinned in trusted config (nonce_installation_id);
a replaced/foreign DB is BLOCK. Nonce bound to task/manifest/executor/credential."""
import sqlite3,os,hashlib,datetime
from pathlib import Path
HERE=Path(__file__).parent.resolve()
class NonceError(Exception):
    def __init__(self,code,msg=""): self.code=code; super().__init__(f"{code} {msg}")
def db_path():
    if os.environ.get("GATE_TEST_MODE")=="1" and os.environ.get("GATE_NONCE_DB"):
        return Path(os.environ["GATE_NONCE_DB"])
    if os.environ.get("GATE_NONCE_DB") and Path(os.environ["GATE_NONCE_DB"]).resolve()!=HERE/".gate_nonces.db":
        raise NonceError("NONCE_STORE_OVERRIDE","caller cannot specify nonce store in production")
    return HERE/".gate_nonces.db"
def _conn(installation_id):
    p=db_path(); p.parent.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(str(p),timeout=10,isolation_level=None)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY,v TEXT)")
    con.execute("CREATE TABLE IF NOT EXISTS consumed(nonce TEXT PRIMARY KEY,task_id TEXT,manifest_digest TEXT,executor TEXT,credential_id TEXT,expires_at TEXT,consumed_at TEXT)")
    row=con.execute("SELECT v FROM meta WHERE k='installation_id'").fetchone()
    if row is None:
        if installation_id: con.execute("INSERT INTO meta VALUES('installation_id',?)",(installation_id,))
    elif installation_id and row[0]!=installation_id:
        con.close(); raise NonceError("NONCE_STORE_REPLACED","installation_id mismatch")
    return con
def consume(nonce,task_id,manifest_digest,executor,credential_id,expires_at,installation_id=None):
    if not nonce or len(nonce)<16: raise NonceError("EXEC_NONCE_INVALID")
    con=_conn(installation_id)
    try:
        con.execute("BEGIN IMMEDIATE")
        try:
            con.execute("INSERT INTO consumed VALUES(?,?,?,?,?,?,?)",
                (nonce,task_id,manifest_digest,executor,credential_id,expires_at,
                 datetime.datetime.now(datetime.timezone.utc).isoformat()))
        except sqlite3.IntegrityError:
            con.execute("ROLLBACK"); raise NonceError("EXEC_NONCE_REUSED",nonce[:8])
        con.execute("COMMIT")
    finally: con.close()
    return True
def is_consumed(nonce,installation_id=None):
    con=_conn(installation_id)
    try: return con.execute("SELECT 1 FROM consumed WHERE nonce=?",(nonce,)).fetchone() is not None
    finally: con.close()
