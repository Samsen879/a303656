from math import gcd, isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
M = C[3]//4

def trim(a):
    while a and not a[-1]:
        a.pop()
    return a

def divmod3(a,b):
    a = list(a)
    q = [0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        d = len(a)-len(b)
        t = a[-1]*b[-1]%3
        q[d] = t
        for j,x in enumerate(b):
            a[d+j] = (a[d+j]-t*x)%3
        trim(a)
    return trim(q),a

def gcd3(a,b):
    while b:
        a,b = b,divmod3(a,b)[1]
    return [x*a[-1]%3 for x in a]

neg = {
    (1,1):(7,14), (2,-1):(143,286), (2,1):(7,14),
    (3,-1):(39,78), (3,1):(5,10), (5,-1):(29,58),
    (6,1):(7,14), (7,1):(17,34),
}
pos = {
    (1,-1):(4,12,16,18,92,124), (5,1):(2,4,236,252),
    (6,-1):(16,244,370), (7,-1):(42,76,90,234),
}

def odd(d):
    return d//(d&-d)

def certify(j,sign,neg_test=None,pos_test=None):
    N = C[j-1]//4
    g = gcd(M,N)
    assert g%2 and g%3
    D,J = 2*M//g,2*N//g
    f = [2]+[0]*(D-1)+[1]
    f[J] = sign%3
    assert gcd3(f,trim([i*f[i]%3 for i in range(1,D+1)]))==[1]

    goals = ({neg_test[0]} if neg_test else
             set(pos_test)|{odd(d) for d in pos_test})
    v,vals = [0,1],{}
    for i in range(1,max(goals)+1):
        w = [0]*(3*len(v)-2)
        for j,x in enumerate(v):
            w[3*j] = x
        for k in range(len(w)-1,D-1,-1):
            x = w[k]
            w[k-D] = (w[k-D]+x)%3
            w[k-D+J] = (w[k-D+J]-sign*x)%3
        v = trim(w[:D])
        if i in goals:
            z = v+[0]*max(0,2-len(v))
            z[1] = (z[1]-1)%3
            vals[i] = trim(z)

    if neg_test:
        d,r = neg_test
        assert d%2 and len(gcd3(f,vals[d]))-1==r>0
    else:
        rest = f
        for d in pos_test:
            assert d%2==0 and gcd3(f,vals[odd(d)])==[1]
            rest,r = divmod3(rest,gcd3(rest,vals[d]))
            assert not r
        assert rest==[1]

assert not (set(neg)&set(pos))
assert set(neg)|set(pos)=={(j,s) for j in (1,2,3,5,6,7)
                           for s in (-1,1)}
for key,test in neg.items():
    certify(*key,neg_test=test)
for key,test in pos.items():
    certify(*key,pos_test=test)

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
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

assert len(set(Q))==26 and set(Q).isdisjoint(P+I+(43,))
assert all(prime(p) and p%4==1 for p in P+Q)
assert all(prime(p) and p%4==3 for p in I+(43,))
assert V%12==6 and all(k%3==1 for k in K)

h = M-6144
assert h==40045 and (3**h-3)%8==0
b = 3**M
A = [3**(c//2) for c in C]
D = [(b*b+s*a)//2 for a in A for s in (-1,1)]
ks = [k+V*((3**h-3)//8) for k in K]
for t,(k,u) in enumerate(zip(K,ks)):
    assert (8*k-3*V)%4==2
    U = b*b+2*u*u
    n,H = 25+U*U,25+b**4
    assert 20*u<b and H<n<2*H
    assert n-H==(2*u*b)**2+(2*u*u)**2
    assert U%16==11 and U%3==2
    for i,p in enumerate(P,1):
        for j,a in enumerate(A,1):
            r = (U*U-a*a)%(p*p)
            assert r and (r%p==0)==bool((i&j).bit_count()%2)
    assert all((u*u+d)%p for p in I for d in D)
    print(t,u.bit_length(),u%2**32)

for t,row in enumerate(S):
    for i,p in enumerate(row):
        if p:
            for u,k in enumerate(ks):
                for j,d in enumerate(D):
                    r = (k*k+d)%(p*p)
                    assert (r%p==0)==(t==u and i==j)
                    if t==u and i==j:
                        assert r
assert ((b*b+2*ks[0]**2)**2-A[2]**2)%43**2==38*43
assert all((ks[1]**2+d)%43 for d in D)

# Two additional inert-place obstructions on Q3-norm halves.
for j,s,p,z,k in ((1,-1,31,10,1),(5,1,7,2,1)):
    assert V%p==0 and all(x%p==k for x in K)
    N = C[j-1]//4
    a,d = pow(z,2*M,p),pow(z,2*N,p)
    assert (2*k*k+a+s*d)%p==0 and (M*a+s*N*d)%p

# Toy K(Z)=5+114*(Z^3-27)/8, actual value Z=3.
M,N,p,z,k = 7,1,19,6,5
assert 114%p==0
assert (2*k*k+pow(z,2*M,p)-pow(z,2*N,p))%p==0
assert (M*pow(z,2*M,p)-N*pow(z,2*N,p))%p
b,a = 3**M,3**(2*N)
U = b*b+2*k*k
H,n = 25+b**4,25+U*U
assert H<n<2*H
assert (U-a)//2==87**2+1544**2
assert (U+a)//2==67**2+1545**2
assert n-(25+a*a)==4759302**2+475726**2
assert n-H==(2*k*b)**2+(2*k*k)**2
print("PASS: Q3 8 nonnorms, 4 norms; all six products excluded")
