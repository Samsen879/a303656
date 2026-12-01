from fractions import Fraction as F
from math import gcd,isqrt,lcm

def order(a,q):
    seen=[1]
    v=a%q
    while v!=1:
        seen.append(v)
        v=v*a%q
    return seen

def strip7(n):
    while n%7==0:
        n//=7
    return n

a=3**24
assert (a-1)%7==0 and (a-1)%49
# Include moduli whose actual prime or composite orders lose a 7-part.
assert any(len(order(a,p))%7==0 for p in (29,43,71,113))
for e in (29,43,71,113,29*43,29*113):
    n=len(order(a,e))
    for k in range(1,5):
        stride=7**(2*k+1)
        assert len(order(pow(a,stride,e),e))==n//gcd(n,stride)
        assert (n//gcd(n,stride))%strip7(n)==0
print('exact stripped-order controls')

X=5**2880
s=3**1000+5**224
x=3*X//5+5
Y=X//100+19
for k,expected in ((1,[125,851]),(2,[125,38924]),(3,[125,896081])):
    W=7**(2*k)
    Q=49*W
    S=s%Q
    u=3*7**(2*k+1)
    g=pow(3,8,Q)
    assert pow(g,u,Q)==1
    assert pow(g,u//3,Q)!=1 and pow(g,u//7,Q)!=1
    # Lift one 7-adic digit at a time instead of walking every exponent.
    def exponent(d):
        z=(S-pow(5,d,Q))%Q
        j=next(j for j in range(3) if pow(g,j,7)==z%7)
        m=3
        for depth in range(2,2*k+3):
            q=7**depth
            j=next(j+m*b for b in range(7) if pow(g,j+m*b,q)==z%q)
            m*=7
        assert m==u and pow(g,j,Q)==z
        return j
    assert [exponent(d) for d in (224,296)]==expected
    for r,y in ((71,54),(179,0)):
        a0=pow(7**k,-1,216)
        a0+=216*((1-a0)*pow(216,-1,49)%49)
        b=49*(y*pow(49*7**k,-1,216)%216 or 216)
        a=isqrt((x-s)//W)+1
        a+=(a0-a)%(216*49)
        while gcd(a,b)!=1:
            a+=216*49
        even=s+W*(a*a+b*b)
        odd=even+W*216*(6*pow(216,-1,49)%49)
        assert even%216==odd%216==r and x<even<odd<=x+Y
        assert (even-s)//W%49==1 and (odd-s)//W%49==7
        assert (even-S)%Q==W and (odd-S)%Q==7*W
    print('lift and literal witnesses',k,S,expected)

# Exact SOS norm on a toy full frequency space, including both allowed and
# forbidden contrasts and p^2. Build the entire residue basis, then check
# PSD by exact Schur elimination over Q.
B=9
P=lcm(*range(1,B+1))
allow=sum(1<<i for i in range(P) if i%3 and i%7 not in (0,3))
A=allow.bit_count()
vs=[]
basis={}
for d in range(1,B+1):
    for r in range(d):
        v=sum(1<<i for i in range(r,P,d))
        a=v
        while a and a.bit_length() in basis:
            a^=basis[a.bit_length()]
        if a:
            vs.append(v)
            basis[a.bit_length()]=a
assert len(vs)==sum(sum(gcd(a,d)==1 for a in range(d)) for d in range(1,B+1))
G=1+F(1,2)+F(2,5)
mat=[[G*F((v&w).bit_count(),P)-F((v&w&allow).bit_count(),A) for w in vs] for v in vs]
nullity=0
for i,row in enumerate(mat):
    d=row[i]
    assert d>=0
    if not d:
        assert all(v==0 for v in row[i:])
        nullity+=1
        continue
    for j in range(i+1,len(mat)):
        c=mat[j][i]/d
        for k in range(i+1,len(mat)):
            mat[j][k]-=c*row[k]
assert nullity>=1
# K_B takes the constant G on allowed addresses and has CRT norm squared G.
K=[1+(F(1,2) if i%3 else -1)+(F(2,5) if i%7 not in (0,3) else -1) for i in range(P)]
assert sum(v*v for v in K)/P==G and all(K[i]==G for i in range(P) if allow>>i&1)
print('complete SOS norm',G,'dimension',len(vs),'nullity',nullity)

# Re-run both actual endpoint controls with direct residue counting.
s,t=3**1000+5**224,3**2008+5**296
M=1512
Y=M*8192+17
p,q=11,19
Rp,Rq={s%p,t%p},{s%q,t%q}
a,b=[i for i in range(p) if i not in Rp][:2]
period=p*p*q
def f(n):
    return q*((n%p==a)-(n%p==b))*(n%q not in Rq)
def g(n):
    return (n%(p*p)==a)-(n%(p*p)==a+p)
for r,z,delta in ((287,509146,-880194),(1043,509506,-52554)):
    lo,hi=(x-r)//M,(x+Y-r)//M
    prof=[(f(r+M*j),g(r+M*j)) for j in range(period)]
    q1,q2=(sum(n[i]**2 for n in prof) for i in (0,1))
    assert (q1,q2)==(142956,38) and sum(u*v for u,v in prof)==0
    raw=sum(sum(w*w for w in prof[j%period]) for j in range(lo+1,hi+1))
    assert raw==z and raw*period-(hi-lo)*(q1+q2)==delta
    print('physical restriction',r%216,raw,delta)
