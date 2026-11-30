from math import isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (3,7,11,19,23,31)
S = (
    (89,149,157,257,101,113,0,61,173,109,233,229,197,277),
    (293,269,313,349,281,337,0,181,389,401,317,373,461,509),
)
Q = tuple(p for row in S for p in row if p)
V = 2*prod(p*p for p in P+Q+(43,))*prod(I)
K = (
    0x462f1ed977cedde5c182ca245cf09ddc99c891c2c998fbb3cbca4bd9547ad0ebe08eb10694a23f867510e85690d711fa509135560e805e5ac806edd420b614aa2632ee326a93e177b04b789,
    0x9f49c1c0653edeb005135bc1ed93df481484341f9cb1554df0fdc7bd7c9476a99a783c8cf92d8c6ba063c10487ef64dada0a90608a5ce9a08a1cc7c6817ef1bc019d22ef462a2d5b58611b,
)

def v2(x):
    x = abs(x)
    return (x & -x).bit_length()-1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

assert len(set(Q))==26 and set(Q).isdisjoint(P+I+(43,))
assert all(prime(p) and p%4==1 for p in P+Q)
assert V.bit_length()==603 and v2(V)==1
assert all(0<x<V and x%2 for x in K)

M = 46189
b = 3**M
A = [3**(c//2) for c in C]
D = [(b*b+s*a)//2 for a in A for s in (-1,1)]
gaps = []
for v in range(1,M.bit_length()):
    r = (3*M-1)//((2*v+5)*2**v)+1
    gaps.append(2**v*(r if r%2 else r+1))
assert min(gaps)==6144

for gap in (512,6144):
    h = M-gap
    nedge = 2*gap
    e = v2(nedge)
    assert h%2 and (3**h-3)%8==0
    ks = [r+V*((3**h-3)//8) for r in K]
    for t,(r,k) in enumerate(zip(K,ks)):
        U = b*b+2*k*k
        n,H = 25+U*U,25+b**4
        assert 20*k<b and H<n<2*H
        assert n-H==(2*k*b)**2+(2*k*k)**2
        assert U%16==11 and U%3==2
        assert v2(8*r-3*V)==v2(V)==1
        for i,p in enumerate(P,1):
            for j,a in enumerate(A,1):
                w = (U*U-a*a)%(p*p)
                assert w and (w%p==0)==bool((i&j).bit_count()%2)
        assert all((k*k+d)%p for p in I for d in D)

        for j,c in enumerate(C,1):
            if j==4:
                continue
            N = c//4
            assert 6*(M-N)>(e+1)*nedge
            assert (3*h>e*nedge)==(gap==512)
            for sign in (-1,1):
                a0 = 8*r-3*V
                coeff = {0:a0*a0, h:2*a0*V, 2*h:V*V,
                         2*N:sign*32, 2*M:32}
                w = {i:nedge*v2(x)-3*i for i,x in coeff.items()}
                assert {i for i,x in w.items()
                        if x==min(w.values())}=={2*h,2*M}
        print(gap,t,k.bit_length(),k%2**32)

    for t,row in enumerate(S):
        for i,p in enumerate(row):
            if p:
                for u,k in enumerate(ks):
                    for j,d in enumerate(D):
                        w = (k*k+d)%(p*p)
                        assert (w%p==0)==(t==u and i==j)
                        if t==u and i==j:
                            assert w
    U = b*b+2*ks[0]**2
    assert (U*U-A[2]**2)%43**2==38*43

# Four-root terminal edge with a true isolated value at Z=3.
M,N,h = 7,1,5
nedge = 2*(M-h)
assert 3*h>2*nedge and 6*(M-N)>3*nedge
b,a,k = 3**M,3**(2*N),5+(3**h-243)//4
U = b*b+2*k*k
n,H = 25+U*U,25+b**4
assert v2(20-243)==0 and H<n<2*H and U%16==11 and U%3==2
assert (U-a)//2==87**2+1544**2
assert (U+a)//2==67**2+1545**2
assert n-(25+a*a)==4759302**2+475726**2
assert n-H==(2*k*b)**2+(2*k*k)**2
print("PASS: marked terminal edges and isolated double norm")
