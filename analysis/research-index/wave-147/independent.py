from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import comb, gcd, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent


def val(n, p):
    if n == 0:
        return 10**9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def at_one(f, m):
    out = [0] * len(f)
    for j, c in enumerate(f):
        for i in range(j+1):
            out[i] = (out[i] + comb(j,i)*c) % m
    return out


def poly_mod(f, g, p):
    f = [x % p for x in f] + [0]*max(0,len(g)-1-len(f))
    for j in range(len(f)-1,len(g)-2,-1):
        u = f[j]*pow(g[-1],-1,p)%p
        for i, c in enumerate(g):
            f[j-len(g)+1+i] = (f[j-len(g)+1+i]-u*c)%p
    return tuple(f[:len(g)-1])


def polys(f,g):
    out = [0]*(len(f)+len(g)-1)
    for k, x in enumerate(out):
        out[k] = sum(f[i]*g[k-i]
                     for i in range(max(0,k-len(g)+1),min(k+1,len(f))))
    return out


def lift_check():
    with redirect_stdout(StringIO()):
        model = run_path(str(ROOT/'sources/1699/check.py'))
    J, G = model['J'], model['G']
    q = [int(x) for x in model['out']]
    xq = at_one(q, 256)
    assert xq[0]%4==2 and all(c%2==0 for c in xq[:12]) and xq[12]%2==1
    f4 = [c%2 for c in xq[12:]]
    assert f4==[1,1,1,1,1]
    for f in ([0,1],[1,1],[1,1,1]):
        assert any(poly_mod(f4,f,2))
    slopes = [Fraction(val(i*c,2))+Fraction(i-1,12)
              for i,c in enumerate(xq) if i]
    assert min(slopes)==1 and slopes.count(1)==1 and slopes[12]==1
    assert J[0]%4==0 and xq[0]%4==2
    xj = at_one(J,256)
    assert xj[0]%4==2 and xj[4]%2==1 and all(c%2==0 for c in xj[:4])
    assert min(Fraction(val(c,2))+Fraction(i,12) for i,c in enumerate(xj))==Fraction(1,3)
    assert min(Fraction(val(c,2))+Fraction(i,4) for i,c in enumerate(xq))==1
    # The unramified degree-four factor is separated from both branch factors modulo 2.
    g2=[sum(G[j]*comb(j,i) for j in range(i,len(G)))%2 for i in range(len(G))]
    g_on_disk=poly_mod(at_one(g2,2),f4,2)
    assert any(g_on_disk) and any(poly_mod(xj,f4,2)) and f4[1]==1
    assert sum(g2)%2==1  # g also misses the d=1 disk.

    # Verify the inverse and final ordinate via a different polynomial reduction.
    def ints(a,m):
        return [u.x.numerator*pow(u.x.denominator,-1,m)%m for u in a]
    m=1<<162
    px, qx = (ints(model[name],m) for name in ('px','qx'))
    sq1,sq2=polys(px,px),polys(qx,qx)
    u=[(a+b)%m for a,b in zip(sq1,sq2)]
    assert val(u[-1],2)==2
    inv=ints(model['qq'],m)
    bezout=polys(qx,inv)
    bezout[0]-=1
    steps=len(bezout)-len(u)+1
    for k in range(steps-1,-1,-1):
        lead=bezout[-1]
        bezout=[x*u[-1]%m for x in bezout[:-1]]
        for i, a in enumerate(u[:-1]):
            bezout[k+i]=(bezout[k+i]-lead*a)%m
    assert steps<=16 and not any(bezout)
    m=1<<110
    u, vv, ff = (ints(model[name],m) for name in ('uu','vv','ff'))
    assert u[-1]==1 and len(u)==17
    vv_squared = polys(vv,vv)
    assert not any(poly_mod([a-b for a,b in zip(ff,vv_squared+[0]*(len(ff)-len(vv_squared)))],u,m))
    assert [v%256 for v in u[::-1]]==q

    ring=[2,2,2,2,1]
    squares={poly_mod(polys(a,a),ring,4) for a in product(range(4),repeat=4)}
    assert len(squares)==16
    for txt,want,passes in (("10221020221010221",(1,1,1,1),False),
                           ("10222000020220001",(2,0,0,2),False),
                           ("12210003022300011",(2,2,0,0),True)):
        x=at_one(list(map(int,txt)),4)
        r=poly_mod([-(v) for v in polys([1,1],x)],ring,4)
        assert r==want and (r in squares)==passes
    assert sum(int(a)*4**j for j,a in enumerate('11303011031320110'))%8==5
    g0=sum(c*5**(10*i) for i,c in enumerate(G))
    g1=sum(i*c*5**(10*(i-1)) for i,c in enumerate(G) if i)
    assert (val(g0,7),g0//49%7,g1%7,val(J[0],7),J[0]//7**16%7)==(2,2,5,16,4)
    m=7**3
    r7,=[r for r in range(0,m,7) if sum(c*(5**10+r)**i for i,c in enumerate(G))%m==0]
    assert r7==49 and {x for x in range(1,7) if (6*x)%7 in (1,2,4)}=={3,5,6}
    assert (Fraction(86,49)-6).numerator%16==0 and (1+86*(r7//49))%7==3
    print("1699: independent inverse pseudo-remainder mod 2^162 (loss <= 32), ordinate mod 2^110, quartic/12 disks, mod-4 vetoes, 7 root", r7)


def repair_check():
    def label(i,j,m):
        return (pow(9,i,m)+pow(25,j,m))%m

    def order(a,p):
        v=1
        for exponent in range(1,p):
            v=v*a%p
            if v==1:
                return exponent
        raise AssertionError(p)

    q=43
    def repair(j,stride):
        if label(0,j,q)!=45%q:
            return 0
        values=[stride*u for u in range(q*q)]
        first=[i for i in values if label(i,j,q*q)==45]
        assert len(first)==q
        passed=[i for i in first if label(i,j,q**3)!=45]
        assert len(passed)==q-1
        return min(passed)

    orders=[(p,order(9,p),order(25,p)) for p in (7,43,431,947)]
    assert orders==[(7,3,3),(43,21,21),(431,43,215),(947,473,473)]
    counter=[]
    for j in (0,27735):
        i=repair(j,735)
        assert i%49==0 and label(i,j,7)!=1
        counter.append(label(i,j,431))
    assert counter==[13,2]
    rows=[]
    for j in (8085*v for v in range(q)):
        i=repair(j,8085)
        assert label(i,j,7)!=1 and label(i,j,q*q)==45 and label(i,j,q**3)!=45
        rows.append((label(i,j,431),label(i,j,947)))
    counts=[Counter(column) for column in zip(*rows)]
    assert [max(c.values()) for c in counts]==[2,1]
    assert sum(a!=66 and b!=508 for a,b in rows)==40
    assert Fraction(7,43)<Fraction(3,16)
    print("1700: ord, propagated labels, and joint mass",orders,counter,"40/43")


def period_check():
    T,c=3**34884,3**11305
    b=c*T
    A,B=(b*b-c*c)//2,(b*b+c*c)//2
    n1,r1=divmod(185*(T*T+1)+306*T,26**2*17)
    n2,r2=divmod(185*(T*T+1)-306*T,8**2*17)
    assert r1==r2==0 and gcd(n1*n2,A*B)==1
    assert lcm(*range(1,890)).bit_length()==1295
    factors=[]
    for p,m in ((1093,7),(353,88),(3557,889)):
        ds=[d for d in range(1,m) if m%d==0]
        assert pow(T,m,p)==1 and all(pow(T,d,p)!=1 for d in ds) and n2%p==0 and n2%(p*p)
        factors.append(p)
    assert gcd(n1,pow(T,78232,n1)-1)==1
    assert gcd(n2,pow(T,78232,n2)-1)==prod(factors)
    # Factor assignments generated by splitting the bounded 3-part carrier and its coprime complement.
    levels=(2,1,1,1,1)
    primes=(17,97,193,577,769)
    P0=prod(p**e for p,e in zip(primes,levels))
    assert 7*P0<3**28 and all(val(B,p)==e for p,e in zip(primes,levels))
    pairs=set()
    menu=[[(1,1)]+[(p**i,1) for i in range(1,e+1)]+[(1,p**i) for i in range(1,e+1)]
          for p,e in zip(primes,levels)]
    for assignment in product(*menu):
        left,right=(prod(v) for v in zip(*assignment))
        for z in range(2,28,4):
            x,y=3**z*left,right
            r,s=abs(x*x-y*y)//2,x*y
            if s<3*r and r<3*s:
                pairs.add((r,s))
    assert len(pairs)==135 and [p for p in pairs if A%p[0]==0]==[(104,153)]
    print("1701: exact gcd, known-clock control 78232 and angle menu",prod(factors),len(pairs))


if __name__=='__main__':
    lift_check()
    repair_check()
    period_check()

