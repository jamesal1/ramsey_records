"""Rule out K9 in aligned L6(L6(G)), given the original ordered base hypotheses.
G is a list of adjacency masks. Require Python assertions. See proofs/ORDERED.md.
"""
from itertools import combinations
from pathlib import Path
from functools import lru_cache
import subprocess,tempfile

def masks(P,A):
    n=len(P)
    if n==9:
        yield tuple(A),P
        return
    for x in range(3):
        for y in range(3):
            d=sum(1<<k for k,(i,j) in enumerate(P) if (i+1)%3!=x and (j+1)%3!=y)
            if any(d>>i&1 and A[i]&d for i in range(n)):continue
            if any(d>>b&1 and d>>u&1 and A[b]>>v&1 and A[v]&A[u]&((1<<b)-1) for b,u,v in combinations(range(1,n),3)):continue
            yield from masks(P+[(x,y)],[e|((d>>k&1)<<n) for k,e in enumerate(A)]+[d])

def detect(G,A,roots):
    n=len(G)
    m=len(A)
    seq=[0]*m
    def visit(D):
        if not D:return seq[:]
        i=min(D,key=lambda k:D[k].bit_count())
        V=D[i]
        while V:
            x=(V&-V).bit_length()-1
            V^=1<<x
            seq[i]=x
            E={}
            for j,L in D.items():
                if j==i:continue
                L&=((1<<x)-1 if j<i else -2<<x)
                if A[i]>>j&1:L&=G[x]
                if not L:break
                E[j]=L
            else:
                h=visit(E)
                if h:return h
    for root in range(roots):
        seq[0]=root
        h=visit({i:((1<<(n-m+1+i))-1)&(-1<<(root+i))&(G[root] if A[i]&1 else -1) for i in range(1,m)})
        if h:return h
def check(w):
    s=Path(__file__).resolve().with_name('double.cpp').read_text().replace('dfs(0,10)','dfs(0,9)').replace('k=10','k=9').replace('relaxed K10','relaxed K9')
    if w==2:
        s=s.replace('void dfs(int v,int rem) {','set<vector<int>> seen;\nvoid dfs(int v,int rem) {')
        i,j=s.index('    puts'),s.index('    exit(1);')+len('    exit(1);')
        s=s[:i]+'''    vector<int> key(A,A+v);
    key.insert(key.end(),sz,sz+v);
    if(!seen.insert(key).second)return;
    printf("T %d",v);
    for(int k=0;k<v;k++)printf(" %d %llx",A[k],word[k]);
    printf("\\n");return;'''+s[j:]
    if w==3:
        s=s.replace('mask[3]','mask[4]').replace('min(rem,2)','min(rem,3)').replace('v?1:2','v?1:3')
        s=s.replace('lengths[0]=1;', '''for(int x=0;x<36;x++)for(int y=x+1;y<36;y++)if(intra(x,y))
 for(int z=y+1;z<36;z++)if(intra(x,z)&&intra(y,z))
 mask[3].push_back((1ULL<<x)|(1ULL<<y)|(1ULL<<z));
 lengths[0]=1;''')
    with tempfile.TemporaryDirectory() as d:
        src=Path(d)/'trial.cpp'
        src.write_text(s)
        exe=Path(d)/'trial'
        subprocess.run(['c++','-std=c++17','-O3',src,'-o',exe],check=True)
        r=subprocess.run([exe],capture_output=True,text=True)
        assert r.returncode in (0,1)
        assert r.returncode==0
        return r.stdout
@lru_cache(None)
def demands():
    if not __debug__:raise ValueError('Use Python assertions')
    R=[]
    for line in check(2).splitlines():
        if line.startswith('T '):
            _,v,*t=line.split()
            assert int(v)==8 and len(t)==16
            R.append(tuple(map(int,t[::2])))
    assert len(R)==11
    # Any successful triple path in double.cpp exits with status 1.
    assert check(3).splitlines()[-1]=='0 0'
    S=dict(masks([(0,0)],[0]))
    assert len(S)==828
    return R+list(S)

def verify(G):
    n=len(G)
    for r in range(n):
        # Translate cyclic start r to zero, without assuming an automorphism.
        H=[(G[(x+r)%n]>>r)|((G[(x+r)%n]&((1<<r)-1))<<(n-r)) for x in range(n)]
        for i,A in enumerate(demands()):
            v=detect(H,A,1)
            if v:raise ValueError((i,r,v))
    return True

if __name__=='__main__':
    for A in demands():print(*A)
