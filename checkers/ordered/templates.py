"""Independent of the benchmark panel. Finite proof for L6(L6)."""
from itertools import combinations
from pathlib import Path
import subprocess,tempfile

def inner_edge(u,v):
    assert u<v
    if u//6==v//6:return u//3%2!=v//3%2
    return u//3%2==v//3%2 and (v-u)%3==1

def verify():
    if not __debug__:raise ValueError('Use assertions')
    for a,b,c in combinations(range(30),3):
        assert not all(inner_edge(*e) for e in [(a,b),(a,c),(b,c)])
    for a,b,c,d,e in combinations(range(30),5):
        assert not all(inner_edge(*f) for f in [(a,c),(a,d),(b,d),(b,e),(c,e)])
    print('PASS empty base weighted cap 4',flush=True)
    expected={
        'single':[0,1,9,72,489,2640,10506,27020,33984,1674,0],
        'double':[0,276,3582726,3485490,1292387,237810,24606,900,25,0,1]
    }
    with tempfile.TemporaryDirectory() as d:
        for kind,counts in expected.items():
            src=Path(__file__).resolve().with_name(kind+'.cpp')
            exe=Path(d)/kind
            subprocess.run(['c++','-std=c++17','-O3',src,'-o',exe],check=True)
            result=subprocess.check_output([exe],text=True)
            keys=range(1,11) if kind=='single' else range(10,-1,-1)
            assert result==''.join(f'{i} {counts[i]}\n' for i in keys)
            print('PASS',kind,'states',sum(counts),'solutions 0',flush=True)
if __name__=='__main__':verify()
