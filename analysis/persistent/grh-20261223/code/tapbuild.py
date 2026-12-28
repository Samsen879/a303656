"""Here: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/tapbuild.py 0 226 256 >.work/anchor_0_226_256.txt
Verify: python3 -I -B -S code/counttap.py audit .work/anchor_0_226_256.txt
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from counttap import make
# A block is only a choice of where to try a cheaper upper bound.
# Several complete alternatives may be inserted for the same B in different rows.
main=[(20,26),(21,28),(22,30),(23,30),(24,34),(25,34),(26,36),(27,38),
      (28,40),(29,40),(30,42),(31,44),(32,46),(33,48),(34,48),(35,48)]
more=[(20,24),(20,28),(21,26),(21,30),(22,28),(22,32),(23,32),(24,32),
      (24,36),(25,36),(26,38),(27,40),(28,42),(29,42),(30,44),(31,46)]
def pairs(i):
    opts=main+more
    if i<8:
        assert i>=0
        return opts[4*i:4*i+4]
    return [(k,48) for k in range(36+(i-8)*4,40+(i-8)*4) if k<=55]
def work(i,j,h):
    p=pairs(i)
    assert p and (j,h) in [(226,256),(256,284)]
    for l,b in p:
        make(l,b,j,h)
if __name__=='__main__':work(*map(int,sys.argv[1:]))
