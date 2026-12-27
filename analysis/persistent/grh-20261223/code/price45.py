"""Here: python3 -I -B -S code/price45.py 10 16 combined_shift_45_3_38 combined_old_45_3_38"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roundmass import setup,scheme,root
from oldjoint import tables
def run(stop,split,tags):
    inputs=setup(stop,1000000)
    x,v,cases=tables(2)
    print('split',split,'cases',len(cases),'directional')
    for a in tags:
        tag,*seeds=a.split(',')
        meta=(root/f'{tag}.txt').read_text().splitlines()[0].split()
        J,u,B,t=map(int,meta[1:5])
        assert tag==f'{meta[0]}_{J}_{u}_{B}' and t==0 and J>=38
        assert not seeds or len(seeds)==2
        print('tag',tag,flush=True)
        scheme(inputs,2,J,tag,split,cases,dict(zip((0,6),map(int,seeds))) if seeds else None)
if __name__=='__main__':run(*map(int,sys.argv[1:3]),sys.argv[3:])
