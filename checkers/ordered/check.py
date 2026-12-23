"""Replay the ordered lifts. See proofs/ORDERED.md for the implications."""
import sys, hashlib, subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
def decode(raw):
    s = [x-63 for x in raw.rstrip(b'\n')]
    assert all(0 <= x < 64 for x in s)
    p = 4 if s[0]==63 else 1
    n = s[0] if p==1 else (s[1]<<12)+(s[2]<<6)+s[3]
    assert 1<=n<=4096 and len(s)==p+(n*(n-1)//2+5)//6
    A = [0]*n
    for j in range(1,n):
        for i in range(j):
            q,r = divmod(j*(j-1)//2+i,6)
            if s[p+q] & (32>>r):
                A[i] |= 1<<j
                A[j] |= 1<<i
    return A

def members(X):
    while X:
        v = X & -X
        X ^= v
        yield v.bit_length()-1

def obstruction(A,k):
    for a in range(len(A)):
        for c in members(A[a]&(-2<<(a+1))):
            B = ((1<<c)-1)&(-2<<a)
            for d in members(A[a]&(-2<<c)):
                Bd = B&A[d]
                if not Bd:
                    continue
                if k==5:
                    for b in members(Bd):
                        E = A[b]&A[c]&(-2<<d)
                        if E:
                            return [a,b,c,d,next(members(E))]
                else:
                    C = A[a]&A[c]&(-2<<d)
                    for e in members(C):
                        Be = Bd&A[e]
                        if not Be:
                            continue
                        for f in members(C&A[d]&(-2<<e)):
                            for b in members(Be&A[f]):
                                G = A[b]&A[c]&A[d]&A[e]&(-2<<f)
                                if G:
                                    return [a,b,c,d,e,f,next(members(G))]

def check_lift(A,k):
    assert k in (5,7)
    m = 6 if k==5 else 5
    n,rem = divmod(len(A),m)
    assert rem==0
    full = (1<<m)-1
    G = [0]*n
    for i in range(n):
        for j in range(i,n):
            join = i!=j and (A[m*i]>>(m*j))&1
            if join:
                G[i] |= 1<<j
                G[j] |= 1<<i
            for u in range(m):
                if i==j:
                    expected = (56 if u<3 else 7) if k==5 else (1<<((u+2)%5))|(1<<((u-2)%5))
                elif join:
                    expected = full
                else:
                    step = 3*(u//3)+(u+1)%3 if k==5 else (u+1)%5
                    expected = 1<<step
                assert ((A[m*i+u]>>(m*j))&full)==expected, (i,j,u)
    return G

def row3(G,t):
    # t is the second target after one lift.
    n = len(G)
    assert 3<=n<=256 and 7<=t<=50
    bits = ''.join(str(G[j]>>i&1) for j in range(n) for i in range(j))
    header = [n] if n<63 else [63,0,n//64,n%64]
    raw = bytes(x+63 for x in header+[int(bits[i:i+6].ljust(6,'0'),2) for i in range(0,len(bits),6)])+b'\n'
    assert decode(raw)==G
    with tempfile.TemporaryDirectory() as wd:
        f = Path(wd)/'base.g6'
        f.write_bytes(raw)
        exe = Path(wd)/'check'
        subprocess.run(['cc','-O3','-DMAXN=256',ROOT/'kcheck.c','-o',exe],check=True)
        subprocess.run([exe,f,'3',str(t-3)],check=True)


def verify(path,t):
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    raw = Path(path).read_bytes()
    G = check_lift(decode(raw),5)
    assert obstruction(G,5) is None
    row3(G,t)
    print('PASS',6*len(G),'K5',f'K{t}',hashlib.sha256(raw).hexdigest())

if __name__ == '__main__':
    verify(sys.argv[1], int(sys.argv[2]))
