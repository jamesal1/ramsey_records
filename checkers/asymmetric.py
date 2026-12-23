"""Check an asymmetric extension relative to a verified parent. See proofs/COPIES.md."""
from pathlib import Path
import subprocess
import sys
import tempfile

from graph_io import load_graph, encode_graph6, sha256_file


def members(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask ^= low


def verify(path, h, d, t):
    if not __debug__:
        raise ValueError("Enable assertions")
    base, digest = {
        510: (27, '4a37d8dca4707b5d8bf91692370f83e3fb8bc0fd3caddb7c20cedd55d6b1d48c'),
        761: (36, '45ae070f451e19774ac4754b1404982e83a666c12f71258eb5082aff7e6fd69f'),
        941: (40, '0e7b62a5b4da57c5909f8baa725d2ca788cd938aad954ab7f6f2dd0f953dd512'),
    }[h]
    n, edges = load_graph(path)
    assert 0 < d < n-h and t > base
    rows = [0]*n
    for x, y in edges:
        rows[x] |= 1 << y
        rows[y] |= 1 << x
    import hashlib
    parent = encode_graph6(h, [(x,y) for x,y in edges if y<h])+'\n'
    assert hashlib.sha256(parent.encode()).hexdigest() == digest
    print('Parent', h, 'assumed independence at most', base-1, digest, flush=True)
    # Check the two largest vertices of a putative K4.
    for x, row in enumerate(rows):
        for y in members(row & ((1 << x)-1)):
            both = row & rows[y] & ((1 << y)-1)
            for z in members(both):
                assert not rows[z] & both
    mask = (1 << h)-1
    core = [r & mask for r in rows[:h]]
    anchors = [core.index(r & mask) for r in rows[h+d:]]
    assert len(set(anchors)) == len(anchors)
    print('No K4. Donor order', d, 'anchors', anchors, flush=True)
    # Merge both endpoints of each pair in the auxiliary graph.
    B = [row >> h for row in rows[h:]]
    for i,x in enumerate(anchors, d):
        for j,y in enumerate(anchors, d):
            if core[x] >> y & 1:
                assert B[i] >> j & 1
        for j in members((rows[x] >> h) & ((1 << d)-1)):
            B[i] |= 1 << j
            B[j] |= 1 << i
    m = len(B)
    assert m < 1024
    with tempfile.TemporaryDirectory() as wd:
        exe, f = Path(wd)/'check', Path(wd)/'aux.g6'
        f.write_text(encode_graph6(m, [(i,j) for i in range(m) for j in members(B[i]) if i<j])+'\n')
        subprocess.run(['cc','-O3',Path(__file__).with_name('kcheck.c'),'-o',exe],check=True)
        subprocess.run([exe,f,str(m+1),str(t-base+1)],check=True)
    print('PASS relative to parent', n, 'K4', f'K{t}', sha256_file(path))


if __name__ == '__main__':
    verify(sys.argv[1], *map(int, sys.argv[2:]))
