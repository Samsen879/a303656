"""Here: python3 -I -B -S code/roughorder.py"""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,ehi,fk
from bisect import bisect_right

B=1<<64
A=int(loglo(2)*B);C=int(loghi(2)*B)+1
def ln(x):
    assert type(x)==int and x>0
    k=x.bit_length()-1;t=1<<k
    z=(x-t)*B//(x+t);w=z
    s=0
    for i in range(14):
        s+=w//(2*i+1)
        w=w*z//B*z//B
    return k*A+2*s,k*C+2*s+100000
def lh(x):
    return ln(x)[1]
def lnscaledhi(x):
    return lh(x)-64*A
def up(a,b):
    return -(-a//b)
def cbrt(p):
    n=p<<48
    a=1<<(n.bit_length()//3+1)
    b=1
    while a-b>1:
        m=(a+b)//2
        if m*m*m>n:a=m
        else:b=m
    assert b**3<=n<(b+1)**3
    return b

def analytic():
    assert F(2*B,29*3**29)*F(9,8)+256<100000
    assert F('1.47')**3>(F(4,3)**4) and F('2.52')**3>16
    assert 3*2**55< F('2.7')**40
    assert F(4,2**44)+F(1,2**55)<F('.000000000000650')
    x=F('13.8')
    assert loglo(2)*20>x
    assert F('1.26')*(1-2/(16*loglo(2)))>1+F('.45')/16
    assert F('.45')*x*ehi(-x/4)<F('.2')
    assert ehi(-x/2)*x*x*loghi(x)+2/(1-4/x)<4
    assert F('1.47')**3>3 and 3*F('0.7')**3>1
    assert 1+F('1.5')/x<F('1.109')
    assert 1+F('1.5')/48<F('1.032')
    assert loghi(F('2.52'))<F('.925')
    for u,k,T,eta in [(x,F('1.16'),F('1.24'),F('.02')),
                       (F(48),F('1.36'),F('1.16'),F(1,3))]:
        # T: kappa>=1, N/s <= kappa/U(1+1.5/U).
        d=ehi(-u)
        assert (1+F('1.5')/u)*(1+2*d)+F(1,8)+10*u*u*d*d<T
        # Contribution of log factors and theta to J.
        assert (1+F('1.5')/u)*k*(1+1/u)/F('2.52')<1
        E=F('.925')+F('1.5')+T+4/u
        if u==x:
            assert eta+k*(1+(E-loglo(u))/u)+4*u*d<F('1.30')
            assert 10*u*d<F('.025')
            assert 21**3*k**2*d<F('.26')**3
        else:
            assert E+4*u*u*d<F('3.70')
            assert 10*u*u*d<F('.075')
            assert loglo(48)>F('3.8')
            assert F(4,3)*(1+ehi(F('-4.8')))<k
    # log Z2 at H >=72, error in units z^(2/3)/H^2.
    H=72
    assert (1+F('.45')*ehi(-F(H,8)))*(6*(F('1.5')+F(36,H))+8*H*ehi(-F(H,3)))+6*H*F('.45')*ehi(-F(H,8))+48*H*H*ehi(-F(H,3))<15
    assert loglo(48)-loghi(8)-F(5,3)>F('.12')
    assert 12*48**2*ehi(-48)<F('.03')
    print("integer log grid 2^-64, prime estimates and analytic constants PASS")

def finite():
    tab=[(96,16),(128,32),(256,65),(512,84),(1024,98),
         (2048,106),(4096,111),(8192,116),(2**20,0)]
    q=[0];t=[0];z=[0];ps=[]
    theta=0;count=0
    for p in fk.primes_upto((2**20*116)//100):
        f,g=ln(p)
        if p<=2**16:
            count+=1;theta+=f
            assert g*count<2*p*B
        if p==2:continue
        ps.append(p)
        c=147 if p<=31 else 252
        q.append(q[-1]+lh(c)-ln(100)[0]-(ln(f)[0]-64*C))
        t.append(t[-1]+up(100*g,c))
        j=16 if p<=31 else 36
        z.append(z[-1]+up(B*(1<<16)*j,9*(cbrt(p)-(1<<16))))
    assert count==6542
    assert (count-F(theta,lh(2**16)))*F(lh(2**16),B)**2<F('1.26')*2**16
    print("pi(65536)",count,"odd primes in tables",len(ps))
    print("s endpoints, kappa *100, groups, minimum log slack *1000 (floors)")
    for (a,k),(b,_) in zip(tab,tab[1:]):
        m=a;groups=0;s0=s1=2**21*B
        while m<b:
            n=min(b-1,m+m//200)
            L=lh(n);j=bisect_right(ps,k*n//100)
            R=up(n*n*B**2,8*ln(m)[0]);r=up(n*B,50)
            T=(n+2)*j*B+R+lnscaledhi(B+R)+42*B+4*L
            J=r+2*lnscaledhi(B+r)+up(T,m)+j*L+q[j]+up(t[j],m)
            v0=lh(220)+up(lnscaledhi(2*T+2*B),2)+up(3*J,4)
            v1=lh(32)+4*lh(1+n)+z[j]+up((2*m+3)*r,3*m)
            goal=(m-40)*B-4*L
            assert max(v0,v1)<goal,(a,m,n,goal-v0,goal-v1)
            s0=min(s0,goal-v0);s1=min(s1,goal-v1)
            m=n+1;groups+=1
        print(a,b-1,k,groups,s0*1000//B,s1*1000//B)

def rough_panel():
    from math import lcm,prod
    def rough(n,y):
        return prod(q**a for q,a in fk.factorize(n).items() if q>y)
    def w(n):
        return prod(F(4,3) if q<=31 else F(2) for q in fk.factorize(n))
    test=label=0
    L=fk.inert_primes(5,2**16)
    axis={}
    for p in L:
        h,g=fk.periods(p);D=lcm(h,g);M=(p-1)//2
        assert M%D==0 and w(D)<=w(M) and w(D)<=w(h)*w(g)
        axis[p]=h,g,D,M
    for y in (1,5,13,37,101):
        for V in (1,17,1024):
            T=2**10
            n1=n2=n3=0
            for p,(h,g,D,M) in axis.items():
                d=rough(D,y)
                assert rough(h,y)*rough(g,y)==rough(h*g,y)<=d*d
                if d>V:continue
                assert rough(h,y)*rough(g,y)<=V*V
                if rough(M,y)<=V**2:
                    if D>=T:
                        n1+=1
                        assert w(D)/D<=w(M)/T
                    else:n2+=1
                else:n3+=1
            label+=n1+n2+n3
            test+=1
    print("inert primes",len(L),"rough-part decompositions",test,"D passes counted with multiplicity",label)
if __name__=='__main__':analytic();finite();rough_panel()
