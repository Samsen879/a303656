#!/usr/bin/env python3
"""Directed dyadic interval attempt and exact resource bounds for fixed #768."""
from fractions import Fraction
from math import isqrt, prod

C,U,W = 20186395111860173428050,696150,156026934144900
P = prod((103,127,131,151))
G = 72*P*P
K = C-U*(P+1)//2
M = 64*27*P*23**2
CLOCKS = (M, M*47**3)


def binary_order(x):
    n,e=x
    return n.bit_length()-1+e


class Directed:
    """Each endpoint is a nonnegative mantissa times an exact power of two."""
    def __init__(self,p):
        self.p=p

    def rounded(self,n,e,up):
        assert n>=0
        if n == 0:
            return 0,0
        d=n.bit_length()-self.p
        if d<=0:
            return n<<(-d),e+d
        q,r=divmod(n,1<<d)
        q+=bool(up and r)
        if q.bit_length()>self.p:
            return q>>1,e+d+1
        return q,e+d

    def constant(self,n):
        return self.rounded(n,0,False),self.rounded(n,0,True)

    @staticmethod
    def on_grid(x,e,up):
        n,d=x
        if not n:
            return 0
        shift=d-e
        if shift>=0:
            return n<<shift
        if -shift>=n.bit_length():
            return int(up)
        a,b=divmod(n,1<<(-shift))
        return a+int(up and b!=0)

    def combin(self,x,y,negative,up):
        e=max(x[1] if x[0] else y[1],y[1] if y[0] else x[1])-2
        a=self.on_grid(x,e,up)
        b=self.on_grid(y,e,not up if negative else up)
        return self.rounded(a-b if negative else a+b,e,up)

    def add(self,X,Y):
        return tuple(self.combin(x,y,False,up) for up,x,y in zip((False,True),X,Y))

    def sub(self,X,Y):
        return tuple(self.combin(x,y,True,up) for up,x,y in zip((False,True),X,Y[::-1]))

    def mul(self,X,Y):
        return tuple(self.rounded(x[0]*y[0],x[1]+y[1],up)
                     for up,x,y in zip((False,True),X,Y))

    def pow(self,a,n):
        x=self.constant(a)
        y=self.constant(1)
        while n:
            if n&1:
                y=self.mul(y,x)
            n//=2
            if n:
                x=self.mul(x,x)
        return y

    def div_int(self,X,d):
        k=d.bit_length()+2
        out=[]
        for up,(n,e) in zip((False,True),X):
            q,r=divmod(n<<k,d)
            out.append(self.rounded(q+bool(up and r),e-k,up))
        return tuple(out)

    def sqrt(self,X):
        out=[]
        k=self.p//2+2
        for up,(n,e) in zip((False,True),X):
            if e&1:
                n<<=1
                e-=1
            n<<=2*k
            q=isqrt(n)
            out.append(self.rounded(q+bool(up and q*q!=n),e//2-k,up))
        return tuple(out)


def width_exponent(X):
    ((a,e),(b,f))=X
    if a==b and e==f:
        return None
    h=min(e,f)
    return binary_order(((b<<(f-h))-(a<<(e-h)),h))


def lower_endpoint_interval(bits,C0,U0,W0,K0,G0):
    d=Directed(bits)
    p3=d.pow(3,K0+U0)
    p3lo=d.pow(3,K0)
    p5=d.pow(5,U0)
    t=d.div_int(d.sub(d.sub(p3,p3lo),d.sub(d.pow(5,U0+W0),p5)),G0)
    delta=d.div_int(d.add(d.sub(d.pow(3,C0),p3),d.sub(d.pow(5,C0),p5)),G0)
    base=d.sub(d.add(t,d.mul(d.constant(2),d.sqrt(delta))),d.constant(1))
    return d.sqrt(base)


def log2_bounds(n):
    def series(x):
        z=(x-1)/(x+1)
        k=64
        a=2*sum(z**(2*j+1)/(2*j+1) for j in range(k))
        return a,a+2*z**(2*k+1)/((2*k+1)*(1-z*z))
    h=n.bit_length()-1
    a,b=series(Fraction(n,1<<h))
    l,u=series(Fraction(2))
    return h+a/u,h+b/l


def floor(x):
    return x.numerator//x.denominator


def resource():
    a,b=log2_bounds(3)
    c,d=log2_bounds(5)
    g,h=log2_bounds(G)
    # Proven in AUDIT.md: perturbation to both half-logs is <1/20.
    scale=1<<200
    assert U>300 and C-U>1000 and 2*(U+W)<K-1 and K>1000 and 6*K>5*C
    assert 5**1000>scale*3**1000
    assert 243**1000> 2*G*(2*scale)**2*125**1000
    assert 2*(scale-1)**10>scale**10 and (scale+1)**10<2*scale**10
    L=(Fraction(K+U,2)*a-h/2-Fraction(1,20),
       Fraction(K+U,2)*b-g/2+Fraction(1,20))
    D=(Fraction(C,2)*c-h/2-Fraction(1,20),
       Fraction(C,2)*d-g/2+Fraction(1,20))
    lc,dc=floor(L[0]),floor(D[0])
    assert lc==floor(L[1])==15997339567143807659843
    assert dc==floor(D[1])==23435678972362528121868
    assert lc+Fraction(1,4)<L[0]<L[1]<lc+Fraction(3,4)
    lo,hi=C*c,C*d
    assert floor(lo)==floor(hi)
    size_5=floor(lo)+1
    assert size_5==46871357944725056243800
    print("floor binary logs L0,d:",lc,dc)
    print("stored exact 5^C bits, bytes:",size_5,(size_5+7)//8)
    for B in CLOCKS:
        bits=lc+1-(B.bit_length()-1)
        print("period",B,"first-floor single dyadic interval precision at least",bits,
              "bits; mantissa bytes at least",(bits+7)//8)
    # Irrationality means the enclosing rounded dyadics cannot coincide.
    d23=(sum(pow(p,C,23*G) for p in (3,5))-pow(3,K+U,23*G)
         -pow(5,U,23*G))%(23*G)
    q,r=divmod(d23,G)
    assert not r and q==17 and pow(q,11,23)==22
    print("delta mod 23 = 17 is nonsquare")
    print("sufficient absolute-width exponent at L0:",lc+dc+7)
    for B,l in zip(CLOCKS,(178906780665668,5745287388780627716)):
        assert 3**1000 > 10**4*B*B*G
        assert 5**1000 > 2*10**6*B*B*3**1000
        assert 243**1000 > 20000*G*125**1000
        assert 25**1000 > 4*10**4*G*B**6*3**1000
        h2 = (pow(3,C,3*G)+pow(5,C,3*G)-pow(3,K,3*G)-pow(5,U+W,3*G))%(3*G)
        z,rem=divmod(h2,G)
        assert rem==0 and (z-l*l)%3==2
        _,bu=log2_bounds(B)
        Yhi=bu/2+Fraction(K+U,4)*b-g/4+2
        ey=floor(Yhi)+1
        print("period",B,"Y first root < 2^",ey,
              "sufficient absolute-width exponent at Y:",ey+dc+6)
    return lc


def exact_compare(x,y):
    (a,e),(b,f)=x,y
    if e>=f:
        return (a<<(e-f))-b
    return a-(b<<(f-e))


def control():
    # Scaled integer-exponent fixture read exactly as a nested integer square root.
    C0,U0,W0,K0,G0=72,4,3,64,9
    T=Fraction(3**(K0+U0)-3**K0-5**(U0+W0)+5**U0,G0)
    delta=Fraction(3**C0+5**C0-3**(K0+U0)-5**U0,G0)
    # A rational polynomial sign isolates the true radical around its ball.
    def poly(endpoint):
        a,e=endpoint
        z=Fraction(a)*Fraction(2)**e
        assert z*z>=T-1
        return (z*z-T+1)**2-4*delta
    box1=lower_endpoint_interval(32,C0,U0,W0,K0,G0)
    box2=lower_endpoint_interval(120,C0,U0,W0,K0,G0)
    for lo,hi in (box1,box2):
        assert poly(lo)<0<poly(hi)
    assert exact_compare(box1[0],box2[0])<0 and exact_compare(box2[1],box1[1])<0
    print("bounded interval fixture: exact polynomial sign brackets and contraction")


def run():
    e=resource()
    control()
    prior=None
    for p in (128,512,2048,8192,32768):
        X=lower_endpoint_interval(p,C,U,W,K,G)
        assert tuple(map(binary_order,X))==(e,e)
        w=width_exponent(X)
        assert w>max(CLOCKS).bit_length()
        if prior is not None:
            assert w<prior
        prior=w
        print("original mantissa",p,"floor log2 enclosure width",w,"unresolved")


if __name__=="__main__":
    run()
