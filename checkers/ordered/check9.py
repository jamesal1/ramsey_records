"""Exact 36-label K9 exclusion via cyclically ordered subgraph demands."""
import sys,random
from hashlib import sha256
from pathlib import Path
from itertools import combinations,chain
from functools import lru_cache
from check36 import here,decode,check_lift,obstruction,row3
import reject9

def cuts(G):
    n=len(G)
    mask=(1<<n)-1
    return {tuple((G[(x+r)%n]>>r)|((G[(x+r)%n]<<(n-r))&mask)
                  for x in range(n)) for r in range(n)}

def contains(G,L):
    for H in sorted(cuts(G)):
        for A in L:
            if reject9.detect(H,A,1):return True
    return False

@lru_cache(None)
def lemma():
    if not __debug__:raise ValueError('Use assertions')
    import importlib.util
    spec=importlib.util.spec_from_file_location('proof36',here/'templates.py')
    proof=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(proof)
    for k in [3,5]:
        for T in combinations(range(30),k):
            assert not all(proof.inner_edge(T[i],T[j]) for i,j in combinations(range(k),2)
                           if k==3 or j-i in (2,3))
    L=reject9.demands()
    assert len(set(L))==839
    for r,A in enumerate(L):
        assert len(A)==(8 if r<11 else 9)
        assert all(0<=d<1<<len(A) and not d>>i&1 for i,d in enumerate(A))
        assert all((A[i]>>j&1)==(A[j]>>i&1) for i,j in combinations(range(len(A)),2))
    print('PASS 839 K9 demands and independent-set cap',flush=True)
    return L

def tests():
    rng=random.Random(540199)
    hits=0
    for k in range(160):
        A=rng.choice(lemma()[:11] if k%2 else lemma()[11:])
        m=len(A)
        n=m+rng.randrange(4)
        G=[0]*n
        E=[(i,j) for i,j in combinations(range(m),2) if A[i]>>j&1]
        for i,j in combinations(range(n),2):
            if rng.randrange(7)<2:G[i]|=1<<j;G[j]|=1<<i
        if k%4<2:
            P=sorted(rng.sample(range(n),m))
            u=rng.randrange(m)
            P=P[u:]+P[:u]
            for i,j in E:G[P[i]]|=1<<P[j];G[P[j]]|=1<<P[i]
        exact=any(all(G[P[(i+u)%m]]>>P[(j+u)%m]&1 for i,j in E)
                  for P in combinations(range(n),m) for u in range(m))
        assert contains(G,[A])==exact
        hits+=exact
    assert 80<=hits<160
    print('PASS held-out cyclic occurrence tests 160 positives',hits,flush=True)

def verify(path,N,s,t):
    if not __debug__:raise ValueError('Use assertions')
    assert s==9 and 10<=t<=25 and N%36==0 and 324<=N<=4096
    raw=Path(path).read_bytes()
    A=decode(raw)
    assert len(A)==N
    G=check_lift(check_lift(A,5),5)
    assert 36*len(G)==N and obstruction(G,5) is None
    row3(G,t-3)
    assert not contains(G,lemma())
    print('PASS',N,'K9',f'K{t}',sha256(raw).hexdigest(),flush=True)

if __name__=='__main__':
    verify(sys.argv[1],*map(int,sys.argv[2:]))
