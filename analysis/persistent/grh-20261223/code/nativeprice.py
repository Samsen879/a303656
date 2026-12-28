"""Here: python3 -I -B -S code/nativeprice.py 64 10 16 combined_shift_45_14_50"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nativecheck import norm
from price45 import setup,scheme,tables,root
def run(u,stop,split,tags):
    inputs=setup(stop,1000000)
    z=norm(15015,u)
    for a in tags:
        tag,*seeds=a.split(',')
        J,m,B=map(int,tag.split('_')[-3:])
        assert not seeds or len(seeds)==2
        c=1 if tag.startswith('manyline_') else 2
        _,_,cases=tables(c)
        print('tag',tag,'split',split,'directional',len(cases),flush=True)
        scheme(inputs,c,J,tag,split,cases,dict(zip((0,6),map(int,seeds))) if seeds else None,native_cap=z)
if __name__=='__main__':run(*map(int,sys.argv[1:4]),sys.argv[4:])
