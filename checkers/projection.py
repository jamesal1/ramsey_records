"""Verify an inside-layer gluing using graph6 alone and the numerical parameters."""
from pathlib import Path
import sys
import tempfile
import subprocess
import numpy as np

from xsr import kcheck, check_additions, fail, write, load_g6, masks_from_adj, HERE

def require(condition,msg):
    if not condition:fail(msg)

def verify(path,k,t,h,b,q):
    g=np.asarray(load_g6(path),dtype=np.uint8)
    n,N=4*h,len(g)
    m=N-n-b
    require(k>=5 and t==2*k-4+q and q>=2 and h>0 and b>0 and 0<m<=h,'parameters')
    require(g.shape==(N,N) and np.array_equal(g,g.T) and not g.diagonal().any() and g.max()==1,'adjacency')
    B=g[:h,:h]
    A=g[n:n+b,n:n+b]
    # First reconstruct the pristine core, then recover each duplicate
    # from its rows to layers 2 and 3, where no changes are permitted.
    labels=np.arange(n)
    opp=(labels[:,None]//h ^ (labels//h))==1
    G=np.where(opp,labels[:,None]%h==labels%h,B[labels[:,None]%h,labels%h]).astype('B')
    C=g[n+b:,:n]
    F=[];S=[]
    closed=A+np.eye(b,dtype=np.uint8)
    for i in range(m):
        poss=np.flatnonzero((B==C[i,2*h:3*h]).all(axis=1))
        candidates=[]
        for v in poss:
            for x in (v,v+h):
                row=G[x]
                if (C[i]<row).any() or ((C[i]>row)&~opp[x]).any():continue
                z=g[x,n:n+b]+g[n+b+i,n:n+b]
                for y in np.flatnonzero((closed==z).all(axis=1)):
                    candidates.append((x,y))
        require(len(candidates)==1,f'cannot identify copy {i}')
        x,y=candidates[0]
        F.append(x);S.append(y)
    F=np.array(F);S=np.array(S)
    require(len(set(F%h))==m,'duplicate base labels')
    used=np.zeros(n,dtype=bool);used[F]=True
    require(not g[:n,n:n+b][~used].any(),'cross edge with no matched endpoint')
    # In the expanded core, the only extra edges allowed are one per
    # appendix edge or collision missing from the matched core.
    idx=np.r_[labels,np.arange(n+b,N)]
    proj=np.r_[labels,F]
    actual=g[np.ix_(idx,idx)]
    expanded=G[np.ix_(proj,proj)]
    require(np.all(actual>=expanded),'missing inherited edge')
    extra=actual-expanded
    require(not extra[:n][~used].any(),'change outside doubled pairs')
    pairs=np.r_[F,n+np.arange(m)]
    diff=extra[np.ix_(pairs,pairs)]
    M=G[np.ix_(F,F)]
    T=A[np.ix_(S,S)]
    # A collision and a red edge both forbid full occupancy of
    # two pairs. For a collision we require the same repair.
    collision=(S[:,None]==S)&~np.eye(m,dtype=bool)
    if collision.any():
        print('reused appendix indices',m-len(set(S)),'collision repairs',
              int(np.tril(collision & (M==0),-1).sum()),flush=True)
    T=T | collision
    require(np.array_equal(diff.reshape(2,m,2,m).sum(axis=(0,2)),(T>M).astype(int)),'incorrect repair')
    require(not ((T>M)&~opp[np.ix_(F,F)]).any(),'nonopposite extra')
    add=[(int(x),int(y)) for x,y in zip(*np.nonzero(np.tril(extra,-1)))]
    print(f'base {h} appendix {b} doubled {m} within-layer disagreements {int(np.tril(M>T,-1).sum())}',flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        kcheck(masks_from_adj(A.tolist()),k,q,180,'appendix',tmp)
        # Every mixed clique lies inside this small graph, since the
        # remaining core vertices have no cross edges.
        cross=np.r_[F,np.arange(n,N)]
        part=g[np.ix_(cross,cross)]
        name=str(Path(tmp)/'mixed.g6')
        write(name,masks_from_adj(part.tolist()))
        exe=HERE/'kcheck'
        r=subprocess.run([str(exe),name,str(k),str(len(part)+1)],capture_output=True,text=True,timeout=180)
        require(not r.returncode and f'no K{k} in the graph' in r.stdout,'mixed clique check failed')
        print(f'mixed graph on {len(part)} vertices has no K{k}',flush=True)
        check_additions(masks_from_adj(actual.tolist()),add,k,180,tmp)
        kcheck(masks_from_adj(B.tolist()),k-1,k-1,180,'base',tmp)
    print(f'VERIFIED {path} {N+1} K{k}/K{t}',flush=True)

if __name__=='__main__':
    verify(sys.argv[1],*map(int,sys.argv[2:]))
