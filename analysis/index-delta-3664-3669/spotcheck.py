"""Independent finite controls for the #3664–#3669 index."""
from contextlib import redirect_stdout
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import product
from math import gcd, lcm
from pathlib import Path
from runpy import run_path
from sys import argv

I,T=(1,0,0,1),(4,3,5,4)


def multiply(A,B,m):
    a,b,c,d=A
    e,f,g,h=B
    return tuple(v%m for v in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))


def power(n,m):
    A,B=I,T
    while n:
        if n%2:
            A=multiply(A,B,m)
        B=multiply(B,B,m)
        n//=2
    return A


def y_at(n):
    x,y=1,0
    for _ in range(n):
        x,y=4*x+15*y,x+4*y
    return y


def join(congruences):
    a,m=0,1
    for b,n in congruences:
        g=gcd(m,n)
        if (b-a)%g:
            return None
        a+=m*((b-a)//g*pow(m//g,-1,n//g)%(n//g))
        m=lcm(m,n)
    return a,m


def roots(shift,p,h):
    u,v=1,1
    found=[]
    for j in range(h):
        if (70*u*u+4-shift)%p==0:
            found.append((p,h,j))
        u,v=(4*u+3*v)%p,(5*u+4*v)%p
    assert len(found)==2 and power(2*h,p)==I
    return found


two=roots(2,211,106)+roots(2,179,89)
six=roots(6,97843,48921)
ten=roots(10,107,27)+roots(10,1187,297)+roots(10,283,141)
six23=six+roots(6,23,12)
panels=(six,six23,six23+roots(6,107,27))

def match(k,m,mid):
    for rows in product(two,mid,ten):
        if len({p for p,h,a in rows})!=3:
            continue
        address=join(((0,k),*((a,h) for p,h,a in rows),*((0,p) for p,h,a in rows)))
        if address is None:
            continue
        j,step=address
        assert power(j,m)==power(step,m)==I
        units=[]
        for s,(p,h,a) in zip((2,6,10),rows):
            u,v,_,_=power(j,p*p)
            z=(70*(u+v)**2+4-s)%(p*p)
            assert z and z%p==0 and power(2*step,p*p)==I
            units.append(z//p)
        return tuple(p for p,h,a in rows),j,tuple(units)
    return None


small=y_at(709)
big=lcm(y_at(27),small)
for k,m,prime_factors,expected in (
        (1418,small,(2,709),(False,True,True)),
        (38286,big,(2,3,709),(False,False,False))):
    assert power(k,m)==I and all(power(k//p,m)!=I for p in prime_factors)
    solutions=tuple(match(k,m,six_options) for six_options in panels)
    assert tuple(map(bool,solutions))==expected
    print("native full order",k,"old/intermediate/repaired",expected,solutions[-1])

# Only the even locked clock forces the even 211 phase in this scalar test.
odd=3*47*89*709
allowed=[]
for k in (odd,2*odd):
    allowed.append(tuple(a for a in (56,49)
                    if join(((0,k),(a,106),(21,297))) is not None))
assert allowed==[(56,49),(56,)]
print("locked 211 phases in odd/even scalar tests",allowed)

resonant=[]
for a,b in product(range(35),repeat=2):
    vals=[(168*s*a+120*t*b)%35 for s,t in product((-1,1),repeat=2)]
    marked=a%5==0 and b%7==0
    assert (vals==[0,0,0,0]) if marked else all(vals)
    if marked:
        resonant.append((a,b))
assert len(resonant)==35
F=Fraction
f0=F(2,5)-F(1,6)
lam=f0+F(2,5)-F(1,2)
savings=(f0-lam/2,f0-F(1,20)-lam/2,f0-lam/2-F(1,2)+F(2,5))
assert savings==(F(1,6),F(7,60),F(1,15))
print("complete mod-35 resonance classes and relative exponents",len(resonant),savings)

def jacobi(a,n):
    a%=n
    j=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                j=-j
        if a%4==n%4==3:
            j=-j
        a,n=n%a,a
    return j if n==1 else 0


if len(argv)==2:
    source=Path(argv[1])
    assert sha256(source.read_bytes()).hexdigest()=="9ca6882ef2f0a26968cdafa3f2e82ce6c9ab8adb34bdb776f650663aaefd1fec"
    with redirect_stdout(StringIO()):
        env=run_path(str(source))
    a,b,d,t,U=(env[k] for k in ("a","b","d","e","U"))
    g,B=3**22610,3**92378
    den,num=19*103*3079,647*12853
    assert a%den==b%num==0
    aa,bb=a//den*num,b//num*den
    h,j=gcd(bb,t),gcd(aa,d)
    pp=(bb//h)**2+(t//h)**2
    mm=(aa//j)**2+(d//j)**2
    D=26*U-169*(aa**2+d**2)-bb**2-t**2
    assert U%2**32==3605247835 and (U-D//26)%2**32==2459397019 and D%26==0
    assert pp%377==0 and pp%841!=0 and gcd(pp,mm)==1
    assert jacobi(26*U,pp//13)==jacobi(26*U,mm)==1
    assert jacobi(26*U,pp//377)==-1 and jacobi(26*U,29)==-1
    assert (t*pow(bb,-1,29))%29==17 and (26*U)%29==3
    assert (26*U*bb**2+169*B*g-D*bb**2)%pp==0 and D%29!=0
    print("own-energy Jacobi cancellation at 29: +1,+1, complement -1; fixed reciprocal gate fails")
