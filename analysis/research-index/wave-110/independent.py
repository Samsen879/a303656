from fractions import Fraction as F
from itertools import product
from math import isqrt

def fmul(x,y):
    a,b=x
    c,d=y
    return a*c-3*b*d,a*d+b*c+b*d

def relative_norm(x,y):
    return tuple(a+b for a,b in zip(fmul(x,x),fmul(y,y)))

assert (-4)*(-11)*44==1936 and F(66,1)<7*F(314,100)**2
roots=lambda p,fun: [s for s in range(p) if fun(s)%p==0]
assert roots(2,lambda x:x*x-x+3)==[] and roots(2,lambda x:x*x+1)==[1]
assert roots(3,lambda x:x*x-x+3)==[0,1] and roots(3,lambda x:x*x+1)==[]
pairs=list(product(roots(5,lambda x:x*x-x+3),roots(5,lambda x:x*x+1)))
assert sorted(pairs)==[(2,2),(2,3),(4,2),(4,3)]
assert [(w,i) for w,i in pairs if (-2+i*(w-1))%5==0]==[(2,2)]
assert relative_norm((-2,1),(-1,-1))==(-1,0)
assert 10**2-9*11==1
print("Minkowski norm classes 4/5; generator vanishes on one of four primes above 5; relative unit norm -1")

def mul(z,w):
    x,y=z
    u,v=w
    return x*u-y*v,x*v+y*u

def add(*pairs):
    return tuple(map(sum,zip(*pairs)))

def norm(z):
    return sum(a*a for a in z)

def quotient(z,w):
    h=norm(w)
    u,v=mul(z,(w[0],-w[1]))
    return F(u,h),F(v,h)

def exact(z,w):
    a,b=quotient(z,w)
    assert a.denominator==b.denominator==1
    return int(a),int(b)

def gcd(z,w):
    while w!=(0,0):
        x,y=quotient(z,w)
        # Python rounds rational ties to even, unlike the pinned routine.
        q,r=round(x),round(y)
        a,b=mul((q,r),w)
        z,w=w,(z[0]-a,z[1]-b)
        assert norm(w)<norm(z)
    return z

def gaussian_norm(x,y):
    return add(mul(x,x),mul(x,y),mul((3,0),mul(y,y)))

h=gaussian_norm((-2,-1),(0,1))
assert h==(1,2) and norm(h)==5
print("absolute norm-five image",h)

def decode(z,P,Q,b,d):
    assert P*b+Q*d==4 and P*P+Q*Q-11*(b*b+d*d)==200*z*z+36
    assert (P-b)%2==(Q-d)%2==0
    a,c=(P-b)//2,(Q-d)//2
    assert relative_norm((a,b),(c,d))==(50*z*z+9-2,4)
    w=gaussian_norm((a,c),(b,d))
    target=500*z**4+180*z*z+25
    assert norm(w)==5*target
    hits=[]
    for pi in [(2,1),(2,-1)]:
        if all(n.denominator==1 for n in quotient(w,pi)):
            pair=exact(w,pi)
            assert norm(pair)==target
            hits.append((pi,pair))
    assert hits
    return hits

assert decode(4,-57,25,3,7)==[((2,1),(99,-348))]
print("explicit #1503 orientation",(546,-597),(2,1),(99,-348))

def reconstruct(z,D,C):
    X=(4,-C)
    g=exact(gcd((D,0),X),(1,1))
    answers=[]
    for eta in [(1,0),(0,1),(-1,0),(0,-1)]:
        a,b=mul(eta,g)
        assert norm((a,b))==D and a%2==b%2==1
        P,Q=exact(X,(a,b))
        answers.extend(decode(z,P,Q,a,-b))
    return answers

def bound(z):
    A=50*z*z+9
    n=400*(A*A+44)
    D=(isqrt(n)-2*A)//11
    assert (11*D+2*A)**2 <= n < (11*(D+1)+2*A)**2
    return D

def square_candidates(z):
    output=[]
    for D in range(2,bound(z)+1,8):
        s=D*(200*z*z+36+11*D)-16
        C=isqrt(s)
        if C*C==s:
            output.append((D,C))
    return output

for z,D,C,want in [(4,58,474,(99,348)),(12,10,538,(624,3163))]:
    assert (D,C) in square_candidates(z)
    hits=[(pi,pair) for sign in (1,-1) for pi,pair in reconstruct(z,D,sign*C)]
    assert all(tuple(sorted(map(abs,pair)))==want for _,pair in hits)
    print("orientation controls",z,D,C,want,"both C signs and all gcd associates")

assert 8745%9==6 and square_candidates(2)==[]
print("Z=2 checked candidates",len(range(2,bound(2)+1,8)),"B",bound(2))

for z in range(0,34,2):
    t=500*z**4+180*z*z+25
    squares={k*k for k in range(isqrt(t)+1)}
    direct=any(t-a in squares for a in squares)
    test=square_candidates(z)
    assert bool(test)==direct,(z,test)
    for D,C in test:
        reconstruct(z,D,C)
print("direct sum-of-squares enumeration matches complete bounded D test for 17 even heights 0..32")

# Finite residue class checks for the parity elimination.  For C^2+16 its
# possible valuations are 0,2,4,5, so modulus 64 detects every exact valuation.
assert {((n&-n).bit_length()-1) for n in (C*C+16 for C in range(64))}=={0,2,4,5}
for z in range(0,64,2):
    for D in range(64):
        # For an actual square, no odd 3 mod 4 prime divides D, hence odd part 1 mod 4.
        if D and (D//(D&-D))%4!=1:
            continue
        s=(D*(200*z*z+36+11*D)-16)%128
        if s in {C*C%128 for C in range(128)}:
            assert D%8==2
print("2-adic residue control: surviving v2(D)=1 under the odd-support condition")
