"""Here: python3 -I -B -S code/rankplan.py verify | cmp - code/receipts/rankplan_verify.txt"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bandpivot import R,U,get,solve,verify
from rankmix import plans
def main(mode):
    _,B=get()
    t=(R/'rankjoint_128.txt').read_text().splitlines()[1:]
    assert len(t)==len(plans)*2
    if mode=='verify':
        data=iter((R/'rankplan_plans.txt').read_text().splitlines())
    k=F(3376,10**6)**2
    for key,a,row in zip(plans,t[::2],t[1::2],strict=True):
        assert key==a.split()[1]
        A=[F(int(x),U) for x in row.split()[1:]]
        assert len(A)==13 and min(A)>0 and 0<=int((sum(A)+k)*U)-int(a.split()[2])<13
        values=[]
        for c in range(4):
            if mode=='plans':
                r=solve(A,B,c,[1]*13)
                print(key,c,*r,flush=True)
                continue
            h,q,*v=next(data).split()
            assert h==key and c==int(q)
            r=list(map(int,v))
            rem,y,terms=verify(A,B,c,[1]*13,r)
            z=rem/max(y)-k
            s=int(z*10**9)
            assert 0<s and all((F(s,10**9)+k)*w<rem for w in y)
            values.append(s)
        if values:print(key,*values)
    if mode=='verify':assert next(data,None)==None
if __name__=='__main__':main(sys.argv[1])
