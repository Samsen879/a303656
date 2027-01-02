"""Here: python3 -I -B -S code/hybrid.py, after bash code/center_tables.sh and bash code/sift_mean.sh"""
from fractions import Fraction as F
from pathlib import Path
import sys,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sift_mean import cs,read,tables,cost,sqrt_hi
from center_tables import load,tail

def hprice(t,g,n,cmax,K):
    curve=[K//c-(K//c%2==0) if c<=cmax else 0 for c in cs]
    _,variance,_=cost(t,g,n,curve)
    mix=F(0);root=F(0)
    H=[]
    for i,c in enumerate(cs):
        if c>cmax:continue
        assert curve[i]>0
        h=n-(c-1).bit_length()
        e=curve[i]*sqrt_hi(F(2*c+1,2**h))
        assert F(1,2*c)+e<=1
        root+=sqrt_hi(g[h][i])
        H.append((h,e))
    for h,e in H:
        for r,y in H:mix+=t[(h+r)//2][4]*max(e,y)
    return root**2,variance,mix,root**2+variance+mix

def identical():
    h,rows=load("code/receipts/equal.csv")
    assert h[:9]==[2000000,8,60,148932,2**52,2500,50000,1300000,1550000]
    rest=[tail(F(x,h[4]),h[0],2,F(2),0) for x in h[9:]]
    print('equal tail',*[float(x) for x in rest])
    return [[F(x,3*h[4])+r for x,r in zip(row,rest)] for row in rows]

def eqprice(eq,j,cmax):
    ns=[(i,j-(c-1).bit_length()) for i,c in enumerate(cs) if c<=cmax]
    return sum(min(eq[n][i],eq[r][k]) for i,n in ns for k,r in ns)

if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        t=tables();g=read()
    eq=identical()
    caps=(1889,2399,3613,10427,25461,79312,431,2366,5360)
    for row,cap in zip(((37,1,32),(37,1,64),(37,1,128),(37,3,32),(37,5,32),(37,9,32),(48,1,128),(48,3,128),(60,9,1024)),caps):
        a=hprice(t,g,*row)
        d=eqprice(eq,row[0],row[1])
        assert a[-1]+d<F(cap,10**6)
        if row==(37,1,32):
            assert all(v<F(z,1000000000) for v,z in zip(a[:3]+(d,),(1084230,250209,136898,416944)))
        print(*row,*map(float,a),float(d),float(a[-1]+d))
    tot=F(0)
    for e,phi in ((3,2),(5,4),(7,6),(9,6)):
        b=(e-1).bit_length()
        v=phi*(F(4,3)/e)**2*g[37-b][cs.index(e)]
        tot+=v
        print('divisor',e,float(v))
    print("extra",float(tot))
    assert tot<F(2718,10**6)
