"""Independent reconstruction in F3[X]/(X^4-X-1)."""
import sys,itertools,hashlib
from pathlib import Path
def plus(x,y):
    return sum(((x//b+y//b)%3)*b for b in [1,3,9,27])
def neg(y):return plus(y,y)
def build():
    c={};x=1
    for j in range(80):
        assert x not in c
        c[x]=j%4
        x=plus(x*3%81,(x//27)*4)
    assert x==1 and len(c)==80 and 0 not in c
    def red(i,j):
        a,t=divmod(i,81);b,u=divmod(j,81)
        if a==4 and b==4:return True
        if a==4 or b==4:return ((t+b if a==4 else u+a)%4)==0
        return t==u or c[plus(t,neg(u))]==(a+b)%4
    R=[sum(1<<j for j in range(328) if j!=i and red(i,j)) for i in range(328)]
    assert all(v.bit_count()==84 for v in R)
    return R
def encode(R):
    bits=[(r>>j)&1 for i,r in enumerate(R) for j in range(i)]
    bits.extend([0]*(-len(bits)%6))
    return bytes([126,63,68,71]+[63+sum(b<<(5-j) for j,b in enumerate(bits[i:i+6])) for i in range(0,len(bits),6)])+b'\n'
def vertices(P):
    while P:
        u=P&-P;P-=u;yield u.bit_length()-1
def clique(G,P,k):
    global nodes
    if k==0:return []
    if P.bit_count()<k:return
    nodes+=1
    if nodes>1000000:raise RuntimeError('cap')
    order=[];col=0;rem=P
    while rem:
        col+=1;s=rem
        while s:
            u=s&-s;i=u.bit_length()-1;rem^=u;s&=rem&~G[i]
            if col>=k:order.append(i)
    for i in reversed(order):
        v=clique(G,P&G[i],k-1)
        if v is not None:return v+[i]
        P^=1<<i
def test():
    global nodes
    import random
    gen=random.Random(3745);nodes=0
    for j in range(200):
        n=12;G=[0]*n;k=2+j%6
        for x,y in itertools.combinations(range(n),2):
            if gen.random()<.1+.1*(j%9):G[x]|=1<<y;G[y]|=1<<x
        found=clique(G,(1<<n)-1,k)
        assert (found is not None)==any(all(G[i]>>l&1 for i,l in itertools.combinations(v,2)) for v in itertools.combinations(range(n),k))
    print('PASS 200 held-out decisions')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    test();R=build();raw=encode(R)
    if len(sys.argv)!=3 or sys.argv[2] not in ('K23','J23'):sys.exit('usage: q81.py GRAPH K23|J23')
    assert Path(sys.argv[1]).read_bytes()==raw
    print(hashlib.sha256(raw).hexdigest())
    for x in range(328):
        for y in vertices(R[x]):
            if y<=x:continue
            for z in vertices(R[x]&R[y]):
                if z>y:assert (R[x]&R[y]&R[z]).bit_count()<=1
    B=[((1<<328)-1)^r^(1<<i) for i,r in enumerate(R)]
    nodes=0
    for j in (81,162,243):
        assert clique(B,B[324]&B[j],21) is None
    print('PASS 328 J5 K23',nodes,flush=True)
    if len(sys.argv)>2 and sys.argv[2]=='K23':sys.exit()
    for j in [325,326,0]:
        assert R[324]>>j&1
        v=clique(B,B[324]&B[j],21)
        if v is not None:
            v+=[324,j]
            assert len(set(v))==23 and sum(R[x]>>y&1 for x,y in itertools.combinations(v,2))==1
            print('FOUND J23',*v);sys.exit(1)
    else:print('PASS 328 J5 J23',nodes)
