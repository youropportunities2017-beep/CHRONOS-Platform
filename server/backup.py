"""Offline SQLite backup; never exposed through HTTP."""
import argparse, sqlite3, os
from pathlib import Path
from contextlib import closing

def backup(source, target):
    source, target = Path(source).resolve(), Path(target).resolve()
    if not source.is_file(): raise ValueError('Source database does not exist')
    if target.exists(): raise ValueError('Destination already exists')
    fd=os.open(target,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600); os.close(fd)
    try:
        with closing(sqlite3.connect(source.as_uri()+'?mode=ro',uri=True)) as src, closing(sqlite3.connect(target)) as dst:
            src.backup(dst)
            if dst.execute('PRAGMA integrity_check').fetchone()[0]!='ok': raise ValueError('Backup integrity failed')
    except Exception:
        target.unlink(missing_ok=True); raise
    return target

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('destination'); p.add_argument('--source',default=os.environ.get('CHRONOS_DB',str(Path.home()/'.chronos-alpha.sqlite3'))); a=p.parse_args(); print(backup(a.source,a.destination))
