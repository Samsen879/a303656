"""Here: python3 -I -B -S code/rankverify.py | cmp - code/receipts/rankverify.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cofrank import ranks,upper,D,T,R
from rankjoint import height
from rankmix import plans,norm
from cellbudget import fk
def check():
    # First sort *all* finite odd entries independently of the rolling heap.
    N=[1,2,3,5,8,16,32,64,97,128,512]
    A=[(f,ceil(prod(F(4,3) if p<=31 else F(2) for p in fk.factorize(f))*F(D,f))) for f in range(1,1<<12,2)]
    tests=0
    for t,v in ranks(4,12,N):
        r=max(12,t//4)
        pad=upper(r)
        assert ((pad-1)*40)**5<<(4*r)<=(D*43)**5<= (pad*40)**5<<(4*r)
        w=sorted([a for f,a in A if f**4>=1<<t]+[pad]*max(N),reverse=True)
        for k,y in zip(N,v):
            assert y==sum(w[:k]);tests+=1
    print('odd list',len(A),tests,'PASS')
    for j in range(1,49):
        for i in range(97):
            b=height(j,i)
            assert (6*b)**8<<max(0,64-3*j-i)>=((j+1)*D)**8
            assert b>=D or (72*b)**4<<(3*max(0,38-j-i))>=(73*D)**4
    print('tau',48*97,'PASS')
def direct():
    # Independent replay of the weighted allocations on the stored interval columns.
    a=(R/'bandpivot_base.txt').read_text().splitlines()
    g=list(map(int,a[1].split()[1:]))
    cuts=(1,5,7,10,12,14,16,18,21,24,28,32,40,50)
    y=[]
    for s in a[2:]:
        i,l,h,*z=map(int,s.split())
        if h==37:h=32
        v=[j for j in range(13) if (1<<cuts[j+1])>l and (1<<cuts[j])<h]
        assert v
        y.append((v,z))
    rows=(R/'rankjoint_128.txt').read_text().splitlines()[1:]
    caps=(R/'rankplan_verify.txt').read_text().splitlines()
    sol=(R/'rankplan_plans.txt').read_text().splitlines()
    assert len(sol)==32 and len(caps)==8
    price=(200000000-369633)**2
    minimum=10**18
    ns=0
    for b,name in enumerate(plans):
        assert rows[2*b].split()[1]==caps[b].split()[0]==name
        floor=list(map(int,rows[2*b+1].split()[1:]))
        assert len(floor)==13
        for c in range(4):
            sa,sc,*k=sol[4*b+c].split()
            assert sa==name and int(sc)==c
            k=list(map(int,k))
            cap=int(caps[b].split()[c+1])
            assert len(k)==52 and cap>0 and min(k)>=0
            assert all(sum(k[j:j+4])==10**11 for j in range(0,52,4))
            def bill(x,idx,s):return max(F(x*10**11,k[4*j+s]) for j in idx)
            r=price-sum(bill(z[c],v,0) for v,z in y)
            for i,m in enumerate((38860,1585083,1019090,722950,439286,5290136)):
                r-=bill(m*m,[j for j in range(13) if g[j]==i],1)
            r-=bill(293100**2,range(8,13),2)
            r-=sum(bill(x,[j],3) for j,x in enumerate(floor))
            for j in range(13):
                w=r-bill(cap*10**9+3376**2*10**6,[j],3)
                assert w>0
                ns+=1;minimum=min(minimum,int(w))
    print('plan vertices',ns,'margin',minimum,'x1e-18 PASS')
if __name__=='__main__':check();direct()
