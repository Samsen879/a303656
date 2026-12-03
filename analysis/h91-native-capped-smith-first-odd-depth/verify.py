import hashlib,pathlib,runpy,sys
from math import gcd
s=pathlib.Path(sys.argv[1])
assert hashlib.sha256(s.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(s))
r["frozen_controls"]()
E,S,pell,W=(r[k] for k in ("E","S","pell","W"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
Q=1621*(10079*1439*90227)**2
def vp(x,p,h):
    v=0
    while v<h and x%p==0:v+=1; x//=p
    return v
def factors(n):
    l=2; fs=[]
    while l*l<=n:
        if n%l==0:
            fs.append(l)
            while n%l==0:n//=l
        l+=1
    return fs+([n] if n>1 else [])
def read(u,p,h):
    q=p**h
    return W(pell(A+B*u,q)[1])%q
def fp(z): return ((4*z+1068)*z+98572)*z+356
def f(z): return (((z+356)*z+49286)*z+356)*z+1
def rootq(p,h):
    assert p%4==3 and pow(250,(p-1)//2,p)==1
    a=pow(250,(p+1)//4,p)
    a=min(a,p-a)
    q=p
    for k in range(1,h):
        a+=q*((250-a*a)//q*pow(2*a,-1,p)%p)
        q*=p
    assert (a*a-250)%q==0
    return a
def sm(p,u,M):
    sg=1 if pow(250,(p-1)//2,p)==1 else -1
    e=2*B*M
    d=p-sg
    for l in factors(d):
        while d%l==0 and pell(e*d//l,p)==(1,0):d//=l
    h=1
    while pell(e*d,p**(h+1))==(1,0):h+=1
    q=p**h
    rs=rootq(p,h) if sg==1 else None
    z=(0,0); one=(1,0)
    def pair(a):return ((a[0]+rs*a[1])%q,0) if rs is not None else a
    def ca(n):return (n%q,0)
    def plus(a,b):return ((a[0]+b[0])%q,(a[1]+b[1])%q)
    def neg(a):return (-a[0]%q,-a[1]%q)
    def mult(a,b):return ((a[0]*b[0]+250*a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)
    def inv(a):
        t=pow((a[0]**2-250*a[1]**2)%q,-1,q)
        return (a[0]*t%q,-a[1]*t%q)
    def val(a):return min(vp(k,p,h) for k in a)
    def poly(a,b):
        out=[z]*7
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]=plus(out[i+j],mult(x,y))
        for i in reversed(range(4,7)):
            for k,c in enumerate((1,356,49286,356)):
                out[i-4+k]=plus(out[i-4+k],mult(ca(-c),out[i]))
        return out[:4]
    def yp(n):
        x=[one,z,z,z]; b=[z,one,z,z]
        while n:
            if n&1:x=poly(x,b)
            b=poly(b,b); n//=2
        return x
    v=yp(d)
    v[0]=plus(v[0],neg(pair(pell(2*(A+B*u)*d,q))))
    cols=[v]
    for _ in range(3):cols.append(poly(cols[-1],[z,one,z,z]))
    F0=[list(row) for row in zip(*cols)]
    mat=[row[:] for row in F0]
    vv=[]
    for k in range(4):
        vi,i,j=min((val(mat[i][j]),i,j) for i in range(k,4) for j in range(k,4))
        vv.append(vi)
        if vi==h:continue
        mat[k],mat[i]=mat[i],mat[k]
        for row in mat:row[k],row[j]=row[j],row[k]
        pv=p**vi
        unit=inv(tuple(t//pv for t in mat[k][k]))
        for i in range(k+1,4):
            c=mult(tuple(t//pv for t in mat[i][k]),unit)
            for j in range(k,4):mat[i][j]=plus(mat[i][j],neg(mult(c,mat[k][j])))
            assert mat[i][k]==z
    return d,h,tuple(vv),rs

cases=[
 (191,0,1,2,(0,0,0,0)), (643,0,1,3,(0,0,0,0)),
 (156511723,0,1,1,(0,0,0,0)), (90227,0,1,3,(0,0,0,2)),
 (5399,0,1,1,(0,0,1,1)), (5399,0,5399,2,(0,0,1,1)),
 (5399,5122,5399,2,(0,0,1,2)), (25799,263049410,332781301,2,(0,0,0,1))]
for p,u,M,h,v in cases:
    d,hh,vv,rs=sm(p,u,M)
    assert (h,v)==(hh,vv),(p,u,M,d,hh,vv)
    print(p,u,M,d,h,v)
assert vp(Q,90227,5)==2
p=5399; q=p*p
assert gcd(Q,p)==1
d,_,_,r0=sm(p,0,p)
for u,desired in [(3034238,767),(9988150,928)]:
    x,z=pell(2*(A+B*u),q)
    yy=(x+r0*z)%q
    alpha=yy%p
    assert f(alpha)%p==0 and fp(alpha)%p
    alpha+=p*(-(f(alpha)//p)*pow(fp(alpha),-1,p)%p)
    x,z=pell(2*A*d,q)
    de=(pow(alpha,d,q)-x-r0*z)%q
    assert de%p==0
    lead=-fp(alpha)*pow((10000*d*pow(alpha,d+1,p))%p,-1,p)*(de//p)%p
    assert lead==desired and read(u,p,2)==p*desired
    print("signed leading digit",u,de//p,lead)
assert read(263049410,25799,2)==25799*3379
assert read(5657542509113,25799,1)!=0 and vp(read(5657542509113,51599,3),51599,3)==2
print("PASS: full folded matrix spectra, raw content, held conditional marks and escape")
