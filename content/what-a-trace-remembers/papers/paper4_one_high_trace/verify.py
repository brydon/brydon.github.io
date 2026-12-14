"""Verify supplied certificates and saved output tables using only the Python standard library."""
from pathlib import Path
import math, tempfile, hashlib, subprocess, sys, csv, shutil, zipfile
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
r=Path(__file__).resolve().parent
assert __debug__
if (r/'SHA256SUMS').exists():
    for line in (r/'SHA256SUMS').read_text().splitlines():
        sha,path=line.split('  ',1)
        assert hashlib.sha256((r/path).read_bytes()).hexdigest()==sha,path
    print('File digests checked.',flush=True)
for z in (r/'background').glob('*.zip'):
    with zipfile.ZipFile(z) as zf:assert zf.testzip() is None
def run(path):
    print('Running',path.name,flush=True)
    subprocess.run([sys.executable,'-B',path.name],cwd=path.parent,check=True)
def read(name):
    with (r/'fields'/name).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
@lru_cache(None)
def orbit(q,d):
    return (q**d-sum(h*orbit(q,h) for h in range(1,d) if d%h==0))//d
def theory(q,j,p):
    if sum(p)<j:return F(0)
    assert sum(p)==j
    return -F(q,q-1)*math.prod(F(h*(orbit(q,h)-l),q**h) for h,m in Counter(p).items() for l in range(m))
def from_counts(q,g,j,k):
    obs=read('point_counts.csv' if q==3 else 'exact_means.csv')
    num=0
    for a in obs:
        if int(a['genus'])==g:
            num+=int(a.get('N',a.get('count')))*F(a['Y'+str(j)])*(q+1-int(a.get('K',a.get('points'))))**k
    return num/((q-1)*q**(2*g+(k+j)//2))
mixed=read('mixed.csv')
assert len(mixed)==184
for a in mixed:
    q,g,j=map(int,(a['q'],a['genus'],a['j']))
    p=tuple(map(int,a['partition'].split('+'))) if a['partition']!='0' else ()
    k=sum(p)
    assert k<=j and (k+j)%2==0
    assert F(a['observed'])==F(int(a['numerator']),(q-1)*q**(3*g+(k+j)//2))
    assert int(a['Haar'])==-int(k==j) and F(a['leading'])==theory(q,j,p)
    if j<=3 and all(d==1 for d in p):
        assert F(a['observed'])==from_counts(q,g,j,k)
for g,row in [(5,[-600591,-242959,-61742]),(10,[-600000,-240000,-47999])]:
    assert [round(10**6*from_counts(5,g,j,j)) for j in range(3,6)]==row
assert [theory(5,j,(1,)*j) for j in range(3,6)]==[F(-3,5),F(-6,25),F(-6,125)]
print('Mixed moments and exact numerators checked.',flush=True)
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'fields'
    shutil.copytree(r/'fields',path)
    for fn in ('checkone.py','run_fields.py','certificate7.py','bounds.py'):run(path/fn)
    assert (path/'direct_means.csv').read_text().splitlines()==(r/'fields/direct_means.csv').read_text().splitlines()
for fn in ('graph/covers_check.py','graph/chain_check.py','tensor/check_inverse.py','weil/predict.py'):run(r/fn)
def ratios(names):
    result={}
    for name in names:
        d=(r/'weil'/name).read_bytes()
        for line in d.decode('utf-16' if d[:2] in [b'\xff\xfe',b'\xfe\xff'] else 'utf-8-sig').splitlines():
            v=line.split()
            if v and v[0].isdigit():result[tuple(v[:2])]=tuple(F(v[k]) for k in (6,12,18))
    return result
runs=ratios(['run392.txt','heldout230.txt'])
assert len(runs)==4 and runs==ratios(['dual400.txt'])
assert len(ratios(['strict415.txt']))==5
print('All packaged checks passed. Numerical agreement is not an interval certificate.',flush=True)
