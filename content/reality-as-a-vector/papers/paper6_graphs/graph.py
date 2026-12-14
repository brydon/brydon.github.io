"""Verify the local anticommuting covers and all graph bookkeeping up to six vertices."""
from itertools import combinations
from collections import Counter
from math import comb
def anticommute(a,b):
    return sum(x!='I' and y!='I' and x!=y for x,y in zip(a,b))%2==1
def star(d):
    count=Counter()
    for r in range(3):
        labels='XYZ'[r:]+'XYZ'[:r]
        terms=[labels[j]+'I'*j+axis+'I'*(d-1-j) for j in range(d) for axis in 'XYZ']
        terms.extend(v+'I'*d for v in labels[d:])
        assert all(anticommute(x,y) for x,y in combinations(terms,2))
        count.update(terms)
    assert sum(count.values())==9*d+3*(3-d)
    for a in 'XYZ':
        assert count[a+'I'*d]==3-d
        for j in range(d):
            for b in 'XYZ':assert count[a+'I'*j+b+'I'*(d-1-j)]==1
for i in range(1,4):star(i)
print('All three Pauli covers pass.')
total=0
for n in range(1,7):
    possible=list(combinations(range(n),2))
    for mask in range(1<<len(possible)):
        edges=[e for j,e in enumerate(possible) if mask>>j&1]
        degrees=Counter(x for e in edges for x in e)
        assert sum(2+degrees[i] for i in range(n))==2*(n+len(edges))
        assert n+len(edges)<=2**n-1
        for i,j in edges:
            if degrees[i]==degrees[j]==1:
                assert all((i,j)==e or (i not in e and j not in e) for e in edges)
        total+=1
print('Verified counting identities for',total,'labelled graphs.')
