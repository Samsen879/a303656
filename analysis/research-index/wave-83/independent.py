from fractions import Fraction as F
from itertools import combinations_with_replacement, product

def height():
    E,U,W=20186395111860173428050,696150,156026934144900
    K=E-U*(127*103*131*151+1)//2
    N,J,Z,Wexp=E//2,(E-K)//2,U//2,(U+W)//2
    B,C=2**18981,2**21130
    high=(N,N-J+Z,N-J)
    assert all(n%2==0 for n in (E,U,W,K))
    assert 0<Z<Wexp<high[-1]<high[1]<N
    for degree in (2,3):
        sums=sorted(sum(r) for r in combinations_with_replacement(high,degree))
        minimum=min(b-a for a,b in zip(sums,sums[1:]))
        assert minimum==Z
        print("native separation",degree,len(sums),minimum)
    assert 5**3>3**4 and 5**64<3**95
    largest_ratio_lower=F(4*N,3)+2*high[-1]-3*N
    cubic_ratio_lower=3*high[-1]-F(95*(2*N+Wexp),64)
    assert min(largest_ratio_lower,cubic_ratio_lower)>100000
    assert F(4*N,3)>N
    assert 3**Z>224*B and 3**100000>672*B
    assert 3**100000>1458*B*B*C*C
    print("certified base-3 log gaps",largest_ratio_lower,cubic_ratio_lower)
    print("row cancellation and final denominator margins PASS")

def norm(a):
    return a[0]*a[0]+a[1]*a[1]

def gauss(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def labels(x,u,v,y,z,w):
    return x*x+y*y,u*u+z*z,v*v+w*w

def early(x,u,v,y,z,w):
    H,h1,h2=labels(x,u,v,y,z,w)
    g,s=h1-h2,y+z
    d=2*z+w
    Q=2*(u*u-x*x-z*z-d*d)-g
    common=g*d+s*Q+4*z*s*s
    rows=((g*z-4*z*s*d,common+4*z*z*s),
          (g*z-4*z*s*s,common),(g*z+4*z*s*s,common))
    return (H,h1,h2),rows,4*z*s

def triangle(x,u,v,y,z,w):
    H,h1,h2=labels(x,u,v,y,z,w)
    g,T=2*x-u-v,2*y-z-w
    M=(z,w)
    a,b=u-v,z-w
    P=(-z-w,u+v)
    base=(g*a+T*P[0],g*b+T*P[1])
    rows=[gauss(M,(base[0]+T*c,base[1]+T*d)) for c,d in ((-T,0),(-b,a),(b,-a))]
    error=[norm(rows[i])-norm(rows[0])+4*norm(M)*T*T*(H-h) for i,h in enumerate((h1,h2),1)]
    return (H,h1,h2),error,g*T*T*norm(M)*(2*(u-v)+2*x+u+v)

def controls():
    for point in product(range(-3,4),repeat=6):
        hs,rows,d=early(*point)
        assert all(norm(rows[j])-norm(rows[0])==d*d*(hs[0]-hs[j]) for j in (1,2))
        hs,err,formula=triangle(*point)
        assert err==[formula]*2
    point=(1,1,9,25,1,5)
    hs,rows,d=early(*point)
    assert all(a%d==b%d==0 for a,b in rows)
    coords=[(a//d,b//d) for a,b in rows]
    assert coords==[(-8,21),(-27,20),(25,20)]
    assert [h+norm(z) for h,z in zip(hs,coords)]==[1131]*3 and hs[0]<1131<=2*hs[0]
    print("degree-six identity grid",7**6,"target",1131,coords)
    for x,want in [(3,0),(9,9060480000)]:
        hs,err,_=triangle(x,3,3,125,5,25)
        assert err==[want,want] and len(set(hs))==3
        print("triangle control",hs,err)

def rank():
    # Coefficients after high-degree comparison, for an arbitrary positive D.
    D=5
    diag1=lambda c:(D,-D-c,c)
    diag2=lambda c:(D,-c,c-D)
    pairs=[]
    for c1,c2 in product((0,-D),(0,D)):
        a,b=diag1(c1),diag2(c2)
        assert a.count(0)==b.count(0)==1
        if a.index(0)==b.index(0):
            pairs.append((c1,c2))
    assert pairs==[(0,D),(-D,0)]
    # Allow either sign of alpha or gamma, with alpha+gamma=1.
    for alpha in (F(-2),F(1,2),F(3)):
        gamma=1-alpha
        B1,B2=F(3),-alpha*3/gamma
        assert alpha*B1+gamma*B2==0
        assert alpha*B1*B1+gamma*B2*B2==alpha/gamma*B1*B1!=0
    print("same-negative-axis pairs",pairs,"mixed-sign normals PASS")

if __name__=="__main__":
    height()
    controls()
    rank()
