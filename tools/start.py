"""Start the loopback-only closed beta with a separate disposable test database."""
import os, pathlib, subprocess, sys
root=pathlib.Path(__file__).resolve().parents[1]
folder=pathlib.Path.home()/'.chronos-closed-beta'; folder.mkdir(mode=0o700,exist_ok=True)
env=os.environ.copy(); env.setdefault('CHRONOS_DB',str(folder/'test.sqlite3'))
print('Closed beta: use test data only. Server is local, not public.',flush=True)
subprocess.run([sys.executable,str(root/'server'/'app.py')],cwd=root,env=env,check=True)
