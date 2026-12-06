import hashlib, math, pathlib, runpy, sys

path=pathlib.Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
src=runpy.run_path(str(path))
E,S,G=map(src.__getitem__,("E","S","GAMMA"))
src["frozen_controls"]()
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
C=10079*1439*90227
Q=1621*C*C

def mul(a,b,m):
    x,z=a; y,w=b
    return (x*y+250*z*w)%m,(x*w+y*z)%m
def pell(n,m):
    a,b=(1,0),G
    while n:
        if n&1:a=mul(a,b,m)
        b=mul(b,b,m)
        n//=2
    return a
def pair(u,m):
    return pell(E+S*(t0+T0*u),m)
def w(z):
    return 100*z**4+36*z*z+5
def wp(z):
    return 400*z**3+72*z
def rd(u,p,e):
    m=p**e
    return w(pair(u,m)[1])%m
def depth(u,p,h):
    m=p**h
    g=rd(u,p,h+1)
    assert g%m==0 and g//m%p
    return g//m%p
def octic(z):
    return z**8+356*z**6+49286*z**4+356*z*z+1
def deriv(z):
    return 8*z**7+2136*z**5+197144*z**3+712*z

for p,d,u,b0,g,slope,child,g2 in (
 (5399,2699,562,718,491,788,4529484,3530),
 (10531,2633,1191,8351,2731,9346,16831327,7132)):
    assert all(p%f for f in range(2,math.isqrt(p)+1)) and math.gcd(p,Q)==1
    assert pow(11,(p-1)//2,p)==p-1
    s=pell(S*T0,p)
    a=(1,0)
    for j in range(d):
        a=mul(a,s,p)
        assert (a==(1,0))==(j==d-1)
    assert pell(S*T0*d,p*p)==(1,p*b0)
    x,z=pair(u,p)
    assert depth(u,p,1)==g and depth(child,p,2)==g2
    assert b0*x*wp(z)%p==slope
    assert child==u+d*(-g*pow(slope,-1,p)%p)
    assert rd(u+d,p,2)==(p*(g+slope))%(p*p)
    print("native tame period/step and depths:",p,d,u,g,slope,child,g2)

for a,m,powers in (
 (217561979186802,404051463271823,(1,1)),
 (676381109102401687,2181473850204572377,(2,1)),
 (4007730540384705515,4255065959715568013,(1,2)),
 (11097626709264779216486,22973101116504351702187,(2,2))):
    assert 0<=a<m and a%2699==562 and a%2633==1191
    residues=[]
    for p,h in zip((5399,10531),powers):
        assert pell(S*T0*m,p**(h+1))==(1,0)
        residues.append(depth(a,p,h))
    print("full progression",a,m,powers,tuple(residues))

p=5399
r=5209814
assert (r*r-250)%(p*p)==0
x,z=pair(562,p*p)
T=(x+r*z)%(p*p)
a=T%p
assert (T,a)==(7938863,2333) and octic(a)%p==0 and deriv(a)%p==2402
root=(a-p*((octic(a)//p)*pow(deriv(a),-1,p)%p))%(p*p)
assert (root,(T-root)//p%p)==(15562251,3987)
p=10531
assert pow(10,(p-1)//2,p)==p-1 and 10*5775**2%p==11
for p,expected in ((37,5),(1721,8)):
    p0=pair(0,p)
    s=pell(S*T0,p)
    a=p0
    for i in range(1,p*p+1):
        assert w(a[1])%p==expected
        a=mul(a,s,p)
        if a==p0:break
    else:raise AssertionError("native finite orbit did not close")
    print("auxiliary orbit misses roots",p,i,expected)
p=90227
assert depth(0,p,2)==79139 and pell(S*T0,p**3)==(1,0) and pell(S*T0,p**4)!=(1,0)
for p,h in ((10079,2),(1439,2),(90227,2),(1621,1)):
    assert depth(0,p,h) and pell(S*T0,p**(h+1))==(1,0)
print("PASS: native field specialization, integer-only obstruction, and fixed denominator")
