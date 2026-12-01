from math import gcd, isqrt, prod
from subprocess import run
from sys import argv, set_int_max_str_digits

set_int_max_str_digits(0)
labels = (20748,45220,13260,184756,15708,20020,12540)
b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
assert A%104 == B%153 == 0
h = 185**2
R = (A//104)**2+(B//153)**2
known = (353,1093,3557,2956614893)
N1,r = divmod(185*(T*T+1)+306*T,26**2*17)
N2,s = divmod(185*(T*T+1)-306*T,8**2*17)
C1,u = divmod(N1,known[-1])
C2,v = divmod(N2,prod(known[:-1]))
assert r==s==u==v==0 and R==3**45216*prod(known)*C1*C2

def ceil(a,b):
    return -(-a//b)

V = isqrt(2*b**4+25)
J = isqrt(V*V-h*R)
lo,hi = ceil(V-J,h),(V+J)//h
assert h*R>b**4

def U(d,m):
    return (h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m

def read(d,j,p,m):
    u = U(d,m)
    return all((r%p==0)==bool((i&j).bit_count()%2) and (m==p or r!=0)
               for i,e in enumerate(labels,1)
               for r in [(u*u-pow(3,e,m))%m])

def val(w,t):
    x = 0
    for v in reversed(w):
        x = x*t+v
    return x

def cert(N,a,p,S,engine):
    z = run([engine], input=f"{N} {a} {p} {S}\n", text=True,
            capture_output=True, check=True)
    w = tuple(map(int,z.stdout.split()))
    assert len(w)==4 and gcd(p,N)==1
    total = sum(abs(x)*S**i for i,x in enumerate(w))
    assert 0<total<a
    assert val(w,(-a*pow(p,-1,N))%N)%N==0
    return w,total.bit_length()

engine = argv[1] if len(argv)>1 else "./xi-poly"
N,a,p,S = 353*1093,300,53,4
assert N2%N==0
w,_ = cert(N,a,p,S,engine)
ts = [t for t in range(S) if val(w,t)==0 and N%(a+p*t)==0
      and read((a+p*t)%(p*p),5,p,p*p)]
assert ts==[1]
D = a+p*ts[0]
assert R%D==0
u,rem = divmod(h*D+R//D,2)
assert rem==0 and u*u>2*b**4+25
print("known genuine divisor and physical row",D,p*p,flush=True)

if "--control" not in argv:
    p,S = 5301533,2**4096
    N,scale = C2,353*C1
    start = ceil(lo,scale)
    assert 1<start<=start+p*S-1<=hi//scale
    assert gcd(N*scale*h,p)==1
    assert all(p%d for d in range(2,isqrt(p)+1))
    roots = (1469838,1904494,3397039,3831695)
    assert len(set(roots))==4
    # A mandatory hit is a quartic in d with leading coefficient h^2.
    for j,(d,m) in enumerate(zip(roots,(5,2,11,2))):
        assert read(d,7,p,p)
        drift = U(d,p)*(h-(R%p)*pow(d,-2,p))%p
        assert drift
        v = U(d,p*p)
        holes = set()
        for i,e in enumerate(labels,1):
            if (i&7).bit_count()%2:
                r = (v*v-pow(3,e,p*p))%(p*p)
                assert r%p==0
                lift = d+p*(-(r//p)*pow(drift,-1,p)%p)
                assert not read(lift,7,p,p*p)
                holes.add(lift)
        assert len(holes)<=4
        a = start+(d*pow(scale,-1,p)-start)%p
        assert start<=a<=a+p*(S-1)<start+p*S
        w,bits = cert(N,a,p,S,engine)
        assert all(val(w,t)%m for t in range(m))
        print("native tag",j,"norm bits",bits,"rootless mod",m,flush=True)
