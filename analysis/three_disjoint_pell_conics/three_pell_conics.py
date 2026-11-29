from fractions import Fraction as Q
from math import gcd, isqrt

data = [
(118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850,197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600,(4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7),[[3,0,0],[3,1,5],[7,1,19],[7,2,8],[7,0,0],[11,0,0],[23,6,130],[11,4,34],[19,0,0],[19,8,168],[23,3,79],[31,1,146]]),
(283147915208783913236400531474457588128529936953929269351488666390967079203052349500519187453370710935820,1333445544318481793394803501714070948039347297585701716695079617165268756499115728774684803977458609694076000,(4259,79,83,107,23,67,431,179,139,263,59,3,347,479,43,19,3,11,7,3,47,131,23,503,467,3,283,227,3,311,491,251,587,367,3,547,383,3,7,79,31,823),[[3,0,0],[7,2,43],[7,0,0],[11,0,0],[11,4,67],[19,0,0],[19,4,281],[11,3,75],[23,3,217],[23,6,329],[31,0,0],[31,3,619],[31,4,85],[31,11,180],[47,6,1620],[139,20,19142]]),
(3772054762535005302096766658925657207587416184600576749080302816210960448420307386844249636181896558788354163034620308750,16741633889830410078983676684251643189076727164479826444377326788360847817482780617302976202126504299270573742656239196886400,(4259,67,127,59,163,479,7,179,43,283,7,3,31,139,7,19,3,11,47,3,1019,619,1327,79,439,3,547,907,3,719,1399,1307,839,1319,3,7,491,3,11,1619,2383,7),[[3,0,0],[3,1,2],[7,3,43],[7,0,0],[11,0,0],[23,1,359],[23,2,113],[19,0,0],[19,1,186],[23,3,256],[23,5,360],[179,8037,4976]])
]

common = (0,5,17,18,26,29)
dyadic = (24,27,28,30,31,38,39,43,44)
extras = ((1,8),(1,4,8,16),(1,4,8,9))
forms = {(1,x) for x in (*dyadic,32,34,36,37,40,41,42)} | {(2,x) for x in range(-31,90,4)}
assert len(forms)==47
assert all((x//(x&-x))%4==3 and 4*(x&-x)<=64 for x in dyadic)

def t(z):
    return 500*z**4+180*z*z

def mul(A,B,m):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%m for i in range(2) for j in range(2))

def power(d,u,v,e,m):
    A=(1,0,0,1)
    B=(u,d*v,v,u)
    while e:
        if e%2:
            A=mul(A,B,m)
        B=mul(B,B,m)
        e//=2
    assert A[0]==A[3] and A[1]==d*A[2]%m
    return A[0],A[2]

def prime(p):
    return p>1 and all(p%j for j in range(2,isqrt(p)+1))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

for z in range(5):
    x,y=20*z*z,10*z*z
    co=((x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),(x+3,y+3),(x+5,y-1),(x+2,y+5))
    assert all(dot(v,v)==t(z)+o for o,v in zip(common,co))

params=((4,5,9,4,1,5,(4,8),(-4,2)), (9,3,2,1,3,10,(-3,-6),(-12,6)), (16,5,9,4,4,5,(4,8),(16,-8)))
miss_by_offset={}
for i,((R,M,primes,panel),(o,d,u,v,l,h,nums_w,nums_v)) in enumerate(zip(data,params)):
    assert 0<R<M and u>1 and v>0 and u*u-d*v*v==1
    for e in (R,M):
        assert power(d,u,v,e,20*h)==(1,0)
    leading=(10,20)
    w=tuple(Q(q,5) for q in nums_w)
    zcoef=tuple(Q(q,5) for q in nums_v)
    assert dot(leading,leading)==500 and dot(leading,zcoef)==dot(w,zcoef)==0
    assert 2*dot(leading,w)+Q(d*h*h,l*l)*dot(zcoef,zcoef)==180
    assert dot(w,w)+dot(zcoef,zcoef)==o
    assert all((a+b)%5==0 for a,b in zip(nums_w,nums_v))
    ordered=[(2,73)]+[(1,x) for x in extras[i]]+[(1,x) for x in (32,34,36,37,40,41,42)]
    ordered += [(2,x) for x in range(-31,90,4) if x!=73]
    assert len(set(ordered))==len(ordered)==len(primes)
    assert set(ordered)==(forms-{(1,x) for x in dyadic})|{(1,x) for x in extras[i]}
    for (c,x),p in zip(ordered,primes):
        assert prime(p) and p%4==3 and gcd(h,p)==1
        q=p*p
        assert power(d,u,v,M,q)==(1,0)
        _,W=power(d,u,v,R,q)
        res=(c*t(l*W*pow(h,-1,q)%q)+x)%q
        assert res and res%p==0
        if (c,x)==(2,73):
            assert p==4259 and res==p*4017
    excluded=set()
    for p,A,expected in panel:
        assert prime(p) and p%4==3
        q=p*p
        div=h*(1-d*A*A)
        assert gcd(div,p)==1
        T=t(2*l*A*pow(div,-1,q)%q)%q
        assert T==expected
        excluded|={x for x in range(45) if (T+x)%p==0 and (T+x)%q}
    assert set(range(45))-excluded==set(common)|{o}
    miss_by_offset[o]=set(extras[i])
    print(o, 'uniform shifts', sorted(set(common)|{o}), 'odd rows',len(ordered), 'local panels',len(panel))
for a,A in miss_by_offset.items():
    assert {1,8}<=A
    for b,B in miss_by_offset.items():
        if a!=b:
            assert a in B or b in A
print('PASS three distinct CRT progressions, exact e=73 and rational-function range')
