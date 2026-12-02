"""Independent exact stand-alone audit of the frozen mixed-slope support."""
from ast import Assign, Name, literal_eval, parse
from base64 import b85decode
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from zlib import decompress

HERE=Path(__file__).resolve().parent/"sources/2266"


def divide(n,d):
    q,r=divmod(n,d)
    assert r==0
    return q


def trial(n):
    return n>1 and all(n%p for p in range(2,isqrt(n)+1))


def jacobi(a,n):
    if n==1:
        return 1
    a%=n
    if a==0:
        return 0
    if a==1:
        return 1
    low=(a&-a).bit_length()-1
    odd=a>>low
    twist=-1 if low%2 and n%8 in (3,5) else 1
    flip=-1 if n%4==odd%4==3 else 1
    return twist*flip*jacobi(n,odd)


def decode_address(idx, values):
    choices=[]
    for i,(p,r) in reversed(tuple(enumerate(values))):
        start=3**i
        if idx>=start:
            idx,sign=divmod(idx-start,2)
            choices.append((p,r if sign==0 else -r))
    assert idx==0
    m=prod(p for p,_ in choices)
    return m,sum(r*(m//p)*pow(m//p,-1,p) for p,r in choices)%m


def convergent(T,ds,res,index):
    floor=isqrt(T)
    h,k=-res,ds
    # Accumulate the convergent as a product of determinant-minus-one matrices.
    a,b,c,d=1,0,0,1
    for _ in range(index+1):
        word=(floor+h)//k
        a,b,c,d=a*word+b,a,c*word+d,c
        h=word*k-h
        k=divide(T-h*h,k)
        assert k>0
    assert abs(a*d-b*c)==1
    x,y=ds*a+res*c,c
    g=gcd(x,y)
    x,y=x//g,y//g
    return x,y,x*x-T*y*y


def strip(n,mark):
    while (g:=gcd(n,mark))!=1:
        n//=g
    return n


def frozen():
    C=divide(3**540+5**270+7986363-3**113-5**200,441*39929)
    T=39929*C
    values=((3,1),(37,22),(41,14),(1627,554),(67362697,57403127),
            (114399845016951322909879911366867541743002035181,
             62116241460059386400502626236697586857177715760))
    assert isqrt(T)**2<T and all((r*r-T)%p==0 for p,r in values)
    cuts=((644,20267),(695,564))
    p0,p1=[convergent(T,*decode_address(k,values),i) for k,i in cuts]
    m,n=p0[2],-p1[2]
    assert m>0 and n>0 and m%2==n%3==0 and isqrt(m*n)**2!=m*n
    r0=-p0[0]*pow(p0[1],-1,m)%m
    r1=-p1[0]*pow(p1[1],-1,n)%n
    g=gcd(3*m,2*n)
    w=g//gcd(g,6*(r0+r1))
    assert w==41428058655
    delta=6*w*(r0+r1)
    v=m*(divide(delta,g)*pow(divide(3*m,g),-1,divide(2*n,g))%divide(2*n,g))
    vprime=divide(delta-3*v,2)
    assert vprime%n==0
    h=lcm(m//2,n//3)
    d=m//2+n//3
    U=v-2*w*r0-m//2+n//3
    D=4*T*w*w
    assert 2*(min(U%(2*h),-U%(2*h))-d)>D+1
    assert 3*(v-2*w*r0)+2*(vprime-3*w*r1)==0

    def quadratic(const,num,den):
        coeff=((2*h)**2,4*h*const,const*const-D)
        row=tuple(divide(num*z,den) for z in coeff)
        assert gcd(*row)==1
        return row

    P=quadratic(U-d,1,12*w*m)
    Q=quadratic(U+d,3,4*w*n)
    a,b,c=P
    A,B,Cq=Q
    sylvester=((a,b,c,0),(0,a,b,c),(A,B,Cq,0),(0,A,B,Cq))
    res=0
    for perm in permutations(range(4)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        res+=sign*prod(sylvester[i][perm[i]] for i in range(4))
    lead=gcd(a,A)
    K=strip(abs(res),lead)*strip(gcd(lead,b*Cq-B*c),gcd(b,B))
    A0=strip(gcd(K,d),3*5*79)
    B0=strip(gcd(K,d*d-D),3*5*79)
    assert K==3*5*79*A0*A0*B0
    assert gcd(A0,B0)==gcd(A0*B0,3*5*79)==1
    assert gcd(A0*B0,2*T*w)==1 and gcd(K,C)==1
    assert gcd(*Q[:2])%32==16
    N=divide(gcd(*Q[:2]),16)
    assert a%61==b%61==0 and gcd(K,61*N)==1
    assert jacobi(c,61)==-1 and jacobi(Cq,N)==1
    assert tuple(x.bit_length() for x in (abs(res),K,A0,B0,N))==(3889,1949,402,1135,396)

    published={}
    for stmt in parse((HERE/"check.py").read_bytes()).body:
        if isinstance(stmt,Assign) and len(stmt.targets)==1 and isinstance(stmt.targets[0],Name):
            name=stmt.targets[0].id
            if name in ("A","L","N"):
                published[name]=literal_eval(stmt.value)
    assert (A0,divide(d,w),N)==(published["A"],published["L"],published["N"])
    assert B0==divide(published["L"]**2-4*T,10665)
    print("Rebuilt both anchor addresses, exact quartics and Sylvester support; bit lengths:",
          C.bit_length(),A0.bit_length(),B0.bit_length(),N.bit_length())
    return C,T,A0,B0,N


def order_certificate(n,known_factors,proven):
    F=1
    for p in known_factors:
        assert p in proven and (n-1)%p==0
        power=p
        while (n-1)%(power*p)==0:
            power*=p
        F*=power
        assert any(gcd(pow(a,(n-1)//p,n)-1,n)==1 and pow(a,n-1,n)==1 for a in range(2,64))
    assert F**3>n and (n-1)%F==0
    if F*F<=n:
        total_product,total_sum=divmod((n-1)//F,F)
        delta=total_sum*total_sum-4*total_product
        assert delta<0 or isqrt(delta)**2!=delta
    proven.add(n)


def sqrt_mod(x,n):
    x%=n
    assert gcd(x,n)==1 and pow(x,(n-1)//2,n)==1
    # Tonelli-Shanks, with the result used only after checking its square.
    j=(n-1)&-(n-1)
    odd=(n-1)//j
    g=next(u for u in range(2,256) if pow(u,(n-1)//2,n)==n-1)
    root,quotient,correction=pow(x,(odd+1)//2,n),pow(x,odd,n),pow(g,odd,n)
    while quotient!=1:
        step=1
        while step<j and pow(quotient,step,n)!=1:
            step*=2
        assert step<j
        fix=pow(correction,j//(2*step),n)
        root=root*fix%n
        quotient=quotient*fix*fix%n
        correction=fix*fix%n
        j=step
    assert root*root%n==x
    return root


def curve_mul(a,n,scalar,P):
    def add(P,Q):
        if P is None or Q is None:
            return P if Q is None else Q
        x,y=P
        u,v=Q
        if x==u and (y+v)%n==0:
            return None
        if x==u:
            assert y==v
            num,den=3*x*x+a,2*y
        else:
            num,den=v-y,u-x
        assert gcd(den,n)==1
        slope=num*pow(den,-1,n)%n
        X=(slope*slope-x-u)%n
        return X,(slope*(x-X)-y)%n

    out=None
    while scalar:
        if scalar&1:
            out=add(out,P)
        scalar>>=1
        if scalar:
            P=add(P,P)
    return out


def ecpp_rows():
    raw=decompress(b85decode(b"".join((HERE/"B_ecpp.b85").read_bytes().split())))
    assert sha256(raw).hexdigest()=="e39c95916e83b2622749d90b77c850d348ce8b710fc1abbd3a137d8bf19da62e"
    values=[]
    i=0
    while i<len(raw):
        n,scale=0,1
        while True:
            digit=raw[i]
            i+=1
            n+=(digit%128)*scale
            if digit<128:
                break
            scale*=128
        values.append((n>>1)^(-(n&1)))
    assert len(values)==215
    return zip(*(iter(values),)*5,strict=True)


def primality(C,T,A,B,N):
    p,u,r=11265730327297,435350268697,3539
    q,R=divide(A,p),divide(B,u*r)
    assert (q.bit_length(),R.bit_length())==(359,1085)
    proven={2,3,5,11,61,79,557,r,12591767,202277,35747051,422215957,4889639899}
    assert all(trial(n) for n in proven)
    H=66689722406635564919
    J=26803213782076803194751774727367011363822409182355511811938834203575808894963
    leaf=453215838933130453
    for x,ps in ((p,(4889639899,)),(u,(557,202277,)),(H,(2,11,12591767)),
                 (822433618208387,(422215957,)),(J,(2,822433618208387,H)),
                 (q,(J,)),(921170404335631,(35747051,)),(leaf,(921170404335631,))):
        order_certificate(x,ps,proven)
    chain=[]
    n=R
    for trace,cofactor,j,d,x in ecpp_rows():
        assert trace**2<4*n and cofactor>0
        ell=divide(n+1-trace,cofactor)
        assert (isqrt(isqrt(n))+2)**2<ell<n
        chain.append((n,ell,cofactor,j,d,x%n))
        n=ell
    assert n==leaf and len(chain)==43
    for n,ell,cofactor,j,d,x in reversed(chain):
        assert ell in proven
        if j==0:
            a,b=0,d
        elif j==1728:
            a,b=d,0
        else:
            k=j*pow(1728-j,-1,n)%n
            a,b=3*k*d*d%n,2*k*d**3%n
        assert gcd(4*a**3+27*b*b,n)==1
        y=sqrt_mod(x*x*x+a*x+b,n)
        Q=curve_mul(a,n,cofactor,(x,y))
        assert Q is not None and curve_mul(a,n,ell,Q) is None
        proven.add(n)
    assert [(jacobi(T,x),jacobi(-6,x)) for x in (p,q)]==[(-1,1),(1,-1)]
    words=[(jacobi(x,61),jacobi(x,N)) for x in (3,5,79,p,q,r,u,R)]
    assert words==[(1,1),(1,1),(-1,-1),(-1,-1),(-1,-1),(1,1),(1,1),(1,1)]
    assert all(a*b==1 for a,b in words)
    assert gcd(3*5*79*A*B,C)==1
    print("Verified 43 exact ECPP stages bottom-up with separate scalar multiplication; leaf bits:",leaf.bit_length())
    print("Actual eight character pairs:",words)


if __name__=="__main__":
    primality(*frozen())
