"""Run the fast verification suite in a temporary copy. Standard-library Python."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,sys,subprocess,hashlib
here=Path(__file__).resolve().parent
def compare(a,b):
    assert a.read_text(encoding='utf-8-sig').splitlines()==b.read_text(encoding='utf-8-sig').splitlines(),a
def run(folder,name):
    return subprocess.run([sys.executable,'-B',name],cwd=folder,check=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run Python with assertions enabled")
    for row in (here/'SHA256SUMS').read_text().splitlines():
        sha,name=row.split('  ',1)
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==sha,name
    print("Archive file digests match",flush=True)
    with TemporaryDirectory() as td:
        folder=Path(td)/'field'
        shutil.copytree(here/'field',folder)
        for name in ('residues.py','exact.py','bridge.py','crosscheck.py','certificate5.py'):
            run(folder,name)
        for table in ('residues.csv','exact_means.csv','bridge.csv'):
            compare(folder/table,here/'field'/table)
        print("Regenerated tables match",flush=True)
        for name in ('berry_test.py','lanes_check.py','scaling.py','check_relative.py'):
            run(here/'graphs',name)
    print('All fast verification steps completed')
