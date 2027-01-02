"""Here: python3 -I -B -S code/widemoment.py | cmp - code/receipts/widemoment.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pastmoment import least,divide,power,spline
from complement import loglo,loghi
from closeswap import main as close
from moments import fk

def constants():
    assert loglo(2)>F('.69') and loghi(2)<F('.7')
    assert F('.69')*(F(4,64)-F(88,8192))-F(1,1024)>F(1,32)
    assert F('1.38')/128-F(1,2048)-F(9,65536)>F(1,128)
    assert F(1,32)-F('1.4')/128>F(1,128)
    assert F(2,512)+F(1,512)<F(1,128)
    W=4096
    for d in (1,2,100,10100,10**6):
        L=8192*d
        assert loghi(32*W**2*d)<F(L*W,1024)
        assert loghi(48*d*W)<F(L*W,2048)
        assert loghi(32*L)<L
        assert (1+W+loghi(8*L)+F(3*L,2))<F(L*W,512)
        assert F(8*(L*W//64),W)>=F(L,9)
    for r in (101,1009,10007,10**10):
        assert loghi(8192*r*r*(12+loghi(15*r*r)+loghi(3+8*W)))<32+4*loglo(r)
    print('band, shift, truncation, comparison PASS')

def gram():
    # Symmetric atomic measures on the unit circle, plus uniform mass.
    # Each atom angle has rational cosine, so all moments are rational.
    pts=[F(1),F(-1),F(3,5),F(-12,13),F(7,25),F(0)]
    tot=full=sing=err=0
    for n in (1,2,3,4,6,8,10):
        d=8*n
        for k in (1,2,4,6):
            for noise in (0,F(1,32),F(1,2**20)):
                m=[F(0)]*(d+1);m[0]=noise
                for i,x in enumerate(pts[:k]):
                    a,b=F(1),x
                    for j in range(d+1):
                        m[j]+=a*(i+1)
                        a,b=b,2*x*b-a
                q,r,E=least(m[:n+1],n)
                sing+=r<n;full+=r==n
                g=[F(0)]*(2*n+1)
                for i,a in enumerate(q):
                    for j,b in enumerate(q):g[i+j]+=a*b
                h,u=divide([F(0)]*(9*n)+[F(1)],g)
                assert u==power(g,9*n) and sum(map(abs,h))<=comb(9*n,2*n)
                val=sum(a*m[abs(j-n)] for j,a in enumerate(u))
                assert abs(val-m[d])<=sum(map(abs,h))*E
                tot+=1;err+=int(val!=m[d])
    print('squared division',tot,'full rank',full,'singular',sing,'nonzero errors',err)

def kernels():
    rows=0
    for k in (4,7,16,21):
        for w in (8,4096,65536):
            a=F(4,w);s=2*k*a;f=spline(a,k,F())
            assert f>=1/(2*s)
            for j in range(1,25):
                x=s*F(j,24)
                assert (1-x/s)**(2*k-1)*f<=spline(a,k,x)<=f
                rows+=1
    print('spline lower bounds',rows)

def signs():
    Y=10001
    a=[];b=[];both=0
    for p in fk.primes_upto(4*Y):
        if p<Y or p%4!=3 or (p-1)%5:continue
        h,g=fk.periods(p)
        assert ((p-1)//2//h%5==0)==(pow(9,(p-1)//5,p)==1)
        assert ((p-1)//2//g%5==0)==(pow(25,(p-1)//5,p)==1)
        if (p-1)//2//h%5==0:b.append(p)
        else:a.append(p)
        both+=((p-1)//2//h%5==0 and (p-1)//2//g%5==0)
    m=len(a)+len(b)
    delta={p:1 for p in a}
    for p in b:delta[p]=-1
    seq=sorted(delta)
    trials=tests=0
    # At the start of each block, choose a fixed set of actual split
    # indicators to toggle. Test the roots at the changes of running sign.
    for gap in range(1,23):
        for j in range(gap):
            st=seq[j::gap][:20];count=0;prev=0;R=[];P=[]
            for p in st:
                count+=delta[p]
                s=(count>0)-(count<0)
                if s and prev and s!=prev:R.append(p)
                if s:prev=s
                P.append(count)
            for p,c in zip(st,P):
                # x_p+1/(16Y)..x_p+1/(8Y) lies inside this grid cell.
                z=delta[st[0]]*(-1)**sum(q<=p for q in R)
                assert z*c>=0
                tests+=1
            trials+=1
    print('projection R=5',m,'split',len(b),'both',both,'walks',trials,'sign intervals',tests)

if __name__=='__main__':
    constants();gram();kernels();signs();close()
