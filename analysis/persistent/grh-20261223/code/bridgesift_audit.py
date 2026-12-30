"""Here: TMPDIR="$PWD/.work" bash code/bridgesift_audit.sh"""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, gcd, isqrt
from pathlib import Path
import sys

A = 1 << 96
S = 1 << 50
B = 1 << 60
primes = [p for p in range(3,252,2) if all(p%r for r in range(2,isqrt(p)+1))]


def small(h):
    """Direct powers, no geometric fixed point. E is a mass histogram."""
    r = 105 if h<100 else 3
    m = r*h
    e = [[0]*m for _ in range(5)]
    e[0][1] = A
    d = [[0]*m for _ in range(5)]
    d[0] = [A*int(a%3==0 and gcd(2*a+1,r)==1 and (2*a+1)%h==0) for a in range(m)]
    etot,dtot,derr = F(A),F(A),0
    for p in primes:
        w = F(4,3) if p<=31 else F(2)
        e0,d0 = e,d
        e,d = [x[:] for x in e0],[x[:] for x in d0]
        b = p.bit_length()
        power,j = 1,0
        while power < 1<<120:
            power *= p
            j += 1
            z = w/power
            y = z if p>241 else z*(1-(w if j==1 else F(1))/p)
            yn,yd = y.numerator,y.denominator
            zn,zd = z.numerator,z.denominator
            dest = [a*power%m for a in range(m)]
            for i in range(5):
                inp,out = e0[i],e[min(4,i+j*b)]
                for a,x in enumerate(inp):
                    if x: out[dest[a]] += x*yn//yd
                inp,out = d0[max(0,i-j*b)],d[i]
                if r%p:
                    for a,t in enumerate(dest):
                        out[a] += inp[t]*zn//zd
                else:
                    for a,t in enumerate(dest):
                        out[a] += (inp[t]*zn//zd if a%p else inp[t]//power)
        derr = ceil(derr*(1+w/(p-1)) + dtot*w/(power*(p-1))) + j
        dtot *= 1+w/(p-1)
        etot *= 1+w/(p-1) if p>241 else 1+w*(1-w/p)/p+w/(p*p)
    eerr = ceil(etot)-sum(map(sum,e))
    assert 0<=eerr<A>>48 and 0<=derr<A>>48
    return e,d,eerr,derr


def check_direct(path):
    out = defaultdict(dict)
    fees = {}
    for line in path.read_text().splitlines()[1:]:
        items = line.split(",")
        if items[0]=="grid":
            k,p,i,a,y,z = map(int,items[1:])
            assert p==251 and (i,a) not in out[k]
            out[k][i,a]=(y,z)
        elif items[0]=="pay":
            k,p,z = map(int,items[1:])
            assert p==251
            fees[k]=z
    assert set(out)==set(fees)=={0,-11,11,143}
    cases = {h:small(h) for h in (1,11,143)}
    count=strong=0
    for k,grid in out.items():
        h=abs(k) or 1
        m=h*(105 if h<100 else 3)
        e,d,eerr,derr=cases[h]
        ev=[0]*m
        assert len(grid)==m*5
        charge=0
        for i in range(4,-1,-1):
            for a in range(m):
                ev[a]+=e[i][a]
                for num,z,err in zip(grid[i,a],(ev[a],d[i][a]),(eerr,derr)):
                    if k>=0:
                        assert A*num>=z*S
                        strong+=A*num>=(z+err)*S
                    else:
                        assert A*num<=(z+err)*S
                        strong+=A*num<=z*S
                    count+=1
                u=(251*a)%m
                v=d[4-i][u]
                if k>=0:
                    t=v if k!=143 else max(cases[1][1][4-i][u%3::3])
                    charge+=e[i][a]*v*t
                else:
                    charge+=(e[i][a]+eerr)*(v+derr)*(cases[1][1][4-i][u%105]+cases[1][3])
        lhs=fees[k]*A**3*251**2
        rhs=charge<<132
        assert lhs>=rhs if k>=0 else lhs<=rhs
    print("q=251 direct-power grid values",count,"separated",strong,"charges",len(fees))


def apply(a,perms,weights,b,hist,up):
    n=len(a[0])
    z=[[0]*n for _ in range(8)]
    for perm,w in zip(perms,weights):
        for i in range(8):
            if hist:
                src,dst=a[i],z[min(7,i+b)]
                for j,t in enumerate(perm):
                    dst[t]+=src[j]*w
            else:
                src,dst=a[max(i-b,0)],z[i]
                for j,t in enumerate(perm):
                    dst[j]+=src[t]*w
    return [[(x+(B-1)*up)//B for x in row] for row in z]


def extend(a,perms,weights,b,hist,up):
    z=[r[:] for r in a]
    # Ten successive positive powers, with a geometric enclosure of the remainder.
    for _ in range(10):
        a=apply(a,perms,weights,b,hist,up)
        z=[[u+v for u,v in zip(x,y)] for x,y in zip(z,a)]
    if up:
        d=B-8*sum(weights)
        assert d>0
        rem=apply(a,perms,weights,b,hist,up)
        radius=(B*max(map(max,rem))+d-1)//d
        z=[[v+radius for v in row] for row in z]
    return z


def check_groups(path):
    cases=tests=0
    seen=set()
    for line in path.read_text().splitlines():
        H,g,band,s,c,w,k,td,dd,tc=map(int,line.split())
        seen.add((H,g,band))
        ids=[a for a in range(H) if gcd(a,H)==g]
        ix={a:j for j,a in enumerate(ids)}
        n=len(ids)
        if band==1:
            current=(H,g)
            e=[[A*(1+(17*a+31*i+3*i*a)%9)//1024 for a in ids] for i in range(8)]
            t=[[A*((9-i)*8+(5*a+3*i)%7)//1024 for a in ids] for i in range(8)]
            d=[[A*((9-i)*3+(5*a+7*i)%11)//1024 for a in ids] for i in range(8)]
            e1,t1,d1=e,t,d
            ps,b=(257,263,269,271),3
        else:
            assert current==(H,g) and band==2
            ps,b=(277,281,283,293,307,311),4
        perm=[[ix[a*p%H] for a in ids] for p in ps]
        aweights=[(2*B+p-1)//p for p in ps]
        qweights=[(B+p*p-1)//(p*p) for p in ps]
        assert (s,w)==(sum(aweights),sum(qweights))
        for alpha,norm in [(aweights,c),(qweights,k)]:
            for r in (3,7,11,29,53):
                vec=[(r*a*a+3*a+5)%(r+4) for a in ids]
                v=sum(vec)
                vec=[x*n-v for x in vec]
                im=[sum(y*vec[u[j]] for y,u in zip(alpha,perm)) for j in range(n)]
                assert sum(x*x for x in im)<=norm**2*sum(x*x for x in vec)
                tests+=1
        e=extend(e,perm,aweights,b,True,False)
        e1=extend(e1,perm,aweights,b,True,True)
        t=extend(t,perm,aweights,b,False,False)
        t1=extend(t1,perm,aweights,b,False,True)
        d=extend(d,perm,aweights,b,False,False)
        d1=extend(d1,perm,aweights,b,False,True)
        down=up=sq=0
        for j in range(8):
            i=max(0,7-b-j)
            for v,q in zip(perm,qweights):
                for a,r in enumerate(v):
                    down+=q*e[j][a]*t[i][r]*d[i][r]
                    up+=q*e1[j][a]*t1[i][r]*d1[i][r]
                    sq+=q*e1[j][a]*d1[i][r]**2
        assert td*A**3 <= down<<40
        assert dd*A**3 >= sq<<40
        assert tc*A**3 >= up<<40
        cases+=3
    assert seen=={(h,g,z) for h in (105,429,1155,2415) for g in (1,3) for z in (1,2)}
    print("groups",len(seen),"centered vector tests",tests,"charges with direct enclosures",cases)


if __name__=="__main__":
    check_direct(Path(sys.argv[1]))
    check_groups(Path(sys.argv[2]))
