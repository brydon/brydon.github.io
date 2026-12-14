"""Independent tests of the two extensions. Run in the directory containing check.py."""
from collections import Counter
from check import coefficients, value, prime_base, invariant, partitions, require

def signature(parts, extra):
    plain = tuple(r for r in parts if r not in extra)
    return invariant(plain), tuple(parts.count(r) for r in extra)

def groups(weight, extra, eligible, chosen=()):
    if weight == 0:
        yield chosen
        return
    for i, v in enumerate(eligible):
        if v > weight:
            break
        yield from groups(weight-v, extra, eligible[i:], chosen + (v,))

def compare(maxweight, extra):
    ok = [v for v in range(1,maxweight+1) if v==1 or prime_base(v) or v in extra]
    count=0
    for n in range(1,maxweight+1):
        bypoly, bydata = {}, {}
        for p in groups(n,extra,ok):
            f, s = coefficients(p), signature(p,extra)
            require(bypoly.setdefault(f,s)==s,p)
            require(bydata.setdefault(s,f)==f,p)
            count+=1
    print('Extra parts',extra,'through weight',maxweight,':',count,'partitions')
for x in [6,10,14,22]:
    compare(28,(x,))
compare(32,(15,))
# The same radical at distinct sizes and a repeated extra size.
for x in [(15,45),(15,15,45),(15,45,75)]:
    assert coefficients(x+(4,2))==coefficients(x+(4,1,1))
    assert coefficients(x+(4,2))!=coefficients((15,)*(sum(x)//15)+(4,2))
print('Additional shared-radical tests passed')
count=0
for n in range(1,37):
    hist={q:{} for q in [3,5,7,9,11,13,17,19,23,25,27,29,31]}
    for p in partitions(n, True):
        m=Counter(p)
        if m[1]>2 or any(v>1 for k,v in m.items() if k>1):
            continue
        c=coefficients(p)
        for q,h in hist.items():
            require(h.setdefault(value(c,q),c)==c,(p,q))
            count+=1
print('Single-field comparisons',count)
