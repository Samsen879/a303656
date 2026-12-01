"""Independent polynomial, Hensel-seed and finite-field checks for #2466."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

w = 145136801226917022041956472894336429954
aa, bb, cc = 11000*w*w+35600*w-15989, 40000*w*w-492800, -640000
u, v = bb-F(aa*aa, 3), F(2*aa**3, 27)-F(aa*bb, 3)+cc
T = F(11*(391600*w+782401), 3)

def mod(t, m):
    t = F(t)
    return t.numerator*pow(t.denominator, -1, m) % m

def add(*fs):
    return [sum(f[i] if i < len(f) else 0 for f in fs)
            for i in range(max(map(len, fs)))]

def mul(*fs):
    f = [1]
    for g in fs:
        c = [0]*(len(f)+len(g)-1)
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                c[i+j] += a*b
        f = c
    return f

def derivative(f):
    return [i*a for i, a in enumerate(f) if i] or [0]

def get_q(n, m, u, v):
    f = [v, u, 0, 1]
    return add(mul(f,f,m,m,m,m), mul([0,-6],f,n,n,m,m),
               mul([-8],f,n,n,n,m), mul([-4*u,0,-3],n,n,n,n))

def evaluate(f, x, p, square):
    a, b = 0, 0
    for c in reversed(f):
        a,b = (a*x[0]+square*b*x[1]+c)%p,(a*x[1]+b*x[0])%p
    return a,b

def exact_scaled(s, precision):
    A,B,C,D,X,Z,U,V = s
    p = 11
    q = get_q([1,-p*A+p*p*C,-p*p*B+p**4*D],
              [p*A,p*p*B],u,v)
    h = list(reversed(q))
    jets = []
    for f, scale, valuation in [(q,p,1),(derivative(q),p,1),
                                (h,p,8),(h,p*p,14)]:
        jet = [F(x*scale**i,p**valuation) for i,x in enumerate(f)]
        assert all(x.denominator%11 for x in jet)
        jets.append([mod(x,precision) for x in jet])
    f,d,g,h = jets
    return [evaluate(t,(a,0),precision,2)[0]
            for t,a in [(f,X),(d,X),(g,Z),(derivative(g),Z)]] + [
            v for t in [h,derivative(h)]
            for v in evaluate(t,(U,V),precision,2)]

def reduced(s):
    A,B,C,D,X,Z,U,V = s
    h = [D,C,1]
    tail = mul([4*B],add(mul(h,h,h),[0,0,0,mod(v,11)*B**3]))
    neck = [0]*6+[4*B,4*A,-3]
    return [(-4*mod(u/11,11)-8*mod(v,11)*A)%11,-6*X%11]+[
        evaluate(t,(Z,0),11,2)[0] for t in [neck,derivative(neck)]]+[
        v for t in [tail,derivative(tail)] for v in evaluate(t,(U,V),11,2)]

seed = [6,10,8,7,0,4,0,3]
for k in range(11):
    s = [(a+k*(2*i+1))%11 for i,a in enumerate(seed)]
    assert exact_scaled(s,11)==reduced(s)
assert exact_scaled(seed,11)==[0]*8
b = exact_scaled(seed,121)
cols=[]
for i in range(8):
    c = exact_scaled([a+11*(j==i) for j,a in enumerate(seed)],121)
    assert all((x-y)%11==0 for x,y in zip(c,b))
    cols.append([(x-y)//11%11 for x,y in zip(c,b)])
det = sum((-1)**sum(a>b for i,a in enumerate(q) for b in q[i+1:])
          *prod(cols[j][i] for i,j in enumerate(q))
          for q in permutations(range(8)))%11
assert det==6
lift=[381357741,1927132008,2081794239,1712432212,
      1233656567,37109758,392285410,158333057]
assert [x%11 for x in lift]==seed and exact_scaled(lift,11**9)==[0]*8
assert mod(v,11)==7
g=[7,8,1]
tail=[x%11 for x in add(mul(g,g,g),[0,0,0,mod(v,11)*10**3])]
assert tail==[x%11 for x in mul([-3,1],[-6,1],[-18,0,1],[-18,0,1])]
assert [x for x in range(11) if evaluate(tail,(x,0),11,2)==(0,0)]==[3,6]
assert all(evaluate(derivative(tail),(x,0),11,2)!=(0,0) for x in (3,6))
assert 18%11 not in {i*i%11 for i in range(11)}
assert (4*10+4*6*4-3*4*4)%11==0
assert (4*6-6*4)%11==0 and (-10*pow(6,-1,11))%11!=0
assert mod(-4*u/11-8*v*6,11)==0 and mod(v,11)!=0
assert mod(-(4*u**3+27*v*v),11)!=0

# Derive P-alpha Q in Q[alpha]/(alpha^3+u*alpha+v), for literal u,v.
# Leave x, N and M as independent indeterminates.
def lift_monomial(i, j, k, ell, a=1):
    return {(i,j,k,ell):F(a)} if a else {}

def sadd(*fs):
    d={}
    for f in fs:
        for t,a in f.items():
            d[t]=d.get(t,0)+a
    return {t:a for t,a in d.items() if a}

def smul(*fs):
    d={(0,0,0,0):F(1)}
    for f in fs:
        out={}
        for t,a in d.items():
            for s,b in f.items():
                ans=tuple(i+j for i,j in zip(t,s))
                out[ans]=out.get(ans,0)+a*b
        d=sadd(out)
    for i,j,k,l in sorted(d,key=lambda t:-t[3]):
        if l>=3:
            while any(t[3]>=3 for t in d):
                t=max(d,key=lambda t:t[3])
                i,j,k,l=t
                a=d.pop(t)
                for ell,c in ((l-2,-u),(l-3,-v)):
                    sub=i,j,k,ell
                    d[sub]=d.get(sub,0)+a*c
            break
    return sadd(d)

one,x,n,m,r=[lift_monomial(*t) for t in
      ((0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))]
def sc(a): return lift_monomial(0,0,0,0,a)
f=sadd(smul(x,x,x),smul(sc(u),x),sc(v))
xm=sadd(smul(x,m),n)
G=sadd(smul(xm,xm,xm),smul(sc(u),xm,m,m),smul(sc(v),m,m,m))
Q=sadd(smul(f,f,m,m,m,m),smul(sc(-6),x,f,n,n,m,m),smul(sc(-8),f,n,n,n,m),
       smul(sadd(smul(sc(-3),x,x),sc(-4*u)),n,n,n,n))
W=sadd(smul(f,m,m),smul(sc(2),sadd(smul(x,x),sc(u)),n,m),smul(x,n,n),
       smul(sadd(smul(sc(2),x,n,m),smul(sc(2),n,n)),r),smul(sc(2),n,m,r,r))
xr=sadd(x,smul(sc(-1),r))
assert sadd(smul(xr,Q),smul(sc(4),n,f,G))==smul(xr,W,W)
# At G=0 there is a cubic root r=x+N/M. Check the specialized Q
# identity used in both the Q11 coprimality and Q7 main-degree-one proofs.
def substitute_n(form, value):
    return sadd(*(smul(lift_monomial(i,0,k,l,a),*[value]*j)
                  for (i,j,k,l),a in form.items()))
n_on_G=smul(sc(-1),xr,m)
fp=sadd(smul(sc(3),r,r),sc(u))
assert not substitute_n(G,n_on_G)
assert substitute_n(Q,n_on_G)==smul(xr,xr,fp,fp,m,m,m,m)
print("Q11: determinant",det,"exact modulo",11**9,
      "and depth-two simple residues 3,6; universal ordinate-square identity")

# Count curves by actual square values in both residue fields.
p=7
u7,v7,j7,t7=[mod(z,p) for z in (u,v,-27*v,T)]
assert (u7,v7,j7,t7)==(1,3,3,5)
field=list(product(range(7),repeat=2))
def mm(x,y):
    return ((x[0]*y[0]+3*x[1]*y[1])%7,(x[0]*y[1]+x[1]*y[0])%7)
qr={z:0 for z in field}
for x in field: qr[mm(x,x)]+=1
f=[3,1,0,1]
def count(f, small, scale):
    if small:
        return 1+sum(sum(y*y%7==scale*evaluate(f,(x,0),7,3)[0]%7 for y in range(7))
                     for x in range(7))
    return 1+sum(qr[mm((scale,0),evaluate(f,x,7,3))] for x in field)
assert count(f,True,5)==10
assert count(f,True,5*3)==6
branch=(1,1)
assert evaluate([5,5,1],branch,7,3)==(0,0)
assert qr[evaluate([-4,0,-3],(5,0),7,3)]==2  # F49 squares include all F7 units.
assert qr[evaluate([-4,0,-3],branch,7,3)]==2
def qchar(y):
    return 0 if y%7==0 else 1 if y%7 in (1,2,4) else -1
assert qchar(-4-3*5**2)==-1
def q5(b,c):
    return (25+5*b+c)%7
smooth=[]
for b,c in field:
    if q5(b,c)==0 or (b*b-4*c)%7==0: continue
    d=[c,b,1]
    for ell in (1,3):
        assert qr[mm((ell,0),(ell,0))]==2
        if qchar(ell*q5(b,c))!=-1 or qr[evaluate(d,branch,7,3)]!=2:
            continue
        poly=mul(f,d)
        n1,n2=count(poly,True,3*ell),count(poly,False,3*ell)
        a1=8-n1
        assert (a1*a1-50+n2)%2==0
        smooth.append((ell,b,c,a1,(a1*a1-50+n2)//2))
assert len(smooth)==14 and all(row[3:]!=(-4,18) for row in smooth)
assert (1,0,6,2,6) in smooth
assert [(a,b) for a in range(-4,5) for b in range(-2,3)
        if 0<a*a+6*b*b<11 and (a*a+6*b*b)%2]==[
            (-3,0),(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1),(3,0)]
psi=[-1,12*3,6,0,3]
K=[-8*3**2-1,-4*3,-5,20*3,5,0,1]
good=[]
for m in [[1,0]]+[[i,1] for i in range(7)]:
    for n in product(range(7),repeat=3):
        a=add([0]+m,n)
        G=add(mul(a,a,a),mul(a,m,m),mul([3],m,m,m))
        q=get_q(n,m,1,3)
        test=[a%7 for a in add(mul(n,G,psi,psi),mul([2],K,q))]
        assert any(test) or not any(n) and not any(m)
        if all(evaluate(test,(x,0),7,3)==(0,0) for x in range(7)):
            good.append((n,m,test[1]))
assert good==[((1,3,3),[6,1],3)]
literal=[-4,0,-3]  # D=1 mod 7.
assert evaluate(literal,(1,0),7,3)==(0,0)
assert evaluate(derivative(literal),(1,0),7,3)!=(0,0)
assert [i*pow(4,-1,7)%7 for i in literal]==[6,0,1]
print("Q7: smooth charts",len(smooth),"positive degree-three control",(2,6),
      "degree-nine pointwise survivor and failed coefficient",good[0])
