import ast
from fractions import Fraction as F
from math import gcd,isqrt,lcm,prod
from pathlib import Path

root=Path(__file__).resolve().parent
tree=ast.parse((root/'sources/1895/h91_crossphase.py').read_text())
names={}
for n in tree.body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        k=n.targets[0].id
        if k in ('E','S','BASE'):
            names[k]=ast.literal_eval(n.value)
E,S,g=(names[k] for k in ('E','S','BASE'))
assert g[0]**2-250*g[1]**2==1 and g[0]**2>10**15 and 0<E<S

def prodpell(a,b):
    x,y=a;z,w=b
    return x*z+250*y*w,y*z+x*w
def pell(n,m=None):
    u=(1,0)
    for bit in bin(n)[2:]:
        u=prodpell(u,u)
        if bit=='1':
            u=prodpell(u,g)
        if m:
            u=tuple(v%m for v in u)
    return u
def W(z):
    return 100*z**4+36*z*z+5
C=356*550**2
bound=(1796+96400)*550**2
assert C==107690000 and bound==29704290000 and C+bound<10**15
assert 178*179<32000 and 2*32000+180**2==96400
assert 356+1440==1796 and 356*10**15>17602
print('analytic constants',C,bound,'integer-strip error below',F(C+bound,10**15))

def bracket(n,l):
    X,Z=pell(n)
    Y,U=pell(n+l)
    A,B=X*X+44,Y*Y+44
    # Bound the one square root of the product directly in the
    # expanded J^2, independently of the draft's two-root intervals.
    v=1100**2*250*pell(2*l)[1]**2
    scale=1<<(2*A.bit_length()+2*B.bit_length()+80)
    a,b=A*A+1100,B*B+1100
    u=isqrt(a*b*scale**2)
    offset=v-B*B*a-A*A*b
    return F(offset)+F(2*A*B*u,scale),F(offset)+F(2*A*B*(u+1),scale)
for n,l in ((5,2),(4,2),(3,2),(7,3),(6,3),(5,3),(2,2)):
    j=2*l-n
    upper=1 if j<0 else C if j==0 else 2*C*pell(2*j)[0]
    lo,hi=bracket(n,l)
    if n>l:
        assert upper-1<lo<=hi<upper
    else:
        assert hi<upper-1
    print('gap strip',n,l,('outside' if n==l else j))
t1,t2=189658,379316
for p in (313,):
    assert all(p%d for d in range(2,isqrt(p)+1))
    values=[W(pell(E+S*t,p)[1])%p for t in (t1,t2)]
    assert values==[69,144] and [pow(a,(p-1)//2,p) for a in values]==[p-1,1]
assert t2==2*t1 and S*(t2-t1)<E+S*t1
assert all((E+S*t1)//q%q==(E+S*t2)//q%q for q in (7,19,23,31))
assert all((E+S*t)%128==64 for t in (t1,t2))
print('frozen exact doubling control',values)

def prime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def ordpell(p):
    jac=pow(250%p,(p-1)//2,p)
    cap=p-(1 if jac==1 else -1)
    # Literal direct powering over all possible divisors, smallest first.
    return next(d for d in range(1,cap+1) if cap%d==0 and pell(d,p)==(1,0))
def periodic(p,order):
    u=order//(order&-order)
    m=next(m for m in range(1,u+1) if pow(2,m,u) in (1%u,(-1)%u))
    return [int(pow(pell(1<<(6+i),p)[0],(p-1)//2,p)==p-1) for i in range(m)]
def rankrot(a):
    n=len(a)
    v=sum(bit<<j for j,bit in enumerate(a))
    basis={}
    for i in range(n):
        z=v
        while z and z.bit_length() in basis:
            z^=basis[z.bit_length()]
        if z:
            basis[z.bit_length()]=z
        v=(v>>1)|((v&1)<<(n-1))
    return len(basis)
native=[(6829,1366,648,776,11,11),(7793,866,197,6585,36,34),
        (9421,9422,22,8742,48,45)]
words=[]
periods=[]
for p,order,t,v,m,r in native:
    assert prime(p) and p%4==1 and ordpell(p)==order
    T=p*(order//gcd(order,S))
    assert pell(S*T,p*p)==(1,0) and W(pell(E+S*t,p*p)[1])%(p*p)==v*p
    a=periodic(p,order)
    assert len(a)==m and rankrot(a)==r
    words.append(a)
    periods.append(T)
n=lcm(*(len(a) for a in words))
word=[sum(a[i%len(a)] for a in words)%2 for i in range(n)]
assert rankrot(word)==79
# Recover the recurrence with Berlekamp–Massey on the complete periodic word.
coeff=prev=1
L=0
last=-1
window=0
for i,v in enumerate(word*2):
    window=(window<<1)|v
    if (coeff&window).bit_count()%2:
        save=coeff
        coeff^=prev<<(i-last)
        if 2*L<=i:
            L=i+1-L
            prev,last=save,i
assert (L,coeff)==(79,0xe39c70e39249c70e39c7)
P=prod(periods)
t=sum(t*(P//q)*pow(P//q,-1,q) for (_,_,t,_,_,_),q in zip(native,periods))%P
assert (t,P)==(186186681682303318,99788950941413177539)
k=1<<257
r=(2**256-E//64)*pow(S//64,-1,k)%k
t+=P*((r-t)*pow(P,-1,k)%k)
assert (E+S*t)%(64*k)==64<<256 and 257-L==178
for p,_,_,v,_,_ in native:
    assert W(pell(E+S*t,p*p)[1])%(p*p)==v*p
assert periodic(13,ordpell(13))==[1] and periodic(29,ordpell(29))==[1]
assert periodic(89,ordpell(89))==[0,0,0,1,1]
print('rotational ranks and recurrence',L,hex(coeff),'remaining budget',257-L)
print('deep representative',t)
