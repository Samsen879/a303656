"""Independent exact projected-rank and literal twist checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def projection():
    K=22610
    B,C=3**92378,3**K
    A,S=(B-C)//2,(B+C)//2
    Q=169*A*S
    V=isqrt(2*B*B+25)
    top=isqrt(169*(V*V-B*B))
    step=2*3**(K+1)
    E=(20748,45220,13260,184756,15708,20020,12540)

    coarse={}
    for p,j,want in ((29,3,16),(53,5,36),(1181,2,None),(5501,4,None)):
        m=p*p
        flags=[bool((j&i).bit_count()&1) for i in range(1,8)]
        targets=[pow(3,e,m) for e in E]
        bases=[u for u in range(p)
               if all(((u*u-r)%p==0)==flag for r,flag in zip(targets,flags))]
        us={u+p*v for u in bases for v in range(p)
            if all(((u+p*v)**2-r)%m for r in targets)}
        assert len({u%p for u in us})==2
        ac,sc=A%p,S%p
        u0=next(iter(us))%p
        signs=[sg for sg in (-1,1) if (sc-sg*ac)**2%p==u0*u0%p]
        assert len(signs)==1 and u0
        sg=signs[0]
        squares={x*x%p for x in range(1,p)}
        assert ((-sg*ac*sc*pow(169,-1,p))%p not in squares or
                all((sgn*ac*pow(13,-1,p))%p not in squares for sgn in (-1,1)))
        if want is None:
            continue
        # Exhaust actual lifting pairs, using a^2 rather than the derivative shortcut.
        aa=[(a*a%m,pow(a*a,-1,m)) for a in range(1,m) if a%p]
        N={26*u%m for u in us}
        yes=set()
        for v in range(1,m):
            if v%p==0:
                continue
            l=(169+(S%m*pow(v,-1,m))**2)%m
            r=(169*v*v+(A%m)**2)%m
            if any((l*t+r*w)%m in N for t,w in aa):
                yes.add(v)
        coarse[p]={v%p for v in yes}
        assert len(coarse[p])==want and len(yes)==p*want

    unfiltered, kept=[],[]
    for start,width in ((top//5+3,96*step),(7*top//11+1,49*step)):
        uc,kc=[],[]
        for neg,high in ((True,False),(True,True),(False,False),(False,True)):
            lo,hi=start,start+width-1
            if neg==high:
                lo,hi=-hi,-lo
            stride=step*(13**3 if high else 1)
            z=((lo+isqrt(lo*lo+4*Q))//(2*stride))*stride
            while z*(z-lo)<Q:
                z+=stride
            n0=n1=0
            while z*(z-hi)<=Q:
                j=z//stride
                if j%13 and j%3**(K-1) and j%8 in (1,3,4,5,7):
                    n0+=1
                    valid=True
                    for p,mask in coarse.items():
                        w=z%p
                        valid &= w!=0 and ((w*pow(169,-1,p) if high else
                                            (A%p)*(S%p)*pow(w,-1,p))%p in mask)
                    if valid:
                        assert Q%z
                        n1+=1
                z+=stride
            uc.append(n0)
            kc.append(n1)
        unfiltered.append(uc)
        kept.append(kc)
    assert kept==[[12,0,7,0],[11,0,2,0]]
    n0=[sum(row[n]+row[n+1] for row in unfiltered) for n in (0,2)]
    assert n0==[55,28], (unfiltered,n0)
    for a,u,want in ((639,349,[6]),(668,523,[])):
        m=841
        d=656*pow(a,-1,m)%m
        s=655*pow(a,-1,m)%m
        t=509*pow(d,-1,m)%m
        assert s*t%m==289
        assert (169*(a*a+d*d)+s*s+t*t-26*u)%m==0
        assert [i for i,e in enumerate(E,1) if (u*u-pow(3,e,m))%m==0]==want
        assert a%29==1
    print("direct lift enumeration: ranks 55,28 -> 23,9; all 32 divisions fail; same-limb contrast")


def twists():
    w=145136801226917022041956472894336429954
    a,b,c=11000*w*w+35600*w-15989,40000*w*w-492800,-640000
    I,J=a*a-3*b,9*a*b-2*a**3-27*c
    delta=(4*I**3-J**2)//27
    M=(391600*w+782401)//3
    G,J0=delta//(2**12*3**2*5**6),abs(J)//2

    def g(x):
        return ((x+a)*x+b)*x+c

    def red(x,p):
        x=F(x)
        return x.numerator*pow(x.denominator,-1,p)%p

    def crt(rows):
        rows=list(rows)
        Q=prod(m for _,m in rows)
        return sum(r*(Q//m)*pow(Q//m,-1,m) for r,m in rows)%Q

    s,u=F(-a,3),F(-40,11)
    z1=1331*b-9680*a+52800
    def Z(h):
        z=F(1331,M)*g(u+M*h)
        assert z.denominator==1
        return z.numerator
    assert g(s)==F(-J,27) and Z(0)==4800
    assert Z(1)-Z(0)==z1+(1331*a-14520)*M+1331*M*M
    k=crt(((2,8),((-Z(1)*pow(3,-1,J0)-1)*pow(9*I,-1,J0),J0),
           (0,5*M*241),(2*pow(3*I,-1,G),G),(2,11)))
    t=1+9*I*k-27*J*J*k**3
    r=s+J*k
    assert g(r)==t*g(s)
    assert gcd(t,delta)==gcd(t,3*11*M)==1
    assert t%(433**2)==391*433 and k%433==353

    def block(target):
        h=crt(((0,2**7*3**2*5**3),(1,J0),((-3*t-4800)*pow(z1,-1,M),M),
               (0,G),(23137,241**3),(red((target-u)/M,t*t),t*t)))
        z=Z(h)
        assert z%(3*t)==0
        return u+M*h,-z//(3*t)
    x,old=block(r)
    assert old%433==405 and pow(405,216,433)==432
    deriv=3*r*r+2*a*r+b
    assert gcd(red(deriv,abs(t)),t)==1
    lift=red((F(-3*M,1331)-g(s))/deriv,abs(t))
    y,new=block(r+t*lift)
    assert new%abs(t)==1 and new%17==12
    assert red(g(x),2473)==0 and red(g(y),2473)!=0
    assert pow(new%17,8,17)==16
    assert delta%17 and J%17 and (11*M)%17
    pts=[]
    for scale in (J,11*M):
        # Direct (x,y) enumeration in the scaled-root monic twist.
        count=1+sum((y*y-(x**3+a*scale*x*x+b*scale**2*x+c*scale**3))%17==0
                    for x,y in product(range(17),repeat=2))
        assert red(F(1,scale),17)
        pts.append(count)
    assert pts==[23,13]
    print("independent CRT block digit, unramified derivative, and twist point counts 23,13")


if __name__=="__main__":
    projection()
    twists()
