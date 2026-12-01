"""Separate allocation, same-ternary-choice and signed-rank controls."""
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent
K=22610
B,C=3**92378,3**K
A,S=(B-C)//2,(B+C)//2
A13=A//13
P0=3**K
J=A13//P0
M=13*29**2*53**2
Q=169*A*S
E=(20748,45220,13260,184756,15708,20020,12540)
assert gcd(A,S)==P0 and A%169 and S%13
assert gcd(J,13*3*29*53)==1


def masks(p,i):
    mod=p*p
    t=[pow(3,e,mod) for e in E]
    f=[bool((i&j).bit_count()%2) for j in range(1,8)]
    res=[u for u in range(p) if all(((u*u-y)%p==0)==b for y,b in zip(t,f))]
    okay={u+v*p for u in res for v in range(p)
          if all(((u+v*p)**2-y)%mod for y in t)}
    am=[(u*u%mod,pow(u*u,-1,mod)) for u in range(1,mod) if u%p]
    target={26*u%mod for u in okay}
    got=set()
    for w in range(1,mod):
        if w%p==0:
            continue
        l=(169+((S%mod)*pow(w,-1,mod))**2)%mod
        r=(169*w*w+(A%mod)**2)%mod
        if any((l*x+r*y)%mod in target for x,y in am):
            got.add(w)
    return okay,got


row29,r29=masks(29,3)
row53,r53=masks(53,5)
assert len(r29)==29*16 and len(r53)==53*36


def tests(w,h,sigma):
    w,h=w%M,h%M
    oo,rr=[],[]
    for l in ((0,sigma) if sigma<K else (sigma-K,K)):
        alpha=h*pow(3,l,M)%M
        d=w*pow(alpha,-1,M)%M
        s=A13*pow(alpha,-1,M)%M
        t=S*pow(d,-1,M)%M
        if (3*s+2*t)%13==0:
            oo.append(l)
        N=169*((13*alpha)**2+d*d)+s*s+t*t
        if (N*pow(26,-1,29**2)%29**2 in row29
                and N*pow(26,-1,53**2)%53**2 in row53):
            rr.append(l)
    return oo,rr


def v3(n):
    hi=1
    while n%3**hi==0:
        hi*=2
    lo=hi//2
    while hi-lo>1:
        mid=(lo+hi)//2
        if n%3**mid: hi=mid
        else: lo=mid
    return lo


def candidate(limb,z):
    # Exactly one stock gcd, and no division of the cofactor product by z.
    g=gcd(z,J)
    if limb=="X":
        w,h,sigma=z//2197,g,v3(z)
    else:
        w=(A13%M)*(S%M)*pow(z,-1,M)%M
        h=(J//g)%M
        sigma=2*K-v3(z)
    return tests(w,h,sigma)


def main():
    native=run_path(str(ROOT/"sources/2419/verify_axes.py"))
    for row,k,l in zip(native["axes"],(0,K),(19486,21179)):
        a=int(row["a_hex"],16)
        d=row["q"]*3**l*prod(native["phi_at_3"](j) for j in row["J"])
        s,t=A//a,S//d
        X,Y=169*a*d,s*t
        assert candidate("X",X)==candidate("Y",Y)
        o,r=candidate("X",X)
        assert set(o)&set(r)=={k}
        if k==K:
            assert o==[21179,K]
        else:
            assert k==0
    o,r=tests(23214691,13312992,22623)
    assert len(o)==1 and not(set(o)&set(r))
    o,r=tests(5380773,9598166,19486)
    assert o and r and not(set(o)&set(r))
    print("crossed CRT control",o,r)
    print("both native signs recover the original exact allocation from both limbs")

    V=isqrt(2*B*B+25)
    top=isqrt(169*(V*V-B*B))
    m=2*3**(K+1)
    coarse29={n%29 for n in r29}
    coarse53={n%53 for n in r53}
    ledger=[]
    for start,length in ((top//5+3,96*m),(7*top//11+1,49*m)):
        row=[]
        for sign,limb in ((-1,"Y"),(-1,"X"),(1,"Y"),(1,"X")):
            sa,ta=start,start+length-1
            if (sign==-1)!=(limb=="Y"):
                sa,ta=-ta,-sa
            stride=m*(2197 if limb=="X" else 1)
            z=(sa+isqrt(sa*sa+4*Q))//(2*stride)*stride
            while z*(z-sa)<Q:
                z+=stride
            count=0
            while z*(z-ta)<=Q:
                u=z//stride
                if u%13 and u%3**(K-1) and u%8 in (1,3,4,5,7):
                    def good(p,R):
                        r=z%p
                        if not r:
                            return False
                        v=(r*pow(169,-1,p) if limb=="X" else
                           A%p*(S%p)*pow(r,-1,p))
                        return v%p in R
                    if good(29,coarse29) and good(53,coarse53):
                        oo,rr=candidate(limb,z)
                        assert not(set(oo)&set(rr))
                        count+=1
                z+=stride
            row.append(count)
        ledger.append(row)
    assert ledger==[[12,0,7,0],[11,0,2,0]]
    print("independent 23 negative and 9 positive gcd probes; no remaining cofactor divisions")


if __name__=="__main__":
    main()
