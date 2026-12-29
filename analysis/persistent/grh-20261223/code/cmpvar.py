"""Here: python3 -I -B -S code/cmpvar.py coarse | cmp - code/receipts/cmpvarcoarse.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cmptail import up,mul,rt,S,st,f12,logbounds,expbounds,root_up,fk,data
root=Path(__file__).resolve().parent/'receipts'
def sq(a):return root_up(a*S,2) if a else 0
def upper(x):return F(ceil(x*S),S)
def sqhi(x):return F(sq(ceil(x*S)),S)
def st2(p,r):
    z=rt(p**r.numerator,1,r.denominator)
    s,t=st(p)
    x=up(z*z,p*p*S);y=up(z,p*p)
    a,b=f12(y)
    c,d=f12(x)
    e=up(x*(S+x)*S**2,(S-x)**3)
    H=mul(s,a+mul(t,b))
    L,M=f12(up(y,p*p))
    T=mul(s,L+mul(t,M))
    U=c+mul(t,d)
    V=U+mul(t,d+mul(t,e))
    X=mul(mul(s,s),mul(V,S+2*a)+2*mul(mul(t,U),b))
    def I2(i):return up(16*i,9) if p<=31 else 4*i
    B=S+I2(2*H+X)
    D=sq(I2(X))
    P=up(S+D+sq(mul(abs(S-D),abs(S-D))+4*I2(H)),2)
    E=S+I2(H)
    return H,T,B,P,E
def coef(l):
    v=40*l
    return F(442*rt(1,1<<v.numerator,v.denominator),1000*S)
def one(i,mode,l):
    lo,hi=data[i][:2];r=F(1,6)+l
    assert 0<l<1 and r<1
    C=coef(l);Z=0;A=S
    for p in fk.primes_upto(hi)[1:]:
        H,T,B,P,E=st2(p,r)
        if p>lo:
            if mode==0:
                x=mul(A,mul(H,H))
                Z+=up(16*x,9) if p<=31 else x
            if mode==1:
                x=mul(A,H)
                Z=max(Z,up(4*x,3) if p<=31 else x)
            if mode==2:
                x=mul(A,T)
                Z+=up(16*x,9) if p<=31 else x
        A=mul(A,[B,P,E][mode])
    return C**(1+(mode==0))*F(Z,S)
def far():
    A=E=S
    for p in fk.primes_upto(65521)[1:]:
        H,T,B,P,D=st2(p,F(1,3))
        A=mul(A,B);E=mul(E,D)
    assert 65536>40**3 and 65536**4>1000000**3
    h=F('1.001');v=F(1,1000000)
    assert h*(1+1/(1-v))/(1-v)<F('2.01')
    # Bound X/x by expansion, x=p^(-4/3) < v, y<=v.
    f0=1/(1-v);f1=f0*f0;f2=(1+v)*f1*f0
    assert h*h*((f0+2*f1+f2)*(1+2*v*f0)+2*(f0+f1)*v*f1)<5
    assert 4*(F('4.02')/40+5)<22
    def dy(d):
        # D_(2^16)(1+d/3)
        return F(rt(1,1<<(16*d),3),8*(S-rt(1,1<<d,3)))
    C=coef(F(1,6))
    a=C*C*F(A,S)*expbounds(22*dy(1),32)[1]*F('2.01')**2*dy(7)
    b=C*F(E,S)*expbounds(F('8.04')*dy(2),32)[1]*F('2.01')*dy(8)
    # For the operator bound use the largest single-q HS, not the sum.
    p=C*sqhi(F(A,S)*expbounds(22*dy(1),32)[1])*F('2.01')*F(rt(1,1<<80,3),S)
    return a,p,b
def constants():
    K=F(41,16)
    assert 8**6<300001 and K*K+2*K/64+F(1,8)<F('6.8')
    assert F('6.8')*F('1.846')/(41*logbounds(2)[0])<F('.442')
    assert fk.primes_upto(65536)[-1]==65521
    # Compare the four scalar quantities used for an operator bound to direct sums.
    n=0
    for p in (3,7,31,37,251,65521):
        for r in [F(1,3),F(2,3),F(29,30)]:
            H,T,B,P,E=st2(p,r)
            d=F(rt(p**r.numerator,1,r.denominator),S)
            I=F(4,3) if p<=31 else 2
            s=1+F(p,p*p-p-1);t=F(p-1,p+1)
            h=b=v=q=F(0)
            for j in range(1,49):
                a=s*d**j*(1+t*j);u=a/p**(2*j)
                h+=u;v+=u*(2*q+a)
                q+=a;b+=u/p**(2*j)
            assert S*h<=H and S*b<=T and S*(1+I**2*(2*h+v))<=B
            y=F(P,S)
            assert y>1 and y-I**2*h/(y-1)>0 and (y-I**2*h/(y-1))**2>=I**2*v
            assert S*(1+I**2*h)<=E
            n+=1
    print('constants',n)
def base():
    lines=(root/'bridgebound.txt').read_text().splitlines()
    n=lines.index('small bands mean norm ceil x1e12')
    a=[tuple(map(int,t.split())) for t in lines[n+1:n+14]]
    assert [v for v,_ in a]==[5,37,101,251,401,601,1001,2001,5001,9974,30001,100001,262144]
    v=[F(t,10**12)**2 for _,t in a]+[F('.012953644')**2]
    return [sum(v[:2]),v[2],sum(v[3:7]),sum(v[7:10]),sum(v[10:])]
def combined(v,coarse=False):
    m,p,d=map(list,zip(*v))
    hs=sum(m);D=sum(d)
    lines=(root/('cmpboundcoarse.txt' if coarse else 'cmpbound.txt')).read_text().splitlines()
    extra=[F(int(t.split()[2]),10**15) for t in lines if t.startswith('terms ')]
    assert len(extra)==7
    diag=F(int(lines[-3].split()[-2]),10**15)
    ex=[extra[0],extra[1],extra[2]+extra[3],extra[4],extra[5]+extra[6]]
    op=[p[0],p[1],max(p[2:4]),p[4],max(p[5:])]
    mu=R=0
    for a,b,t in zip(base(),ex,op):
        g=(sqhi(a)+sqhi(b))**2
        mu+=g;R+=g*t
        print('use',ceil(a*10**15),ceil(b*10**15),ceil(g*10**15),ceil(t*10**18),ceil(g*t*10**18))
    V=2*hs+(sqhi(D)+2*sqhi(R))**2
    U=mu+diag
    target=F('.026233379')
    assert target>U
    print('bound',*[ceil(x*10**18) for x in (D,hs,R,V,U)])
    print('Cantelli',ceil(10**12*V/(V+(target-U)**2)))
def groups():
    for i,t in enumerate([(52,50,80),(34,42,80),(28,40,80),(23,38,80),(18,38,70),(16,34,65)]):
        v=[one(i,m,F(l,100)) for m,l in enumerate(t)]
        print('parameters',i,*t)
        yield v
    yield far()
if __name__=='__main__':
    constants()
    if sys.argv[1:]!=['check']:
        v=[]
        for i,g in enumerate(groups()):
            row=[ceil(t*10**20) for t in g]
            print('group',i,*row)
            v.append([F(x,10**20) for x in row])
        combined(v,sys.argv[1:]==['coarse'])
    print('PASS')
