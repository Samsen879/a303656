import ast
from base64 import b64decode
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from zlib import decompress

root=Path(__file__).resolve().parent
tree=ast.parse((root/'sources/1903/check.py').read_text())
s=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
       and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='certificate')
blob=decompress(b64decode(''.join(s.split()),validate=True))
assert len(blob)==1650 and sha256(blob).hexdigest()=='a36b602309c4e647f52463483d2c97ec4f4e64dd25ac41f0584eb06fde7bdd86'
C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and sha256(str(C).encode()).hexdigest()=='1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
s=isqrt(C)+452
P=s*s-C
A=isqrt(P//3)
assert P.bit_length()==426 and P%8==7 and 4*s<P and gcd(C,s)==1
assert 4*A*(1+A.bit_length())<2**222

def inv(t,n):
    a,b=n,t%n
    x,y=0,1
    while b:
        q=a//b
        a,b=b,a-q*b
        x,y=y,x-q*y
    assert a==1
    return x%n

def add(u,v,n,a):
    if u is None or v is None:
        return u if v is None else v
    x,y=u
    X,Y=v
    if x==X and (y+Y)%n==0:
        return None
    if u==v:
        m=(3*x*x+a)*inv(2*y,n)%n
    else:
        m=(Y-y)*inv(X-x,n)%n
    x3=(m*m-x-X)%n
    return (x3,(m*(x-x3)-y)%n)

def mul(u,k,n,a):
    done=None
    # Right-to-left scalar multiplication with an independently checked
    # inversion on every affine step where a denominator is needed.
    while k:
        if k%2:
            done=add(done,u,n,a)
        k//=2
        if k: u=add(u,u,n,a)
    return done

offset=0
def read(k):
    global offset
    value=int.from_bytes(blob[offset:offset+k],'big')
    offset+=k
    assert offset<=len(blob)
    return value

n=P
rows=[]
while offset<len(blob):
    bits=n.bit_length()
    u,m,a=[read(read(1)) for _ in range(3)]
    trace=u//2 if u%2==0 else -(u+1)//2
    w=(bits+7)//8
    x,y=read(w),read(w)
    q,rm=divmod(n+1-trace,m)
    assert not rm and (isqrt(isqrt(n))+2)**2<q<n
    assert gcd(n,6)==1 and max(a,x,y)<n
    b=(y*y-x*x*x-a*x)%n
    assert gcd(4*a*a*a+27*b*b,n)==1
    V=mul((x,y),m,n,a)
    assert V is not None and mul(V,q,n,a) is None
    rows.append((n,q))
    n=q
assert offset==len(blob) and len(rows)==14
q=16283699
assert n==1737340413709 and n-1==4*3*17*523*q and q*q>n
assert all(q%p for p in range(2,isqrt(q)+1))
assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//q,n)-1,n)==1
print('donor',P,'verified chain length',len(rows),'terminal',n)
print('class-number upper bit length',(4*A*(1+A.bit_length())).bit_length())
for j in (1,3,5):
    c=17**j
    ys=[]
    for y in range(isqrt(c//47)+1):
        x=isqrt(c-47*y*y)
        if x*x+47*y*y==c:
            ys.append((x,y))
    if j in (1,3):
        assert not ys
    else:
        assert (1137,52) in ys
print('strict odd norm control 17: no 1 or 3, witness 5')
