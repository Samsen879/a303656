"""Here: python3 -I -B -S code/newdeep.py 16
Here: python3 -I -B -S code/newdeep.py 256
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from deepprice import prepare,charge,scheme,setup,tables,norm,root
from roundmass import a
bill=F(369633,10**9)
seeds={(44,9):(850,890),(44,14):(1570,1610),(45,14):(4330,4365)}
def run(split):
    assert a-bill==F(90641,10**8)
    I=setup(10,1000000)
    ctx=prepare()
    z=norm(15015,128)
    _,_,cases=tables(2)
    for kind,j,u in (('mid',44,9),('mid',44,14),('gate',45,14)):
        tag=f'combined_old_{j}_{u}_50'
        print('tag',tag,'split',split,'directional',len(cases),'outer x1e9',int(bill*10**9),flush=True)
        gate=charge(root/f'{kind}check_{j}_{u}_50.txt',ctx)
        seed=None
        if split==256:
            seed={lift:F(t,100) for lift,t in zip((0,6),seeds[j,u])}
            print('T x1e6',*seeds[j,u])
        else:assert split==16
        scheme(I,2,j,tag,split,cases,seed,native_cap=z,gate=gate,outer_bill=bill)
if __name__=='__main__':run(int(sys.argv[1]))
