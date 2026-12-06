from math import gcd, lcm, prod

m = 34884
T = 3**m

def F(x, sign):
    return 185*(x*x+1) + sign*306*x

N1, r1 = divmod(F(T, 1), 26**2*17)
N2, r2 = divmod(F(T,-1), 8**2*17)
C1, r3 = divmod(N1, 2956614893)
C2, r4 = divmod(N2, 353*1093*3557)
assert r1 == r2 == r3 == r4 == 0
Cs = (C1, C2)
assert gcd(C1, C2) == 1
assert all(gcd(C, 2*3*5*13*17*37) == 1 for C in (*Cs, N1, N2))

def gap_witness(r, sign):
    x = 3**r
    return (x-sign)*(153**2*(x-sign)**2 + 104**2*(x+sign)**2)

def anchors(C, sigma, r, sign):
    t = T % C
    x = pow(3, r, C)
    a = gcd(C, F(x*t % C, sign*sigma))
    b = gcd(C, F(x*pow(t,-1,C) % C, sign*sigma))
    return lcm(a, b)

def order_support(C, r):
    return lcm(*(gcd(C, pow(3, 2*abs(r+u*2*m), C)-1)
                 for u in (-1,0,1)))

families = (
    tuple(range(4,109,4)),
    tuple(r for r in range(4,m+1,4) if m%r==0),
)
for rs, expected in zip(families, ((27,15193),(16,548246))):
    witness = prod(gap_witness(r,1)*gap_witness(r,-1) for r in rs)
    assert (len(rs),witness.bit_length()) == expected
    assert [gcd(C,witness) for C in Cs] == [1,1]
    for C,sigma in zip(Cs,(1,-1)):
        for r in rs:
            assert order_support(C,r)==1
            assert all(anchors(C,sigma,r,s)==gcd(C,gap_witness(r,s))==1
                       for s in (-1,1))
    print("gap family",len(rs),witness.bit_length(),
          [gcd(C,witness) for C in Cs])

q = 1093
assert N2%q==0 and C2%q
assert F(pow(3,m,q),-1)%q==F(pow(3,m+8,q),-1)%q==0
assert gcd(N2,gap_witness(8,1))==anchors(N2,-1,8,1)==q
assert anchors(N2,-1,8,-1)==1
assert pow(3,8,q)!=1 and pow(3,2*m+8,q)==1
print("native positive gap control",q,8)

assert all(gcd(C,pow(T,4,C)-1)==1 for C in Cs)
print("Distinct actual prime-power trace ratios independently verified.")
