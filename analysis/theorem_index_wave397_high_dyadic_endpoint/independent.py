from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt, prod

D=85
X,H,B=2**768,2**512,2**480
N_T,N_B=2**144,2**272

@dataclass(frozen=True)
class Row:
    g:int
    s:int
    t:int
    c:int
    b:int

    @property
    def A(self):
        return self.s*self.s+self.t*self.t

    @property
    def x(self):
        return F(self.s*self.c+self.t*self.b,self.A)

    @property
    def a0(self):
        return self.g*self.g*self.A+F((6//self.g)**2,self.A)-12

    def coords(self,j):
        c,b=self.c+j*self.s,self.b+j*self.t
        return self.g*self.s-b,self.g*self.t+c,self.g*self.s+b,self.g*self.t-c

    def norms(self,j):
        a,b,c,d=self.coords(j)
        m,mp=a*a+b*b,c*c+d*d
        assert mp-m==24
        return m,mp

def native(s,ceiling):
    s=ceiling-(ceiling-s)%(216*D)
    ans=Row(1,s,s-3,2,2)
    assert gcd(ans.s,ans.t)==1 and ans.s*ans.b-ans.t*ans.c==6
    assert ans.s%2==1 and (ans.t|ans.c|ans.b)%2==0
    return ans

turn=native(505,isqrt(X)//2)
bulk=native(85,isqrt(X)//12)
assert gcd(turn.s,D)==5
assert H**3==X**2 and B**8==X**5
assert N_T**16==X**3 and N_B**48==X**17 and D**96<=X and 17**100<=X

def gates(row,phase,d):
    return Counter(j%(108*D) for j in range(108*d)
      if (m:=row.norms(j)[0])%216==phase and m*(m+24)%d==0)

for row in (Row(1,505,502,2,2),Row(1,85,82,2,2)):
    for phase in (73,181):
        marks=gates(row,phase,D)
        assert marks
        more=gates(row,phase,D*13)
        q13=sum(prod(row.norms(j))%13==0 for j in range(13))
        assert more==Counter({r:w*q13 for r,w in marks.items()})
        for j,count in marks.items():
            original=F(count,108*D)
            other=F(more[j],108*D*13)
            assert original-F(14,25)*other==original*(1-F(14*q13,25*13))
        for ell in (1,5,17,D):
            P=108*D//ell
            expanded=Counter(r%P for r in marks)
            assert P%108==0 and max(expanded.values())<=ell
            for base in expanded:
                for j in (base-P,base,base+P):
                    assert row.norms(j)[0]%216==phase
                assert sum(prod(row.norms(base+h*P))%D==0 for h in range(ell))==expanded[base]
            if ell>1:
                assert max(expanded.values())>1
                assert any(prod(row.norms(base+h*P))%D for base in expanded for h in range(ell))
    print("D=85, top",row.s,row.t,"native phase, optional 13 and all projections PASS")

def check_inverse(row,j):
    coords=row.coords(j)
    u1,v1,u2,v2=coords
    S,T,c,b=(u1+u2)//2,(v1+v2)//2,(v1-v2)//2,(u2-u1)//2
    g=gcd(S,T)
    assert (g,S//g,T//g,c,b)==(row.g,row.s,row.t,row.c+row.s*j,row.b+row.t*j)
    assert F(c-row.c,row.s)==j
    return coords

pairs={}
for row in (Row(1,505,502,2,2),Row(1,85,82,2,2),Row(3,1,-2,0,2),turn,bulk):
    for j in range(-8,9):
        rep=check_inverse(row,j)
        assert rep not in pairs
        pairs[rep]=row,j
print("ordered signed representation inverse across",len(pairs),"lifted rows PASS")

def z_ok(Z):
    return F(X,3)<=Z<=X
def sector(row,Z):
    if Z-H<row.a0<=Z+H:return "T"
    if row.a0<=Z-H:return "B"
    return "empty"
def check_plateau(row,Z,N):
    assert z_ok(Z)
    assert N<=F(108*D*N+1,108*D)<2*N and gcd(108*D*N+1,D)==1
    for Y in (Z,Z+H):
        R=Y-row.a0
        assert R>0
        assert F(row.A,B*B)*R > F(N,2)**2

Z_turn=turn.a0+F(H,2)+F(1,3)
Z_bulk=F(X,2)+F(2,3)
assert sector(turn,Z_turn)=="T" and sector(bulk,Z_bulk)=="B"
check_plateau(turn,Z_turn,N_T)
check_plateau(bulk,Z_bulk,N_B)

for row,phase,j,N,which in ((turn,73,0,N_T,"T"),(bulk,181,-6,N_B,"B")):
    m,mp=row.norms(j)
    assert m%216==phase and m*mp%D==0
    assert row.a0+row.A*(row.x+j)**2==m
    moments=[m-H,m,m-F(1,3),m+F(1,3),m-H-F(1,3)]
    assert all(z_ok(Z) for Z in moments)
    inside=lambda Z:int(m<=Z+H)-int(m<=Z)
    assert [inside(Z) for Z in moments]==[1,0,1,0,0]
    assert sector(row,m)==sector(row,m-H)==which
    w=F(1,8*N)
    radius=abs(row.x+j)+w
    Y=row.a0+row.A*radius**2
    assert Y.denominator>1
    for Z,position in ((Y,"lower"),(Y-H,"upper")):
        assert z_ok(Z) and sector(row,Z)==which
        assert (Z if position=="lower" else Z+H)==Y
        R=Y-row.a0
        assert R==row.A*radius**2
        shift_sign=1 if row.x+j<0 else -1
        for ell in (1,5,17,D):
            P=108*D//ell
            r=j%(108*D)
            center=-row.x-shift_sign*radius
            h=(F(center-r,P)+F(1,2)).__floor__()
            assert r+h*P==j
            delta=abs(row.x+j+shift_sign*radius)
            assert delta==w and delta<P/2
            assert 0<Y-m<=2*row.A*radius*w+row.A*w*w
    print("phase",phase,which,"both literal atoms, rational near-endpoints and inverse PASS")

# For a primitive sixth root z, z^2=z-1. Use both signed directions
# with a nonempty truncated block from the dyadic u interval.
powers=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
for ell in (5,17):
    P=108*D//ell
    start=(N_T*P)+2
    selected=range(start,start+36)
    delta=F(P,6)
    assert delta==min(delta,P-delta)
    accum=[]
    for sign in (-1,1):
        pref=(0,0)
        weighted=(F(0),F(0))
        for u in (sign*t for t in selected):
            a,b=powers[u%6]
            pref=(pref[0]+a,pref[1]+b)
            assert abs(pref[0])+abs(pref[1])<=3
            weighted=(weighted[0]+F(a,u),weighted[1]+F(b,u))
        assert pref==(0,0)
        assert sum(map(abs,weighted))<=F(3,start)<sum(F(1,u) for u in selected)
        accum.append(weighted)
    a,b=accum[1]
    assert accum[0]==(-a-b,b)
print("both one-sign geometric prefixes and Abel weights PASS")

assert F(5,6)-F(3,16)==1-F(17,48)==F(31,48)
assert F(2,3)-(F(31,48)+F(1,96)+F(1,384))==F(1,128)
assert F(5,24)-F(3,16)==F(3,8)-F(17,48)==F(1,48)
# Here log log X < 16, A <= 2X, both R_T<=2H and R_B<=2X.
# The bounds 38*X^(1/6), 38*X^(1/3) follow when B>=H/16.
assert 20*38*2**128<N_T and 20*38*2**256<N_B
print("both B=X^5/8 plateaus, B=H/loglog X empty, and power gap PASS")

