"""Exact independent all-nonzero gap-24 period and native controls."""
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod


P, Q = 17, 29
D = P*Q
X, H, TURN = P**384, P**256, P**128
DIVS = (1,P,Q,D)


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def real_sweep():
    # Aggregate with integer polynomial reduction in Q[z]/Phi_5(z).
    # The actual integral of a nonzero term is this vector times
    # 1/(2*pi*i). Lengths here count fifths of a projected period.
    def integrated(ks, left, length, direction):
        end=left+direction*length
        c=[F() for _ in range(5)]
        for k in ks:
            c[k*end%5]+=F(direction,k)
            c[k*left%5]-=F(direction,k)
        return tuple(x-c[4] for x in c[:4])
    zero=(0,)*4
    # Clip [3/(2M),17/(2M)) in absolute frequency and use both open signs.
    for freq_sign in (-1,1):
        mags=range(ceil(F(3,2)),ceil(F(17,2)))
        ks=tuple(freq_sign*k for k in mags)
        assert len(ks)==7 and 0 not in ks
        for disk_sign in (-1,1):
            plain=integrated(ks,2,3,disk_sign)
            assert plain!=zero
            assert integrated(ks,2,55,disk_sign)==zero
            assert integrated(ks,2,58,disk_sign)==plain
            # If k=0 were added, its normalized integral would differ
            # by exactly eleven between the two swept segments.
            assert F(58,5)-F(3,5)==11
    print("Independent Phi_5 control: 11 periods cancel for both signs; a zero numerator contributes 11")


def construct(phase, j_target):
    # Primitive top is (s,2). The bottom seed (s-3,2) has determinant 6.
    j216=72 if phase==73 else 18
    jclass=crt(crt(j216,216,1,P),216*P,8,Q)
    j=j_target+(jclass-j_target)%(216*D)
    # At p=17 lift s to exact depth 2; s=1 mod 216 and mod 29.
    k=216*Q
    sclass=crt(1,k,P**2,P**3)
    slimit=(2*isqrt(X))//(3*(j+1))
    s=slimit-(slimit-sclass)%(k*P**3)
    assert s>0 and s%2==1 and s%P**3==P**2 and s%Q==1
    t=2
    A=s*s+4
    x=1-F(3*s,A)
    a0=A+F(36,A)-12
    def bottom(i):
        return s-3+s*i,2+2*i
    def m(i):
        c,b=bottom(i)
        return A+c*c+b*b-12
    def gate(i,r):
        value=m(i)%r
        return value*(value+24)%r==0
    c,b=bottom(j)
    n=m(j)
    assert j%2==c%2==b%2==0 and gcd(s,t)==1 and s*b-t*c==6
    assert (s-b)**2+(t+c)**2==n and (s+b)**2+(t-c)**2==n+24
    assert n%216==phase and n%P==0 and (n+24)%Q==0
    assert a0+A*(x+j)**2==n
    # The active tops here are much smaller than the natural-frequency norm.
    assert A*A<X
    return s,A,x,a0,j,bottom,m,gate


def projection(s, bottom, m, gate, j, phase, r):
    M=108*r
    omitted=D//r
    mu=1 if omitted in (1,D) else -1
    def mobius(l):
        return 1 if l in (1,D) else -1
    for sign in (-1,1):
        k=sign*omitted
        assert F(k,108*D)==F(sign,M)
        assert gcd(k,D)==omitted
        assert sum(mobius(l) for l in DIVS if k%l==0)==int(r==D)
    c,b=bottom(j)
    d=gcd(s,r)
    e=r//d
    zstar,t0=c%e,b%d
    res=pow(e,-1,d*s)*((s*t0-6)*pow(2,-1,d*s)-zstar)%(d*s)
    assert ((c-zstar)//e-res)%(d*s)==0
    lifts=[j+M*i for i in range(omitted)]
    assert all(m(i)%216==phase and gate(i,r) for i in lifts)
    actual=sum(gate(i,D) for i in lifts)
    direct=prod(sum(gate(i,p) for i in range(p)) for p in (P,Q) if omitted%p==0)
    assert F(mu*actual,108*D)==F(mu*direct,omitted*M) and actual>0


def check_native(phase,r):
    M=108*r
    s,A,x,a0,j,bottom,m,gate=construct(phase,4*M*TURN)
    F0=x+j-F(9*M,4)
    S=A*F0
    Z=a0+A*F0**2
    assert X<3*Z<X*3 and a0<=Z-H and 2*A<Z+12
    assert A*(F0+4*M)**2<Z+H-a0<A*(F0+5*M)**2
    assert (A*x*x+(2*x*j+j*j)*A)==m(j)-a0
    assert Z<m(j)<=Z+H
    nearest=j-2*M
    assert x+nearest-F0==F(M,4) and abs(m(nearest)-Z)<=H
    # G>6 follows from log X>768>3^6 with e<3. Thus this certifies
    # that the first two projected harmonics are on the common plateau.
    assert 24*S*M>2*H
    projection(s,bottom,m,gate,nearest,phase,r)
    for start,expect in ((m(j)-H,1),(m(j),0)):
        assert X<=3*start and start<=X and a0<=start-H
        norm=A*(x+j)**2
        assert int(norm<=start+H-a0)-int(norm<=start-a0)==expect
    return nearest-j


def check_far(phase):
    r,M=D,108*D
    s,A,x,a0,j,bottom,m,gate=construct(phase,M*TURN//64)
    F0=x+j+F(M,3)
    S=A*F0
    Z=a0+A*F0**2
    assert X<3*Z<X*3 and a0<=Z-H and 2*A<Z+12
    assert 24*S*M>H
    assert Z+H-a0<A*(F0+F(M,24))**2  # Delta < M/24.
    assert abs(F0-x-j)==F(M,3)>1 and abs(m(j)-Z)>4*H
    c,b=bottom(j)
    for i in range(1,P):
        other=j+108*Q*i
        bad=other+M*floor((F0-x-other)/M+F(1,2))
        if gate(bad,P) or abs(x+bad-F0)<F(M,12):
            continue
        cb,bb=bottom(bad)
        assert m(bad)%216==phase and gate(bad,Q) and not gate(bad,D)
        assert cb%Q==c%Q and (cb-c)%s==0 and (cb-c)%(P*s)!=0
        assert bb%P != b%P and abs(F0-x-bad)<=F(M,2)
        assert bb*s-cb*2==6
        print("Phase",phase,"native coarse false mark",bad-j,
              "actual residues", (m(j)%P,m(j)%Q),
              "false residues",(m(bad)%P,m(bad)%Q),
              "companion digits", (b%P,bb%P))
        return
    raise AssertionError("no adverse shared-pivot mark")


if __name__=="__main__":
    real_sweep()
    for phase in (73,181):
        shifts=[check_native(phase,r) for r in DIVS]
        assert shifts==[-216*r for r in DIVS]
        print("Phase",phase,"four first projections, 4<Delta/M<5, literal endpoint atoms (1,0)")
        check_far(phase)
    assert F(1,6)-F(1,87)>0 and F(1,4)-F(2,87)==F(79,348)
    assert F(2,3)-F(23,36)-F(2,87)==F(5,1044)
    print("Tiny-top and inherited large-top exponent checks PASS")
