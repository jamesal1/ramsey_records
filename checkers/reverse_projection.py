"""Read a graph6 certificate for split projection with a doubled appendix."""
from projection import require, kcheck, masks_from_adj, load_g6, Path, sys, subprocess, tempfile, np

def verify(path,k,t,h,b,q):
    g=np.asarray(load_g6(path),dtype=np.uint8)
    n,N=4*h,len(g)
    m=N-n-b
    require(k>=5 and t==2*k-4+q and q>=2 and h>0 and 0<m<=min(b,h),'parameters')
    require(g.shape==(N,N) and np.array_equal(g,g.T) and not g.diagonal().any() and g.max()==1,'adjacency')
    H,A=g[:h,:h],g[n:n+b,n:n+b]
    z=np.arange(n)
    opp=(z[:,None]//h ^ (z//h))==1
    G=np.where(opp,z[:,None]%h==z%h,H[z[:,None]%h,z%h]).astype('B')
    require(np.array_equal(g[:n,:n],G),'core')
    S=[];F=[]
    for i in range(m):
        rows=np.flatnonzero((A==g[n+b+i,n:n+b]).all(axis=1))
        require(len(rows)==1,'ambiguous appendix copy')
        y=rows[0]
        s=g[n+y,:n]+g[n+b+i,:n]
        require(s.max()==1,'partition')
        # A closed neighbourhood differs from the open row only at x.
        xs=np.flatnonzero(s)
        cand=[x for x in xs if np.count_nonzero(G[x]!=s)==1]
        require(len(cand)==1,'closed neighbourhood')
        S.append(y);F.append(cand[0])
    S,F=np.array(S),np.array(F)
    require(len(set(S))==m,'distinct appendix vertices')
    # Two doubled pairs can project to the same point only when the
    # original appendix vertices are adjacent, so they cannot co-occur.
    same=(F[:,None]==F)&~np.eye(m,dtype=bool)
    require((same<=A[np.ix_(S,S)]).all(),'collision on an independent pair')
    if same.any():print('repeated-label pairs',int(np.tril(same,-1).sum()),flush=True)
    p=np.r_[np.arange(b),S]
    require(np.array_equal(g[n:,n:],A[np.ix_(p,p)]),'appendix blowup')
    require((G[np.ix_(F,F)]<=A[np.ix_(S,S)]).all(),'uncovered core edge')
    used=np.zeros(b,dtype=bool);used[S]=True
    require(not g[n:n+b,:n][~used].any(),'edge at unmatched appendix vertex')
    ids=n+np.r_[S,b+np.arange(m)]
    cross=g[ids,:n]
    # In a single row there is no opposite identity edge, hence every
    # clique projects injectively to a clique of H (at most k-2).
    for i in (0,2*h):
        require(not (cross[:,i:i+h]&cross[:,i+h:i+2*h]).any(),'opposite edge in row')
    # For two adjacent endpoints the common labels must extend by one
    # of their assigned labels, leaving space for at most k-3 vertices.
    lab=np.tile(F%h,2)
    for i,j in zip(*np.nonzero(np.tril(g[np.ix_(ids,ids)],-1))):
        common=np.flatnonzero(cross[i]&cross[j])
        a=common[H[lab[i],common%h]==0]
        d=common[H[lab[j],common%h]==0]
        if lab[i]==lab[j]:
            # Every common clique avoiding a extends by the assigned
            # label. For one meeting a, find a common extension of
            # the exceptional vertex and all its possible clique mates.
            for v in a:
                nbr=common[G[v,common]!=0]
                points=np.r_[v,nbr]%h
                require(H[:,points].all(axis=1).any(),'no common extension at shared label')
        else:
            require(not np.intersect1d(a,d).size and not G[np.ix_(a,d)].any(),'two-row test')
    print('one- and two-row checks passed, doubled',m,'layer counts',np.bincount(F//h),
          'appendix-only edges',int(np.tril(A[np.ix_(S,S)]>G[np.ix_(F,F)],-1).sum()),flush=True)
    part=g[np.ix_(np.r_[z,ids],np.r_[z,ids])]
    data=f'{n} {2*m} {k}\n'.encode()+b'\n'.join((part+48).view('S'+str(len(part))).ravel())+b'\n'
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'mixed'
        subprocess.run(['g++','-std=c++17','-O3',str(Path(__file__).with_name('mixed.cpp')),'-o',str(exe)],check=True)
        result=subprocess.run([str(exe)],input=data,capture_output=True,timeout=600)
        require(result.returncode==0 and result.stdout.startswith(b'no mixed clique'),'mixed clique check failed')
        print(result.stdout.decode().strip(),flush=True)
        kcheck(masks_from_adj(A.tolist()),k,q,180,'appendix',tmp)
        kcheck(masks_from_adj(H.tolist()),k-1,k-1,180,'base',tmp)
    print(f'VERIFIED {path} {N+1} K{k}/K{t}',flush=True)

if __name__=='__main__':
    verify(sys.argv[1],*map(int,sys.argv[2:]))
