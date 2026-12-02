"""Exact normalized boundaries and signed rational-center controls for Wave 307."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from subprocess import check_output

K = 22610
B, C = 3**92378, 3**K
A, S = (B-C)//2, (B+C)//2
Q = 169*A*S
V = isqrt(2*B*B+25)
rmax = isqrt(169*(V*V-B*B))
W = 16*C*C*13**3
m = 6*C
left = 5*rmax//8+173
right = left + 2**18*m-1
assert 0 < left < right < rmax
assert V*V <= 2*B*B+25 < (V+1)**2
assert rmax*rmax <= 169*(V*V-B*B) < (rmax+1)**2
assert A%(13**2) == 13*(A//13%13) != 0 and S%13
assert A%32 == 16 and S%2 == 1
assert gcd(A,S)==C and (A//C)%3 and (S//C)%3
assert Q%W == 0 and W%(13**3*m)==0


def side(z,t,q):
    return z*z-t*z-q


def span(q,L,U,stride):
    # Positive-root monotonicity applied at the stride itself.
    i=(L+isqrt(L*L+4*q))//(2*stride)
    j=(U+isqrt(U*U+4*q))//(2*stride)
    assert side(i*stride,L,q)<=0<side((i+1)*stride,L,q)
    assert side(j*stride,U,q)<=0<side((j+1)*stride,U,q)
    i += side(i*stride,L,q)<0
    assert side((i-1)*stride,L,q)<0<=side(i*stride,L,q)
    assert side(j*stride,U,q)<=0<side((j+1)*stride,U,q)
    return i,j


def v3_distribution_check():
    # A and S each have K ternary factors. After the trace head has left
    # exactly one unit, one of the two limb sums is strictly above K.
    for k in range(2,20):
        for va in range(k+1):
            for vd in range(k+1):
                valuations=(va,vd,k-va,k-vd)
                units=valuations.count(0)
                if units%3==1:
                    assert units==1
                    assert va+vd != k
                    assert max(va+vd,2*k-va-vd)>=k+1


def stock_controls():
    branches=[]
    for sign,x,expected in ((-1,False,200540),(-1,True,28),
                            (1,False,61604),(1,True,92)):
        L,U = (left,right) if (1 if x else -1)*sign == 1 else (-right,-left)
        stride = m*(13**3 if x else 1)
        low,high=span(Q,L,U,stride)
        assert high-low+1==expected
        branches.append((low,high,stride))
    assert sum(u-l+1 for l,u,_ in branches)==262264

    # Here every endpoint of the toy's signed interval is an actual
    # product pair and lands on the tested stride. Narrowing either end
    # by one removes that exact pair while leaving the other endpoint.
    assert span(144,10,18,2)==(9,12)
    assert span(144,11,18,2)==(10,12)
    assert span(144,10,17,2)==(9,11)
    assert span(144,-18,-10,2)==(3,4)
    assert span(144,-17,-10,2)==(4,4)
    assert span(144,-18,-11,2)==(3,3)
    assert {(2*j,144//(2*j)) for j in range(9,13) if 144%(2*j)==0}=={(18,8),(24,6)}
    assert {(2*j,144//(2*j)) for j in (3,4) if 144%(2*j)==0}=={(6,24),(8,18)}

    # At equality in the residual size test there can be a genuine divisor.
    q,w,t,j=24,4,4,6
    g=gcd(q//w,j)
    assert j==(w//t)*g and q%(t*j)==0
    assert gcd(15,prod(range(6,11)))==15 and all(15%j for j in range(6,11))
    print("normalized counts", [u-l+1 for l,u,_ in branches], "and exact toy endpoint equality")
    return branches


def center_controls():
    n,remainder=divmod(39*B,4)
    assert remainder==3
    assert 13*C*C<2*B
    u,v=2,1
    rad=3**46189
    # Independently solve the strict integer inequality for the largest
    # integral radius passing the lemma's second sufficient condition.
    rad_star=isqrt((13*B-338*C*C-1)//8)-1
    assert rad_star>rad
    assert 8*(rad_star+1)**2+338*C*C < 13*B <= 8*(rad_star+2)**2+338*C*C
    for w in (rad,rad_star):
        positive=(n-w+1,n+w)
        assert right<positive[0]<=positive[1]<rmax
        assert positive[1]-positive[0]+1==2*w
        for sign in (1,-1):
            uu,vv=(u,v) if sign>0 else (v,u)
            center=F(13*B*(uu*uu-vv*vv),2*uu*vv)
            low,high=positive if sign>0 else (-positive[1],-positive[0])
            assert low-1 < center-w <= low <= high <= center+w < high+1
            pairs=[(F(13*uu*z,vv),F(13*vv*(B-z),uu)) for z in (A,S)]
            assert all(x*y==Q for x,y in pairs)
            integer=[(int(x),int(y)) for x,y in pairs if x.denominator==y.denominator==1]
            assert integer==([(26*S,13*A//2)] if sign>0 else [(13*A//2,26*S)])
            x,y=integer[0]
            assert low<=x-y<=high
            assert {x%13**3==0,y%13**3==0}=={False}
    assert F(2*rad,right-left+1)==F(3**23578,2**18)
    print("both signs, 2*3**46189 integer magnitudes; one actual non-oriented pair each")
    print("largest integer radius passing the second sufficient inequality checked at r and r+1")


def direct(path, branches):
    r=Q//W
    chunks=[(first,min(8192,high-first+1))
            for low,high,_ in branches for first in range(low,high+1,8192)]
    def local(chunk):
        first,length=chunk
        data=f"{r:x}\n{first:x} {length}\n"
        ghex,size=check_output([str(path)],input=data,text=True).split()
        assert int(size)==length
        return int(ghex,16)
    # gcd with the full modulus may be taken after replacing each chunk
    # product by its gcd with that modulus, by the valuation formula.
    with ThreadPoolExecutor(max_workers=8) as pool:
        g=gcd(r,prod(pool.map(local,chunks)))
    count=sum(n for _,n in chunks)
    assert count==262264 and g.bit_length()==882 and r%g==0
    ghex=f"{g:x}"
    for l,u,t in branches:
        assert l>(W//t)*g
    digest=sha256(ghex.encode()).hexdigest()
    assert digest=="8812c745369e290c20f91b73a2a681fb8aca2967abd9fd16ddd210fa54dd3f5e"
    print("direct modular product:",count,g.bit_length(),digest)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--direct",type=Path)
    args=parser.parse_args()
    v3_distribution_check()
    branches=stock_controls()
    center_controls()
    if args.direct:
        direct(args.direct.resolve(),branches)
