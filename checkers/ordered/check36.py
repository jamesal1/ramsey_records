"""Certify an ordered six-then-six witness from the whole graph6 file."""
from hashlib import sha256
from pathlib import Path
import sys
from importlib.util import spec_from_file_location,module_from_spec
here=Path(__file__).resolve().parent
from check import decode,check_lift,obstruction,row3

def lemma():
    spec=spec_from_file_location('proof36',here/'templates.py')
    proof=module_from_spec(spec)
    spec.loader.exec_module(proof)
    proof.verify()

def verify(path,N,s,t):
    if not __debug__:raise ValueError('Use assertions')
    assert s==10 and 10<=t<=25 and N%36==0 and 108<=N<=4096
    raw=Path(path).read_bytes()
    A=decode(raw)
    assert len(A)==N
    G=check_lift(check_lift(A,5),5)
    assert 36*len(G)==N and obstruction(G,5) is None
    row3(G,t-3)
    print('PASS',N,'K10',f'K{t}',sha256(raw).hexdigest(),flush=True)

if __name__=='__main__':
    lemma()
    verify(sys.argv[1],*map(int,sys.argv[2:]))
