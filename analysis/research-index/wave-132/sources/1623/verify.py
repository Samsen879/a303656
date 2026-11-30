from fractions import Fraction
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

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

assert len(set(Q))==26 and set(Q).isdisjoint(P+I+(43,))
assert all(prime(p) and p%4==1 for p in P+Q)
assert all(prime(p) and p%4==3 for p in I+(43,))
assert all(0<k<V and k%6==1 for k in K)

g,m,n = 323,143,35
M,N = g*m,g*n
A0 = [0]*(m+1)
for j,x in ((70,1),(71,-1),(142,-1),(143,1)):
    A0[j] = x%3
Q0 = [2]*72+[1]*72
kb = [2*(a+q)%3 for a,q in zip(A0,Q0)]
lb = [2*(q-a)%3 for a,q in zip(A0,Q0)]

def sq(a):
    r = [0]*(2*len(a)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(a):
            r[i+j] = (r[i+j]+x*y)%3
    return r

assert kb[0]==lb[0]==1 and kb[-2:]==[0,1] and lb[-2:]==[1,0]
assert [(x-y)%3 for x,y in zip(sq(kb),sq(lb))] == [
    ((j==2*m)-(j==2*n))%3 for j in range(2*m+1)]

D = 1<<(V.bit_length()+10)
a = Fraction(V,3*D)
def mod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p

G = {g*j:(kb[j]*pow(mod(a,3),-1,3)+1)%3-1
     for j in range(1,m+1)}
G[M] = 7*pow(mod(a,27),-1,27)%27
W = 3**g
v = sum(G[g*j]*W**j for j in range(1,m+1))
if v%2==0:
    G[1] = 3
    v += 9
c = v%(3*D)
assert c%6==3 and G[M-g]==0 and M+1<2*M-2*g
assert all(mod(a*G[g*j],3)==kb[j] for j in range(1,m+1))
assert mod(1+2*(a*G[M])**2,27)==18

b = 3**M
A = [3**(c//2) for c in C]
Drows = [(b*b+s*x)//2 for x in A for s in (-1,1)]
ks = [k+V*((v-c)//(3*D)) for k in K]
assert 100*V<b and D>1024*V
for t,k in enumerate(ks):
    U = b*b+2*k*k
    assert k%V==K[t] and 0<20*k<b
    assert U*U-b**4==(2*k*b)**2+(2*k*k)**2
    for i,p in enumerate(P,1):
        for j,x in enumerate(A,1):
            r = (U*U-x*x)%(p*p)
            assert r and (r%p==0)==bool((i&j).bit_count()%2)
    assert all((k*k+d)%p for d in Drows for p in I)
    print(t,k.bit_length(),k%2**32)

for t,row in enumerate(S):
    for i,p in enumerate(row):
        if p:
            for u,k in enumerate(ks):
                for j,d in enumerate(Drows):
                    r = (k*k+d)%(p*p)
                    assert (r%p==0)==(t==u and i==j)
                    if t==u and i==j:
                        assert r
assert ((b*b+2*ks[0]**2)**2-A[2]**2)%43**2==38*43
assert all((ks[1]**2+d)%43 for d in Drows)

p,z = 11,5
assert mod(a,p)==0 and all(k%p==2 for k in K)
u,v = pow(z,2*M,p),pow(z,2*N,p)
assert (8+u-v)%p==0 and (M*u-N*v)%p

# True two-label ordinary-height control, with exact Fano failure.
AA = W**70*(W-1)*(W**72-W**36+1)
QQ = (W**36+1)*((W**108-1)//(W-1))
assert AA*QQ==b*b-A[1] and (2*AA-QQ)%4==(2*AA+QQ)%4==0
k,L = (2*AA-QQ)//4,(2*AA+QQ)//4
U = b*b+2*k*k
assert 0<3*k<b and 25+b**4<25+U*U<2*(25+b**4)
assert U*U-b**4==(2*k*b)**2+(2*k*k)**2
assert U*U-A[1]**2==(2*L*L)**2+(2*L*W**35)**2
assert U%53==26 and b*b%53==52 and A[1]%53==38
assert pow(8,26,53)==52
print("PASS: paired residue norms, Q3 plus norm, marked lift, true double control")
