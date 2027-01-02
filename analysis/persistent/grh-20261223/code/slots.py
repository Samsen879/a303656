"""Here: python3 -I -B -S code/slots.py combined_47_12_50 tangent0_48_12_50 bonus_49_12_50"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from switch3 import root,up,val,make
def run(tags):
    ctx=make()
    print('tag theta x100, R x1e4 (-1 none), 3 costs x1e15 (-1 uses R=0)')
    for tag in tags:
        z=(root/('price'+tag+'.txt')).read_text().splitlines()
        u,=filter(lambda t:t.startswith('pay '),z)
        j,k,c,*v=map(int,u.split()[1:])
        assert c==2
        it=None
        for m in (0,10,15,18,20,25,50,75,90,100):
            t,H,Y=val(ctx,tag,c,j,F(v[0],10**15),[k]+v[:5],F(m,100),False)
            if it is not None:assert t<=it
            it=t
            if t>=0:assert max(Y)<F(1,25)
            print(tag,m,t,*(up(y) for y in Y))
if __name__=='__main__':run(sys.argv[1:])
