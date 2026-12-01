#!/usr/bin/env python3
"""A303656 P3 round 5: exact portable core certificate, Python >= 3.8.
No network, factoring package, probable-prime assumption, or prior output.
The accompanying report supplies the infinite-quantifier proofs.
"""
from math import gcd, isqrt, prod
from hashlib import sha256
from itertools import product

P, DQ = 39929, 4881
C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*P)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
T = P*C
a = isqrt(T)
M = T-a*a
assert gcd(T,M) == gcd(C,P) == 1 and T % 24 == M % 8 == 1
assert C % 7 == 1 and pow(2,C-1,C) != 1

# Complete exact primality certificates for the six factors of M.
ell = 389178389
F = 2089489190214984898987368454299306463
G = 4346618559985846020058410966075811009792935310609833595160269567806881342569
Q = 6381417500003210492944948545677744177946859847
cert = [
 (202448556647,(449,10739)),
 (2117244805799028901253,(202448556647,)),
 (F,(2117244805799028901253,)),
 (33962010853,(647,56809)),
 (10935767494667,(33962010853,)),
 (17715943341360541,(10935767494667,)),
 (358960443982647281743,(17715943341360541,)),
 (45229015941813557499619,(358960443982647281743,)),
 (2442366860857932104979427,(45229015941813557499619,)),
 (1099065087386069447240742151,(2442366860857932104979427,)),
 (Q,(1099065087386069447240742151,))]
proven = {3,449,647,1327,2287,10739,56809,P,ell}
assert all(p >= 2 and all(p%d for d in range(2,isqrt(p)+1)) for p in proven)
for n, qs in cert:
    assert set(qs) <= proven and len(set(qs)) == len(qs)
    b = prod(qs)
    assert (n-1)%b == 0 and b*b > n and pow(2,n-1,n) == 1
    assert all(gcd(pow(2,(n-1)//q,n)-1,n) == 1 for q in qs)
    proven.add(n)

def lucas(k):
    # In (Z/GZ)[t]/(t^2-t+2), coefficient of t in t^k is U_k(1,2).
    def mul(x,y):
        u,v=x; s,t=y
        return ((u*s-2*v*t)%G,(u*t+v*s+v*t)%G)
    z,w=(1,0),(0,1)
    while k:
        if k&1: z=mul(z,w)
        w=mul(w,w); k//=2
    return z[1]
assert (G+1)%Q == 0 and (Q-1)**2 > G and gcd(28,G) == 1
assert lucas(G+1) == 0 and gcd(lucas((G+1)//Q),G) == 1
proven.add(G)
ps = (1327,2287,ell,F,G)
assert set(ps) <= proven and len(set(ps)) == 5
assert M == 3*prod(ps) and all(gcd(C,p)==1 for p in (3,)+ps)
assert [M.bit_length(),(M//(3*1327*2287)).bit_length(),F.bit_length(),G.bit_length()] == [424,401,121,252]
assert P == 173**2+100**2 and ell == 12745**2+15058**2
assert G == 65120221061638033105572539092081657188**2+10294433878035272541616612556815767515**2

def jac(b,n):
    assert n > 0 and n%2
    b,z=b%n,1
    while b:
        while b%2 == 0:
            b//=2
            if n%8 in (3,5): z=-z
        b,n=n,b
        if b%4 == n%4 == 3: z=-z
        b%=n
    return z if n==1 else 0

def psi(p,k):
    assert gcd(k,3*P*p)==1
    return jac(k,3)**((1-jac(-1,p))//2)*jac(k,P)**((1-jac(3,p))//2)*jac(k,p)
assert jac(M//3,3)==jac(M//3,P)==-1
rows=[]
for i,p in enumerate(ps):
    row=[0 if i==j else (1-psi(p,q))//2 for j,q in enumerate(ps)]
    row[i]=sum(row)%2
    rows.append(row)
assert rows == [[0,1,0,1,0],[0,0,1,1,0],[0,1,1,1,1],[0,0,1,0,1],[0,0,1,1,0]]
left=[z for z in product((0,1),repeat=5) if all(sum(z[i]*rows[i][j] for i in range(5))%2==0 for j in range(5))]
assert left == [(0,0,0,0,0),(0,1,0,0,1),(1,0,1,1,0),(1,1,1,1,1)]

def covers(h):
    # Raw signed local conditions, separately from the character matrix.
    good=[]
    for mask in range(32):
        d=prod(p for i,p in enumerate(ps) if mask>>i&1); e=(M//3)//d
        eps=jac(d*h,3); j=(1-jac(d*h,P))//2
        s1=eps*3**j*d*h; s2=eps*3**(1-j)*e*h
        raw=[jac(-3*s2,p) if d%p==0 else jac(3*s1,p) for p in ps]
        linear=[psi(p,(e if d%p==0 else d)*h)*jac(3,p) for p in ps]
        assert raw==linear
        if raw==[1]*5: good.append(mask)
    return good
assert covers(1)==[] and covers(C)==[0,1,30,31]
N1,N2=3*P*2287*G,P*1327*ell*F
assert N1*N2 == P*P*M and jac(C,N1)==jac(C,N2)==-1

def val(n,p):
    assert n
    e=0
    while n%p==0: n//=p; e+=1
    return e,n%p
# Actual local controls for s1=-3C, s2=-(M/3)C at every M-prime except 3.
for p in ps:
    m=M//p
    t=((m-3*pow(4*m*C,-1,p))*pow(a,-1,p))%p
    x=(2*a+p*t)%(p*p)
    e1,u1=val(-3*C*(x*x-T),p)
    e2,u2=val(-(M//3)*C*(x*x-4*T),p)
    assert e1==0 and jac(u1,p)==1 and (e2,u2)==(2,1)

# Both actual quaternion anchors and exact two-dimensional lattice minima.
anchors=[
 (68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831,
  142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980,4,48,
  356987644259965424121975303927144128617094718026996628812158937),
 (126486535191847620663967929100395960554098739324243886260240298197442372808914657019468991688747949101449162963713572879118427,
  95423245000739644803107651060481140277995385197770424227723410472159704702682958594252363190364843574756710858422206648212562,746,1,
  2154764606972406555427258717672419223059966351798035315381026727)]
assert anchors[0][0]**2+anchors[0][1]**2-32*DQ==C
assert anchors[1][0]**2+anchors[1][1]**2+746**2*DQ==C
def dot(v,w): return DQ*(v[0]*w[0]+v[1]*w[1])+v[2]*w[2]
for aa,bb,h,c,bound in anchors:
    r=(-bb*pow(aa,-1,h))%h
    v,w=[h,0,-aa],[r,1,(-aa*r-bb)//h]
    uv,uw=[1,0],[0,1]
    while True:
        if dot(w,w)<dot(v,v): v,w,uv,uw=w,v,uw,uv
        k=(dot(v,w)+dot(v,v)//2)//dot(v,v)
        if k==0: break
        w=[y-k*x for x,y in zip(v,w)]; uw=[y-k*x for x,y in zip(uv,uw)]
    assert abs(uv[0]*uw[1]-uv[1]*uw[0])==1
    assert all(aa*z[0]+bb*z[1]+h*z[2]==0 for z in (v,w))
    lam=dot(v,v)
    assert lam<=dot(w,w) and 2*abs(dot(v,w))<=lam
    assert isqrt((lam-1)//c)+1==bound
    print('Certified height-product lower bound:',bound)
assert anchors[0][-1]>2**207 and anchors[1][-1]>2**210
assert (anchors[1][-1]+3)//4>2**208

# Inputs to the proved all-D root-number theorem, not a numerical L-value.
DE=M*T
assert DE.bit_length()==1271 and DE%8==1 and DE%9==6

# Actual opposite-status controls: SAME M, P and 832-bit size, but NOT C.
c0=9772522127688030098806083247876863408052228683597763336255622868
ap=(c0*c0+1-M)//2
Cp=(ap*ap+M)//P
U=137175688624939869222324975241899370501711746105859121270077343468374456195598863570085271659585839987904735197717033405030207
V=-79292305563549057353945072394161485839139737633444578768830834318294355444345989931806034208564858906001415237999653203742184
assert ap*ap+M==(ap-1)**2+c0*c0 and Cp==U*U+V*V
assert Cp%25==5 and C%5==4
assert jac(3*P,5)==jac(1327*P,5)==-1
q=1000000087
assert q%4==3 and all(q%d for d in range(2,isqrt(q)+1))
am=a+38263800984*326504985266541300
Cm=(am*am+M)//P
assert Cm%q==0 and (Cm//q)%q!=0 and C%q!=0
for ax,cx in ((ap,Cp),(am,Cm)):
    assert ax*ax+M==P*cx and isqrt(P*cx)==ax
    assert cx!=C and cx.bit_length()==832 and gcd(ax,M)==gcd(cx,P)==1
    assert (ax-a)%(P*P)==0 and ax%4==0 and (P*cx)%24==1
    assert [psi(p,cx) for p in ps]==[psi(p,C) for p in ps]
    assert covers(cx)==[0,1,30,31]
print('PASS: same-M/P 832-bit positive and odd-inert negative controls, both distinct from C.')
print('PASS: exact original C; complete proved-prime factorization of M;')
print('rank-3 local matrix, h=1 excluded, h=[C] has four surviving covers;')
print('actual local controls; both original-anchor height bounds; root-number inputs.')
print('Literal original C: UNKNOWN. A surviving local cover is not a rational point.')
