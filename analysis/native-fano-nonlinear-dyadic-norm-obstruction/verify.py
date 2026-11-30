from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (3,7,11,19,23,31)
S = (
    (89,149,157,257,101,113,0,61,173,109,233,229,197,277),
    (293,269,313,349,281,337,0,181,389,401,317,373,461,509),
)
Q = [p for row in S for p in row if p]
V = 2*prod(p*p for p in P+tuple(Q)+(43,))*prod(I)
K = (
    0x462f1ed977cedde5c182ca245cf09ddc99c891c2c998fbb3cbca4bd9547ad0ebe08eb10694a23f867510e85690d711fa509135560e805e5ac806edd420b614aa2632ee326a93e177b04b789,
    0x9f49c1c0653edeb005135bc1ed93df481484341f9cb1554df0fdc7bd7c9476a99a783c8cf92d8c6ba063c10487ef64dada0a90608a5ce9a08a1cc7c6817ef1bc019d22ef462a2d5b58611b,
)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def v2(n):
    n = abs(n)
    return (n & -n).bit_length()-1

assert len(set(Q))==26 and all(prime(p) and p%4==1 for p in P+tuple(Q))
assert set(Q).isdisjoint(P+I+(43,))
assert V.bit_length()==603 and all(0<x<V and x%2 for x in K)

M,N = 46189,3315
assert all(c//4%2 and M>3*(c//4) for j,c in enumerate(C,1) if j!=4)
b = 3**M
A = [3**(c//2) for c in C]
D = [(b*b+s*a)//2 for a in A for s in (-1,1)]
ks = [r+V*3**(2*N) for r in K]

for t,(r,k) in enumerate(zip(K,ks)):
    assert 20*k<b and k%2 and k%3
    U = b*b+2*k*k
    n,H = 25+U*U,25+b**4
    assert H<n<2*H and n-H==(2*k*b)**2+(2*k*k)**2
    assert U%16==11 and U%3==2
    for i,p in enumerate(P,1):
        for j,a in enumerate(A,1):
            v = (U*U-a*a)%(p*p)
            assert v and (v%p==0)==bool((i&j).bit_count()%2)
    assert all((k*k+d)%p for p in I for d in D)
    for sign in (-1,1):
        coeff = {0:2*r*r, 2*N:4*r*V+sign, 4*N:2*V*V, 2*M:1}
        weights = {i:2*N*(v2(v)-1)+i for i,v in coeff.items()}
        assert all(v>=0 for v in weights.values())
        assert {i for i,v in weights.items() if v==0}=={0,2*N}
    print(t,k.bit_length(),k%2**32)

for t,row in enumerate(S):
    for i,p in enumerate(row):
        if p:
            for u,k in enumerate(ks):
                for j,d in enumerate(D):
                    v = (k*k+d)%(p*p)
                    assert (v%p==0)==(t==u and i==j)
                    if t==u and i==j:
                        assert v

U = b*b+2*ks[0]**2
assert (U*U-A[2]**2)%43**2==38*43
assert all((ks[1]**2+d)%43 for d in D)

# Isolated double-norm control for K(Z)=2Z^2-17 at Z=3.
b,a,k = 3**5,3**2,2*3**2-17
U = b*b+2*k*k
n,H = 25+U*U,25+b**4
assert H<n<2*H and U%16==11 and U%3==2
assert (U-a)//2==60**2+161**2
assert (U+a)//2==17**2+171**2
assert n-(25+a*a)==53022**2+25994**2
assert n-H==486**2+2**2
print("PASS: native nonlinear packet; isolated double-norm control")
