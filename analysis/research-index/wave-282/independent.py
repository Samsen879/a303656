"""Independent exact controls for the endpoint and switched determinant proofs."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


def ceil_sqrt(n):
    x=isqrt(n)
    return x+(x*x<n)


def direct(lo,hi,S):
    rows=set()
    for a in range(-isqrt(hi),isqrt(hi)+1):
        j0=ceil_sqrt(max(0,lo-a*a))
        j1=isqrt(hi-a*a)
        for d in range(j0,j1+1):
            for j in ({d,-d} if d else {0}):
                if a:
                    for c in range(-S,S+1):
                        b,rem=divmod(6+j*c,a)
                        if rem==0 and c*c+b*b<=S*S:
                            rows.add((a,j,c,b))
                elif j and -6%j==0 and abs(-6//j)<=S:
                    c=-6//j
                    b1=isqrt(S*S-c*c)
                    rows.update((a,j,c,b) for b in range(-b1,b1+1))
    return rows


def switched(lo,hi,S):
    rows=set()
    mask_was_proper=False
    for r in (1,2,3,6):
        n=6//r
        for q in range(1,S//r+1):
            u1=min(q,isqrt(S*S//(r*r)-q*q))
            if 0<u1<q and 2*u1+1<q:
                mask_was_proper=True
            for u in range(-u1,u1+1):
                if gcd(u,q)!=1:
                    continue
                W=q*q+u*u
                if r*r*W>S*S:
                    continue
                root_lo=ceil_sqrt(max(0,q*q*(W*lo-n*n)))
                top=q*q*(W*hi-n*n)
                if top<0:
                    continue
                root_hi=isqrt(top)
                base=n*pow(u,-1,q)%q
                for low,high in ((root_lo,root_hi),(-root_hi,-root_lo)):
                    start= -((-(n*u+low))//W)
                    stop=(n*u+high)//W
                    for a in range(start+(base-start)%q,stop+1,q):
                        j,rem=divmod(a*u-n,q)
                        assert rem==0
                        assert (W*a-n*u)**2+(n*q)**2==W*q*q*(a*a+j*j)
                        assert lo<=a*a+j*j<=hi
                        row=(a,j,r*q,r*u)
                        for k in range(4):
                            aa,jj,c,b=row
                            assert aa*b-jj*c==6
                            rows.add(row)
                            row=(jj,-aa,b,-c)
    return rows,mask_was_proper


for lo,hi,S in ((1,500,1),(40,230,9),(67,67,17),(3000,3100,12)):
    candidates,mask=switched(lo,hi,S)
    assert candidates==direct(lo,hi,S)
# Closed upper endpoints and both phase gates.
proper=False
for s,t,c,b,phase,want in ((219,218,6,6,73,8),(227,224,2,2,181,12)):
    hi=s*s+t*t
    m=hi+c*c+b*b-12
    allrows,mask=switched(hi-163,hi,12)
    assert allrows==direct(hi-163,hi,12)
    proper |= mask
    canonical={r for r in allrows if r[0]%2 and not any(x%2 for x in r[1:])}
    assert len(canonical)==want and (s,t,c,b) in canonical
    assert (s,t,c,b) not in switched(hi-163,hi-1,12)[0]
    assert (s,t,c,b) in switched(hi,hi,12)[0]
    assert m%216==phase
    assert (s-b)**2+(t+c)**2==m and (s+b)**2+(t-c)**2==m+24
    print("turning atom",phase,m,len(canonical))
assert proper
print("whole and partial switched blocks, all signed orientations, Q=1, both literal atoms")


for d in (5,13,65):
    q=108*d
    for s,t in ((65,4),(15,2),(11,4),(3,2)):
        c0=-6*pow(t,-1,s)%s
        vals=[]
        for k in range(q):
            c=c0+s*k
            b,rem=divmod(6+t*c,s)
            assert rem==0
            m=s*s+t*t+c*c+b*b-12
            vals.append(m%216 if c%2==0 and m*(m+24)%d==0
                        and m%216 in (73,181) else None)
        for a,b in zip(vals[:q//2],vals[q//2:]):
            assert (a,b)==(None,None) or {a,b}=={73,181}
# Full split-row test with isotropic top direction and independent bottom.
isotropic=0
for p in (5,13,17,29):
    for g in (1,3):
        n=6//g
        for s,t in product(range(p),repeat=2):
            if s==t==0:
                continue
            if s:
                c,b=0,n*pow(s,-1,p)%p
            else:
                c,b=-n*pow(t,-1,p)%p,0
            A=(s*s+t*t)%p
            if A==0:
                assert (s*c+t*b)%p
                isotropic+=1
            roots=0
            for k in range(p):
                norm=g*g*A+(c+s*k)**2+(b+t*k)**2
                roots+=(norm*norm-144)%p==0
            assert roots<=(4 if A else 2)
print("both phase half-period gates and nonlinear/linear split densities",isotropic)

# The exact operator equality comes from the flat triangle F=2T_16-T_8.
def tri(u,a):
    return max(F(0),1-abs(u)/a)

def flat(u):
    return 2*tri(u,16)-tri(u,8)
for k in (-40,-16,-15,-8,-7,0,7,8,15,16,40):
    assert flat(F(k))==max(F(0),min(F(1),2-F(abs(k),8)))
assert all(flat(F(k)-j)==1 for k in range(-4,5) for j in range(-4,5))
assert all(flat(F(k)-j)==0 for k in (20,-20,27,-27) for j in range(-4,5))

# Local majorizer, exactly at prime powers for both activation choices.
for p in (5,13,17,29,37):
    y=F(p+1,2*p-1)
    assert 2*(1-y)<1 and y<=F(2,3)
    assert 2*(1+2*y)-2*(1-y)==6*y
    for e in range(1,15):
        for q in (1-y,1+2*y):
            assert 0<(e+1)*q<3*(e+1)<=6**e
# Two bins, with the real degree 13 and 15 tails, both may be activated.
data=([F(i+1,2*i-1) for i in range(5,19)],
      [F(i+1,2*i-1) for i in range(31,47)])
M=[13,15]
P,U,V=[],[],[]
for items,m in zip(data,M):
    es=[F(1)]+[F(0)]*len(items)
    for y in items:
        for j in range(len(items),0,-1):
            es[j]+=y*es[j-1]
    P.append(prod(1-y for y in items))
    U.append(sum((-1)**j*es[j] for j in range(m)))
    V.append(es[m])
    assert P[-1]<=U[-1]<=P[-1]+V[-1]
    assert V[-1]<=prod(1+2*y for y in items)/2**m
L=prod(U)-sum(V[i]*U[1-i] for i in range(2))
abs_majorizer=sum((1+len(S))*prod(V[j] if j in S else P[j] for j in range(2))
                  for k in range(3) for S in combinations(range(2),k))
assert abs(L)<=abs_majorizer
print("kernel plateau/support and uniform multiplicative majorizer controls")

# Exact exponent comparisons, including the balanced K and the 7/10 case.
for theta in (F(2,3),F(7,10),F(11,15),F(749,1000)):
    k=theta/3-F(1,6)
    power=2*theta/3+F(1,6)
    assert 0<k and power<F(2,3)
    assert theta-k==theta/2+F(1,4)+k/2==power
    assert max(3*theta/2-F(1,2),3*theta/4)<=power
assert 2*F(7,10)/3+F(1,6)==F(19,30)
print("balanced turning exponent 19/30 and full 2/3 <= theta < 3/4 range")

