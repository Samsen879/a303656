from math import prod
from fractions import Fraction as Q

ps=(103,127,131,151)
P=prod(ps)
G,R=72*P*P,(P+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
K,nu=C-U*R,C//2-16

def d(i,m):
    j,l=((R-1,R),(R,R-1))[i]
    w=G*m
    a,b=divmod((pow(3,C,w)+pow(5,C,w)
                -pow(3,C-U*j,w)-pow(5,C-V*l,w))%w,G)
    assert b==0
    return a

def T(m): return (d(1,m)-d(0,m))%m
def D(k,s,m): return (d(0,m)+k*T(m)+k*(k-1)*(1+s*s))%m
def pmod(m): return 46*pow(5,nu,m)%m

rows=((64,0,2,128),(27,0,3,198),(103,64,76,0),
      (127,3,119,127**2),(131,126,95,0),(151,11,135,0))
early=dict(zip(ps,((85,40),(1,122),(15,70),(30,36))))
for m,k,s,off in rows:
    if m==64:
        p=pmod(256); f=D(k,s,256)
        assert p%4==2 and f%4==0
        q=(f//2)*pow(p//2,-1,128)%128
        Y=(p+q)//2-k*s
        V0=(q-p)//2
        X=(T(128)-1-s*s)//2-s*Y
        mod=512
    else:
        p=pmod(m)
        q=D(k,s,m)*pow(p,-1,m)%m
        inv=pow(2,-1,m)
        Y=((p+q)*inv-k*s)%m
        V0=((q-p)*inv)%m
        X=((T(m)-1-s*s)*inv-s*Y)%m
        mod=243 if m==27 else m**3
    assert G*((X+k)**2+V0**2)%mod==off
    if m in ps:
        assert (G*(X*X+Y*Y)%mod,G*((X+1)**2+(Y+s)**2)%mod)== \
               tuple(v*m*m for v in early[m])

assert D(3,15,23)==0 and (d(0,5),T(5))==(0,4)
assert D(4,1,5)==0
assert 300*K>=299*C and 3**299>2**8*25**100
assert 81<125
assert 5*256*27*23*P==205679381863680

H,h1,h2=3**8+5**6,3**6+5**3,3**3+5**2
b2,t=(H-h1)//2,(h1-h2)//2
for s,k,p,q,n,hit in ((2,15,119,149,22686,True),
                      (2,-53,51,73,95390,False)):
    assert p*q==b2+k*t+k*(k-1)*(1+s*s)
    Y=(p+q)//2-k*s
    V0=(q-p)//2
    X=(t-1-s*s)//2-s*Y
    Z=p-k*s
    B=1+Q(1,s*s)
    eta=(Q(t-1-s*s,2*s)+Q(p,s*s))/B
    Delta=eta**2-(b2+Q(p*p,s*s))/B
    assert 2*p*X==(t-1-s*s)*Z-s*(b2+Z*Z+k*k)
    assert 2*p*X==s*B*(Delta-(Z-eta)**2)
    assert (n-H,n-h1,n-h2)==(2*((X+k)**2+V0**2),
             2*(X*X+Y*Y),2*((X+1)**2+(Y+s)**2))
    assert 2*X*X<=2*H-h1
    assert (H<n<=2*H)==hit

print("PASS: six native reads, corrected window, and full-height true/false controls")
