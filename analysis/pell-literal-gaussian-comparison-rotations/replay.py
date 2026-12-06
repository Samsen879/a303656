from itertools import combinations_with_replacement
from math import gcd,prod
from sympy import Poly, symbols, resultant

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K=113851744398377576010476825857319432944468631939054
m=R+M*K
D=2*(73*1319)**2*5046634250198207101

def pell(n,q):
    def mul(a,b):
        x,y=a; u,v=b
        return (x*u+250*y*v)%q,(x*v+y*u)%q
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def N(q):
    z=pell(2*m,q)[1]
    return (500*z**4+180*z*z+2)%q

w,y=symbols('w y')
P=Poly(y*y-1-250*w*w,y)
def red(a):return Poly(a,y).rem(P).as_expr().expand()
def sq(g):
    a,b=g
    return red(a*a-b*b),red(2*a*b)
def nr(g):
    a,b=g
    return red(a*a+b*b)

z=2*y*w
U,V=-1500*w*w+9+16*y,2000*w*w-12+12*y
C,J=200*w*w+2,-100*w*w+3
G={
 0:(25*(20*z*z-6*z),25*(10*z*z+12*z)),
 5:(25*(20*z*z-4*z+2),25*(10*z*z+8*z+1)),
 17:(25*(20*z*z+4),25*(10*z*z+1)),
 18:(25*(20*z*z+3),25*(10*z*z+3)),
 26:(25*(20*z*z+5),25*(10*z*z-1)),
 29:(25*(20*z*z+2),25*(10*z*z+5)),
 1:(25*(20000*w**4+280*w*w),25*(10000*w**4-360*w*w-1)),
 16:(25*(1400*w**3*y-40*w*w-4),25*(200*w**3*y+20*w*y+280*w*w)),
 13:(U*C-V*J,U*J+V*C)
}
T=500*z**4+180*z*z
F=red(T/2+1)
fourth={}
for j,g in G.items():
    assert red(nr(g)-625*(T+j))==0
    fourth[j]=sq(sq(tuple(map(red,g))))
count=0
for i,j in combinations_with_replacement(sorted(G),2):
    a,b=fourth[i]
    c,d=fourth[j]
    for sign in (1,-1) if i!=j else (-1,):
        H=nr((a-c,b-sign*d))
        A,B=H.coeff(y,0),H.coeff(y,1)
        r=abs(int(resultant(F,(A*A-(1+250*w*w)*B*B).expand(),w)))
        assert r>0 and N(D*r)%D==0
        assert gcd(N(D*r)//D,r)==1,(i,j,sign)
        count+=1
assert count==81
q=prod(abs(j-2) for j in G)
assert gcd(N(D*q)//D,q)==1 # same-row nontrivial rotations
assert N(8)==2
assert pell(2*m,8)[1]==0
assert nr(tuple(a-b for a,b in zip(G[17],G[29]))).subs({w:0,y:1})==625*20
q=4259**2
assert pell(M,q)==(1,0) and (2*N(q)+69)%q==4017*4259
print('81 orbit products coprime to W0. Raw 17/29 control captures exactly 2 at the 2-primary place.')
print('e=73 verified')

from itertools import combinations

def gm(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def bar(a):return a[0],-a[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def norm(a):return sum(x*x for x in a)

C0={0:(1,1),1:(1,0),5:(1,0),17:(2,1),26:(2,2),29:(3,0)}
count=0
for i,j in [(0,1),*combinations((5,17,26,29),2)]:
    H,J=gm(C0[j],G[i]),gm(C0[i],G[j])
    assert norm(C0[j])*(i-2)==norm(C0[i])*(j-2)
    H4,J4=sq(sq(H)),sq(sq(J))
    for Q in (J4,bar(J4)):
        h=nr(sub(H4,Q))
        A,B=h.coeff(y,0),h.coeff(y,1)
        r=abs(int(resultant(F,(A*A-(1+250*w*w)*B*B).expand(),w)))
        n=N(D*r)
        assert r and n%D==0 and gcd(n//D,r)==1,(i,j)
        count+=1
assert count==14
print('14 equal-normalized orbit products coprime to W0')

# Literal control on removed full powers, not on W0.
p,q=73**2,1319**2
A=p*q
assert N(73**3)==31*p and N(1319**3)==761*q
Yh,Wh=pell(m,A)
def val(g):
    return tuple(int(t.subs({y:Yh,w:Wh}))%A for t in g)

H=val(gm(C0[1],G[0]))
J=val(gm(C0[0],G[1]))
assert norm(H)%A==norm(J)%A and gcd(norm(J),A)==1
x,j=(t*pow(norm(J),-1,A)%A for t in gm(H,bar(J)))
assert gcd(x+1,A)==1
lam=j*pow(x+1,-1,A)%A

b=1551295
assert b%q==lam%q and b%73!=lam%73
assert gcd(1+b*b,A)==1
delta=sub(gm((1,-b),H),gm((1,b),J))
assert gcd(A,*delta)==gcd(A,norm(delta))==q
assert gcd(q,*sub(H,J))==1
assert q%4==1
print('raw inert collision:',b,'full block',q,'no odd inert valuation')
