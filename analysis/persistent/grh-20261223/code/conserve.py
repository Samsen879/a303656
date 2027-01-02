"""Here: python3 -I -B -S code/conserve.py 15015 251 2 46 combined_46_12_50
Complete the harmonic calculation beyond 2^24 and reprice at fixed low tables.
"""
from math import gcd,ceil,factorial
from pathlib import Path
from fractions import Fraction as F
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from siftranges import S
from rotprice import val,make,norms,root
from closecheck import sq,exact
from three import up
from intersections import price,a,common
D=1<<44

def finish(H,P):
    assert F(3**26,factorial(26))/(1-F(3,27))<F(1,D)
    extra=F(P*P,P*P-1)**3
    L,U=F(69314718,10**8),F(69314719,10**8)
    t=sum(F(2,(2*k+1)*3**(2*k+1)) for k in range(12))
    assert L<t<t+F(9,4*25*3**25)<U
    Q=1<<24
    err=F(27,2*64*24)/L+F(3,Q*(Q+1))
    assert 0<err<1 and 1/(1-err)<F(1013,1000)
    factor=H*extra/(1-err)/(24*L)**6
    def integ(d,a,B):
        if not d:return 0
        b=d*a
        assert b.denominator==1
        return sum(F(120,factorial(5-k))*(d*B)**(5-k)/a**(k+1) for k in range(6))/(1<<int(b))
    cost=[F(0)]*6
    y=F(5,4)
    for i,j in zip([24,28,32,40,48,64],[28,32,40,48,64,0]):
        main=integ(i,F(1),U)-integ(j,F(1),L)
        loss=F(9,20)*(2*(i*U)**5/(1<<(5*i//4))+F(3,4)*(integ(i,y,U)-integ(j,y,L)))
        assert 0<loss<main
        cost.append(F(ceil(S*factor*(main+loss)),S))
    return cost

def load(R,P,c=4):
    r=list(csv.reader((root/f'conserve_{R}_{P}_24_{c}.csv').read_text().splitlines()))
    a=list(map(int,r[0][1:]));tau=a[5]
    assert 255255%R==0 and R%15==0 and P>=37
    assert a[:5]==[R,P,24,c,D] and tau==sum(gcd(i,R)==1 for i in range(R))
    assert a[6]==1077870 and 0<a[7]<3*D
    assert len(r)==27 and r[0][0]=='setup'
    m=D;total=D+tau
    for i,row in enumerate(r[1:-1],1):
        j,x,y=map(int,row[1:])
        assert row[0]=='power' and j==i and 0<y<=x<64*D
        f=F(a[7]*m,i*D)
        assert f<=x<f+tau and y<=ceil(f)
        total+=x;m=x
    t,v,tt,h,H=map(int,r[-1][1:])
    assert r[-1][0]=='paid' and t==total<32*D and gcd(h,R)==1
    assert F(a[8]*t,D)<=v<F(a[8]*t,D)+R and 0<tt<4096*D
    H=F(H,D*D)
    row=finish(H,P)
    print('R P c, H up x1e9, cost x1e15, norm x1e15',R,P,c,ceil(H*10**9),*(up(x) for x in row[6:]),up(sq(sum(row[6:]))))
    return row
def testprice(R,P,c,J,tags):
    row=load(R,P)
    before=exact(4)[38]
    row=[min(x,y) for x,y in zip(row,before)]
    print('used high (x1e15)',*(up(x) for x in row[6:]),up(sq(sum(row[6:]))))
    if c==0:
        U,sm,span,x=common()
        U[30]=F(0)
        x[0][38]=row
        tot,_=price((U,sm,span,x),38,0,F(0),lambda _:F(1),lambda _:F(0))
        used=a+sq(tot-F(2,5)*a)
        print('a+norm x1e15, room x1e4',up(used),int(10000*(F(1,5)-used)))
        return
    ctx=make()
    W=norms(ctx,c,J,False)
    for tag in tags:
        r=(root/('price'+tag+'.txt')).read_text().splitlines()
        rec,=[y for y in r if y.startswith('pay ') and int(y.split()[3])==c]
        j,k,cc,*v=map(int,rec.split()[1:])
        assert cc==c and k<=j<=J and j>=38
        assert (c==2)==tag.startswith(('combined','clone','rect'))
        z,h,y=val(ctx,tag,c,j,F(v[0],10**15),[k]+v[:5],override=W,lift=6,highrow=row)
        assert min(h)>=F(3,4)
        print('slack x1e15 floor',(F(1,25)-max(y))*10**15//1)
if __name__=='__main__':testprice(*map(int,sys.argv[1:5]),sys.argv[5:])
