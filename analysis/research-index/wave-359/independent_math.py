"""Independent finite arithmetic for determinant rectangles and curved grid coverage."""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import sys

SRC=Path(__file__).resolve().parent/'sources'
sys.path.insert(0,str(SRC/'2836'))
import geometry
from completion import check_box, progression

def divisors(q):
    return [d for d in range(1,q+1) if q%d==0]

def phi(q):
    return sum(gcd(x,q)==1 for x in range(q))

def bracket(q,e,k,l,r):
    g=F(phi(q),phi(e))
    m,n=len(l),len(r)
    a=b=F(0)
    for d in divisors(q):
        H=sum((F(1,j) for j in range(1,q//(2*d)+1)),F())
        f=isqrt(isqrt(d))
        f+=f**4<d
        a+=f*H/d
        b+=f*H*H/d**2
    omega=sum(p>1 and len(divisors(p))==2 for p in divisors(q))
    c=2**(omega+(q%2==0))
    return g*m*n/q**2,c**4*q**3*e*gcd(k,q)*(b+F(m+n,q)*a)**4

def exact_box(q,e,pin,k,l,r):
    count=sum(gcd(x,q)==1 and (x-pin)%e==0 and (x*y-k)%q==0 for x,y in product(l,r))
    midpoint,bound4=bracket(q,e,k,l,r)
    got,error=check_box(q,e,pin,k,l,r)
    assert got==count and error==abs(count-midpoint) and error**4<=bound4
    return count

def finite_rectangles():
    done=0
    for q in (1,2,5,8,9,12,25,27,32,60):
        steps=[s for s in range(1,6) if gcd(s,q)==1]
        for e in divisors(q):
            for pin in {1,e-1}:
                for k in (-2,0,1,5,10):
                    for lc,rc in product((False,True),repeat=2):
                        s=steps[done%len(steps)]
                        l=range(-9,-9+s*(q+3),s)
                        r=progression(F(-3),F(5),s,(-3 if done%3==0 else 1),lc,rc)
                        assert list(r)==[x for x in range(-3,6) if (x-r.start)%s==0
                                         and (x>-3 or lc) and (x<5 or rc)]
                        exact_box(q,e,pin,k,l,r)
                        done+=1
    for lc,rc in product((False,True),repeat=2):
        assert list(progression(F(-3),F(-3),1,0,lc,rc))==([-3] if lc and rc else [])
    q,e,k,a,b=60,4,1,45,60
    assert gcd(gcd(a,b*k),q)==15 and gcd(gcd(a+q//e,b*k),q)==60
    for q in range(1,161):
        for e in divisors(q):
            for a,b,k,u in ((0,0,0,0),(5,7,2,e-1),(q//2,0,0,1),(e,-15,25,3)):
                assert gcd(gcd(a+u*(q//e),b*k),q)<=e*gcd(k,q)*gcd(gcd(a,b),q)
    assert 60**5 < 180**4 and 2*180*9==3240 and 3240*60==194400
    for q in (2,4,8,9,16,27,32,81,243,256):
        assert sum(x*x%q==1 for x in range(q))<=(4 if q%2==0 else 2)
    for p in (2,3,5,7,11,13):
        units=range(1,p)
        counts={}
        for x,y in product(units,repeat=2):
            k=((x+y)%p,(pow(x,-1,p)+pow(y,-1,p))%p)
            counts[k]=counts.get(k,0)+1
        assert sum(t*t for t in counts.values())<=3*(p-1)**2
    print(f'PASS #2833 {done} standalone exact graph boxes; prime energy, unit lifts, pin gcd, closed singleton and explicit constants')

def from_vectors(u,v):
    p,q=u[0]-v[0],u[1]-v[1]
    r,s=u[0]+v[0],u[1]+v[1]
    return (r+s)//2,(r-s)//2,(q-p)//2,(p+q)//2

def inverse(M):
    a,b,c,d=M
    nums=(a+b+d-c,a-b+d+c,a+b-d+c,a-b-d-c)
    assert all(n%2==0 for n in nums)
    p,q,r,s=(n//2 for n in nums)
    return (p,q),(r,s)

# Construct the rotated wedge directly from the inverse linear map.
forms=((1,1,-1,1),(0,-1,1,0),(1,1,1,-1),(0,-1,-1,0))
# U2-U1 is c-b; V2-V1 is -c-b.
def ext_norm(x0,x1,y0,y1,z):
    def f(x,y):
        return 1+x*x+y*y+(x*y+z)**2
    vals=[f(x,y) for x,y in product((x0,x1),(y0,y1))]
    for x in (x0,x1):
        y=max(y0,min(y1,-z*x/(1+x*x)))
        vals.append(f(x,y))
    for y in (y0,y1):
        x=max(x0,min(x1,-z*y/(1+y*y)))
        vals.append(f(x,y))
    assert abs(z)<1
    if x0<=0<=x1 and y0<=0<=y1:
        vals.append(f(F(0),F(0)))
    return min(vals),max(vals)

def roots_check(grid,z,rho,bilinears):
    K=len(grid)-1
    norm=geometry.mark_norm(grid,z,rho)
    shapes=[(p,geometry.mark_bilinear(grid,p)) for p,_ in bilinears if any(p[1:])]
    hits=set()
    for i,j in product(range(K),repeat=2):
        x0,x1,y0,y1=grid[i],grid[i+1],grid[j],grid[j+1]
        lo,hi=ext_norm(x0,x1,y0,y1,z)
        if lo<=rho<=hi:
            assert (i,j) in norm
            hits.add((i,j))
        for (a,b,c,d),marks in shapes:
            corners=[a+b*x+c*y+d*x*y for x,y in product((x0,x1),(y0,y1))]
            if min(corners)<=0<=max(corners):
                assert (i,j) in marks
    return hits

def native(s,t,n,u,v,K,want):
    M=from_vectors(u,v)
    assert n%60==8 and n-s==sum(x*x for x in u) and n-t==sum(x*x for x in v)
    assert inverse(M)==(u,v)
    a,b,c,d=M
    J=(t-s)//2
    assert a*d-b*c==J and a>max(abs(b),abs(c),abs(d))
    g=gcd(a,b)
    A,B=a//g,b//g
    D=gcd(A,15)
    stretch=2 if A%2 else 1
    Q,e,step=(D*A,D,30//D) if A%2 else (4*D*A,4*D,15//D)
    k,rem=divmod(A*d-J//g,stretch**2)
    assert rem==0 and gcd(k,Q)==5 and gcd(Q,step)==1
    pin=B//stretch
    records=[]
    for x,y in product(range(-A//stretch,A//stretch+1),range(-a//stretch,a//stretch+1)):
        if abs(stretch*x)>A or abs(stretch*y)>a:
            continue
        if (x-pin)%step or (y-c//stretch)%step or (x-pin)%e or gcd(x,Q)!=1 or (x*y-k)%Q:
            continue
        ai,bi,ci,di=a,g*stretch*x,stretch*y,(J//g+stretch*stretch*x*y)//A
        assert ai*di-bi*ci==J
        assert all((x-y)%60==0 for x,y in ((A,A),(bi//g,B),(ci,c),(di,d)))
        pu,pv=inverse((ai,bi,ci,di))
        cut=s+sum(x*x for x in pu)
        assert cut==t+sum(x*x for x in pv) and cut%60==8
        canonical=(0<=pu[0]<=pu[1] and 0<=pv[0]<=pv[1] and ai>max(abs(bi),abs(ci),abs(di)))
        records.append((F(bi,a),F(ci,a),cut,canonical,(ai,bi,ci,di)))
    assert (F(b,a),F(c,a),n,True,M) in records
    atom_l=range(pin,pin+1)
    atom_r=range(c//stretch,c//stretch+1)
    assert exact_box(Q,e,pin,k,atom_l,atom_r)==1
    below=progression(F(pin)-F(1,2),F(pin),step,pin,False,False)
    assert exact_box(Q,e,pin,k,below,atom_r)==0
    X=F(n)+F(3,4)
    Y=F(n,2)+F(1,4)
    cuts=((0,int(X)),(int(X),int(2*X)),(int(Y),int(2*Y)))
    assert [lo<n<=hi for lo,hi in cuts]==[True,False,True]
    counts={}
    z=F(J,a*a)
    area_data=None
    for C in sorted({C for cut in cuts for C in cut}):
        rho=F(2*(C-s-J),a*a)
        grid,inner,outer,marks=geometry.cover(K,z,rho,forms)
        Bk=min(K*K,100*K+64)
        assert marks<=Bk and len(inner)<=K and len(outer)<=K+Bk
        assert geometry.cells(outer)-geometry.cells(inner)<=Bk
        roots_check(grid,z,rho,geometry.conditions(z,forms))
        accepted=0
        for x,y,m,canonical,mat in records:
            left,right=max(0,bisect_left(grid,x)-1),max(0,bisect_left(grid,y)-1)
            inside=lambda boxes: sum(xx==left and i<=right<j for xx,i,j in boxes)
            target=canonical and m<=C
            assert inside(inner)<=target<=inside(outer)<=1
            assert geometry.satisfies(x,y,z,rho,geometry.conditions(z,forms))==target
            accepted+=target
        counts[C]=accepted
        if C==n:
            area_data=(len(inner),len(outer),F(4*(geometry.cells(outer)-geometry.cells(inner)),K**2))
            assert area_data==want
    for lo,hi in cuts:
        assert sum(flag and lo<v<=hi for _,_,v,flag,_ in records)==counts[hi]-counts[lo]
    print(f'PASS #2833/#2836 native ({s},{t}) n={n} M={M} A={A} Q={Q} e={e} k={k} gcd={gcd(k,Q)} K={K} boxes/area={area_data}; both dyadic cuts and exact boundary hits')

if __name__=='__main__':
    assert __debug__
    assert (SRC/'2833/completion.py').read_bytes()==(SRC/'2836/completion.py').read_bytes()
    finite_rectangles()
    native(4,14,248,(10,12),(3,15),12,(0,126,F(7,2)))
    native(2,652,2828,(15,51),(24,40),15,(1,171,F(136,45)))
    grid=tuple(F(i,3) for i in (-3,-1,1,3))
    z,rho=F(325,6400),F(6442,6400)
    assert from_vectors((39,45),(36,40))==(80,-5,1,4)
    assert all(ext_norm(x0,x1,y0,y1,z)[0]>rho for x0,x1,y0,y1 in
        [(a,a,F(-1),F(1)) for a in grid]+[(F(-1),F(1),a,a) for a in grid])
    assert roots_check(grid,z,rho,[])=={(1,1)}
    for lc,rc in product((False,True),repeat=2):
        assert geometry.affine((F(-3),F(1),lc,rc),-2,-1)==(F(-3),F(5),rc,lc)
    print('PASS #2836 true interior norm component without grid-line crossing; negative slope reverses exact flags')
