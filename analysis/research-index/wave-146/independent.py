from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod


def polynomial(bits):
    return [(bits >> i) & 1 for i in range(bits.bit_length())]


def pack(values):
    return sum((x & 1) << i for i, x in enumerate(values))


def reduce2(a, modulus):
    while a.bit_length() >= modulus.bit_length():
        a ^= modulus << (a.bit_length() - modulus.bit_length())
    return a


def product2(a, b, modulus):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
    return reduce2(out, modulus)


def power2(a, n, modulus):
    out = 1
    while n:
        if n & 1:
            out = product2(out, a, modulus)
        n >>= 1
        a = product2(a, a, modulus)
    return out


def reduce_poly(a, modulus, p):
    a = list(a) + [0] * max(0, len(modulus) - 1 - len(a))
    for i in range(len(a) - 1, len(modulus) - 2, -1):
        k = a[i] % p
        if k:
            for j, v in enumerate(modulus[:-1], i-len(modulus)+1):
                a[j] -= k*v
    return [v % p for v in a[:len(modulus)-1]]


def product_poly(a, b, modulus, p):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i+j] += x*y
    return reduce_poly(out, modulus, p)


def eval_poly(a, x, p):
    v = 0
    for c in reversed(a):
        v = (v*x+c) % p
    return v


def divide2(a, b):
    q = 0
    while a.bit_length() >= b.bit_length():
        shift = a.bit_length()-b.bit_length()
        q ^= 1 << shift
        a ^= b << shift
    return q, a


def deriv(a):
    return [i*v for i, v in enumerate(a) if i]


def genus_checks():
    # Synthetic shift via Horner, without the frozen binomial expansion.
    t = 5**10
    raw = {0:3**540-3**113+7986363, 20:-1, 27:1}
    g = [1]
    for i in range(26,-1,-1):
        next_g = [t*v for v in g]+[0]
        for index,v in enumerate(g):
            next_g[index+1] += v
        next_g[0] += raw.get(i,0)
        g = next_g
    j = [1262378016842056331057095518900,11537212789122740103355209,
         96681450538372321944,73537484158587515568781932781316410294422,
         1112708390335816053880288912559075518,3232120046333129426631037033169,
         5381284837157576560703925766973939987866125002085904]
    f0 = j[0]*g[0]
    p = 256
    rho, = [x for x in range(12,p,32) if not eval_poly(j,x,p)]
    alpha, = [x for x in range(0,p,16) if not eval_poly(j[::-1],x,p)]
    assert eval_poly(deriv(j),rho,2)==eval_poly(deriv(j[::-1]),alpha,2)==1
    assert (-f0//4)%4==3 and ((-f0//4)*pow(rho//4,-1,4))%4==1
    assert eval_poly(g,rho,4)*pow(g[0],-1,4)%4==1
    # Alpha modulo 256 fixes both normalized units modulo 4.
    assert (-alpha)//16%4==1 and (-f0*alpha)//64%4==1
    print("1695 branch residues modulo 256",rho,alpha,"translated unit",3)

    mod2 = pack(g)
    f8, = [f for f in range(257,512,2) if reduce2(mod2,f)==0]
    f19, left = divide2(mod2,f8)
    assert left==0 and f19.bit_length()==20
    for f,d in ((f8,8),(f19,19)):
        assert power2(2,1<<d,f)==2
        for e in ([4] if d==8 else [1]):
            a,b=f,power2(2,1<<e,f)^2
            while b:
                a,b=b,reduce2(a,b)
            assert a==1

    sq_inverse = [power2(1<<i,1<<151,mod2) for i in range(27)]
    def lin(values, tag):
        out = 0
        for i, bit in enumerate(polynomial(tag)):
            if bit:
                out ^= values[i]
        return out

    for n in range(5,11):
        modifier = [0]*(1-n%2)+[-(j[0]//4)*v for v in j]
        inv = power2(pack(modifier),lcm(255,524287)-1,mod2)
        assert product2(inv,pack(modifier),mod2)==1
        good = []
        for q in range(1,1<<(n+1)):
            a = product_poly(polynomial(q),modifier,g,4)
            r = polynomial(lin(sq_inverse,pack(a)))
            s = product_poly(r,r,g,4)
            assert all((x-y)%2==0 for x,y in zip(s,a))
            high = product2(pack([(x-y)//2 for x,y in zip(s,a)]),inv,mod2)
            if high.bit_length()>n+1 or high&1:
                continue
            row = [((q>>i)&1)+2*((high>>i)&1) for i in range(n+1)]
            m = (q & -q).bit_length()-1
            assert m and row[:m]==[0]*m and (m+n)%2==0
            assert reduce2(q,f8)
            good.append(''.join(map(str,row)))
        assert len(good)==(1,1,3,3,7,7)[n-5]
        print("1695 translated degree, near ratio 3",n+6,sorted(good))

    def trace(x,f,d):
        out=0
        for _ in range(d):
            out ^= x
            x = product2(x,x,f)
        assert out in (0,1)
        return out

    rows = ("10221020221010221","10222000020220001","11303011031320110","12210003022300011")
    for row in rows:
        a = [0]+[(-f0//4)*int(c) for c in row]
        y = reduce_poly(a,g,8)
        r = polynomial(lin(sq_inverse,pack(y)))
        lift = product_poly(r,r,g,8)
        assert all((x-z)%4==0 for x,z in zip(y,lift))
        delta = pack([(x-z)//4 for x,z in zip(y,lift)])
        forms = []
        for f,d in ((f8,8),(f19,19)):
            v = reduce2(pack(y),f)
            assert v
            inverse = power2(v,(1<<d)-2,f)
            rhs = trace(product2(delta,inverse,f),f,d)
            mask = sum(trace(product2(1<<(i+2),inverse,f),f,d)<<i for i in range(16))
            forms.append((mask,rhs))
        assert forms[0][0] and forms[1][0] and forms[0][0]!=forms[1][0]
        count = sum(all((z&mask).bit_count()%2==rhs for mask,rhs in forms) for z in range(1<<16))
        assert count==16384
        print("1695 independent CRT trace count",row,count,forms)


def gaussian_checks():
    def exact_div(a,b):
        x,y = a
        u,v = b
        norm = u*u+v*v
        real,rem = divmod(u*x+v*y,norm)
        imag,res = divmod(u*y-v*x,norm)
        assert not rem and not res
        return real,imag

    def norm(z):
        return sum(x*x for x in z)

    def multiply(a,b):
        return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

    T,c = 3**34884,3**11305
    b=c*T
    A,B=(b*b-c*c)//2,(b*b+c*c)//2
    assert not A%104 and not B%153
    a1=exact_div((13*(T+1),4*(T-1)),(104,-26))
    a2=exact_div((13*(T-1),4*(T+1)),(32,8))
    xi=multiply(a1,a2)
    assert multiply((0,-3**22608),xi)==(B//153,-A//104)
    N1,N2=norm(a1),norm(a2)
    assert gcd(*xi)==gcd(N1,N2)==1 and (N1*N2)%2
    assert exact_div((13,-4),(2,-1))==(6,1)
    # i=2 modulo (2-i); the leading coefficient and the quotient are units.
    assert (13+4*2)%5 and (6+2)%5
    directions=[(8,-17),(2,33),(34,-49)]
    primes=[norm(q) for q in directions]
    for p,q in zip(primes,directions):
        assert all(p%j for j in range(2,isqrt(p)+1))
        a2=exact_div(a2,q)
        assert N2%p==0 and N2%(p*p)
        i=(-q[0]*pow(q[1],-1,p))%p
        assert (xi[0]+i*xi[1])%p==0 and (xi[0]-i*xi[1])%p
    R=norm((B//153,-A//104))
    lo,hi,K=Fraction(b*b,70000),Fraction(b*b,14000),Fraction(c*c,12000)
    assert 185**2*lo**2<R<185**2*hi**2
    assert min(((185**2*x+R/x)/2)**2 for x in (lo,hi))>2*b**4+25
    assert K*K<lo and K*max(N1,N2)<lo and Fraction(N1*N2,K*K)>hi
    block_norms=[N1,norm(a2),*primes]
    assert prod(block_norms)==N1*N2
    primes_inert=(7,11,19,23,31,101399)
    exponents=(20748,45220,13260,184756,15708,20020,12540)
    out=[]
    for size in range(6):
        for chosen in combinations(range(5),size):
            G=prod(block_norms[j] for j in chosen)
            assert not lo<G<hi and R%G==0
            U,r=divmod(185**2*G+R//G,2)
            assert r==0
            if all((U*U-pow(3,e,p))%p for e in exponents for p in primes_inert):
                out.append((sum(1<<j for j in chosen),U%2**32,U%3,U%64))
    assert sorted(out)==[(3,4020892747,2,11),(21,2181447195,2,27)]
    print("1696 independent norms and 32 masks",primes,sorted(out))


if __name__ == "__main__":
    genus_checks()
    gaussian_checks()

