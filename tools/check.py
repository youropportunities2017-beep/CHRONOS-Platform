"""Run every project check; does not touch a live database."""
import pathlib, subprocess, sys, shutil
root=pathlib.Path(__file__).resolve().parents[1]
node=shutil.which('node')
if not node: raise SystemExit('Node.js is required for JavaScript checks.')
commands=[[node,'--check',str(p)] for p in sorted((root/'js').glob('*.js'))]
commands += [[node,str(p)] for p in sorted((root/'tests').glob('test_*.js'))]
commands += [[sys.executable,'-m','unittest','discover','-s','tests']]
for command in commands: subprocess.run(command,cwd=root,check=True)
print('All configured checks passed.')
