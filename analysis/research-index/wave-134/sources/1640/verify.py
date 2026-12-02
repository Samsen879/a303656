from collections import defaultdict
from functools import cache
from math import isqrt, prod

M, N = 46189, 11305
L = M - N
b, a = 3**M, 3**(2*N)
A, B = (b*b-a)//2, (b*b+a)//2
C = (20748,45220,13260,184756,15708,20020,12540)
p, q = 5301533, 956353
assert all(all(r%i for i in range(2,isqrt(r)+1)) for r in (p,q,53))
assert all(pow(3,C[3],r)==1 for r in (p,q))
assert A%32==16 and B%2==1

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mobius_terms(n):
    terms = [(1,1)]
    for r in range(2,isqrt(n)+1):
        if n%r==0:
            terms += [(d*r,-s) for d,s in terms]
            while n%r==0:
                n//=r
    if n>1:
        terms += [(d*n,-s) for d,s in terms]
    return terms

@cache
def factor(g,n):
    terms = mobius_terms(n)
    num = prod(3**(g*n//d)-1 for d,s in terms if s==1)
    den = prod(3**(g*n//d)-1 for d,s in terms if s==-1)
    z, rem = divmod(num,den)
    assert rem==0
    e = (z & -z).bit_length()-1
    return sum(s*g*n//d for d,s in terms), e, z>>e

def residues(g,n):
    d,e,z = factor(g,n)
    return d,e,z%p,z%q

def states(items):
    # degree, removed twos, selected residues, complementary residues
    out = [(0,0,1,1,1,1)]
    for d,e,a,b in items:
        new = []
        for k,j,u,v,s,t in out:
            new.append((k,j,u,v,s*a%p,t*b%q))
            new.append((k+d,j+e,u*a%p,v*b%q,s,t))
        out = new
    return out

def square_half(x,r):
    return ((x%r)*((r+1)//2))**2%r

def goals(r):
    return tuple((z-b*b)*pow(2,-1,r)%r for z in (1,-1))

gp,gq = goals(p),goals(q)
fp,fq = pow(3,2*N,p),pow(3,2*N,q)
plus_items = [residues(8,2*d) for d in divisors(L//4)]
assert len(plus_items)==16 and sum(row[1] for row in plus_items)==1
Y = defaultdict(set)
for d,_,u,v,s,t in states(plus_items):
    h = M-d
    if 0<h<2*N:
        yp = square_half(s*pow(3,2*N-h,p)-u*pow(3,h,p),p)
        yq = square_half(t*pow(3,2*N-h,q)-v*pow(3,h,q),q)
        Y[yp].add(yq)
assert (len(Y),sum(map(len,Y.values())))==(876,3780)

def check(g,cut=0):
    items = [residues(g,d) for d in divisors(2*L//g) if d!=cut]
    mid = len(items)//2
    left = states(items[:mid])
    right = defaultdict(list)
    for d,*rest in states(items[mid:]):
        right[d].append(rest)
    opts = [(0,1,1,1,1,1)]
    if cut:
        assert g in (17,19) and cut%g
        opts = []
        for i,j in ((cut,g*cut),(g*cut,cut)):
            d,_,z = factor(1,i)
            _,_,w = factor(1,j)
            opts.append((d,z,z%p,z%q,w%p,w%q))
    count=hits=joint=0
    for d0,z,ap,aq,bp,bq in opts:
        for delta in range(-5,7):
            want = M+delta-d0
            if want%g:
                continue
            shift = delta-d0
            for ell in range(-4,4):
                nr = z*3**max(shift,0)*2**max(ell,0)
                dr = 3**max(-shift,0)*2**max(-ell,0)
                if nr*800<=dr*297 or nr*990>=dr*1300:
                    continue
                for d,e,u,v,s,t in left:
                    for f,U,V,S,T in right.get(want-d,()):
                        j=e+f+ell
                        if j not in (1,2,3):
                            continue
                        count+=1
                        x=square_half(s*S*bp*(1<<(4-j))*fp-u*U*ap*(1<<j),p)
                        for z0 in gp:
                            ys=Y.get((z0-x)%p)
                            if ys:
                                hits+=len(ys)
                                xq=square_half(
                                    t*T*bq*(1<<(4-j))*fq-v*V*aq*(1<<j),q)
                                joint+=sum((w-xq)%q in ys for w in gq)
    return count,hits,joint

for g,n,h in ((9,426246,1351),(17,2900284,8226),
              (19,3254252,0),(323,796,0)):
    got=check(g)
    assert got==(n,h,0)
    print("whole",g,got)
for g,expected in ((17,(15056574,42337,0)),(19,(13025975,0,0))):
    rows=[check(g,d) for d in divisors(2*L//g) if d%g]
    got=tuple(map(sum,zip(*rows)))
    assert len(rows)==32 and got==expected
    print("split",g,got)

u=2*prod(factor(323,j)[2] for j in (2,12,36,54,108,216))
v=3**19533*prod(factor(1,j)[2]
                for j in (816,2448,5168,7344,8208,15504,46512))
assert A%u==B%v==0 and (A//u-u)%2==(B//v-v)%2==0
x,y=(A//u-u)//2,(B//v-v)//2
U=b*b+2*(x*x+y*y)
H,n=25+b**4,25+U*U
assert H<n<=2*H and U%3==2 and U%16==11 and U%53**2==1
for j,c in enumerate(C,1):
    w=(U*U-pow(3,c,53**2))%(53**2)
    assert w!=0 and (w%53==0)==bool((5&j).bit_count()%2)
for j,(r,s,t,w) in ((4,(x,y,x+u,y+v)),(2,(x+u,y,x,y+v))):
    X,Yj=2*(r*t-s*w),2*(r*w+s*t)
    assert X*X+Yj*Yj==n-25-3**C[j-1]
assert (U%2**32,U%p,U%q)==(555120443,4544644,799557)
print("actual two norms",U%2**32,U%p,U%q)
