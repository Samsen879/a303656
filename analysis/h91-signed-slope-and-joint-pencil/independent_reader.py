"""Independent standard-library H91 clipping and direct Fourier reader."""
from math import gcd, prod, isqrt
from sys import argv

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g=gcd(E,S)
d,rest=divmod(S,657*275*g)
N=9*d
stock=tuple(q for q in range(13,17924) if d%q==0
            and all(q%u for u in range(2,isqrt(q)+1)))
assert (g,rest,len(stock),prod(stock),gcd(d,330))==(600836544,0,89,d,1)
c=5215595*(E//g)
assert 10*E==1152*c and c%9==2

P=(1,4,-4,-1,1)
Q=(1,-12,12,43,-43,-34,34,10,-10,-1,1)
B={5:(-1,-6,1,2),
   25:(3,51,-145,-629,756,2346,-1688,-4080,1993,3927,-1364,-2261,
       560,799,-136,-170,18,20,-1,-1)}

def D(n,t,two,mu,su):
    a,b=two,t
    for ch in bin(n)[2:]:
        c=su(mu(a,b),t)
        a,b=(c,su(mu(b,b),two)) if ch=='1' else (su(mu(a,a),two),c)
    return a

def ds(n,t,M):
    return D(n,t%M,2,lambda a,b:a*b%M,lambda a,b:(a-b)%M)

def ring(M,tr,norm):
    def mul(x,y):
        a,b=x
        e,f=y
        return (a*e-norm*b*f)%M,(a*f+b*e+tr*b*f)%M
    def sub(x,y):
        return (x[0]-y[0])%M,(x[1]-y[1])%M
    def poly(coeff,t):
        a=(0,0)
        for k in reversed(coeff):
            x,y=mul(a,t)
            a=((x+k)%M,y)
        return a
    return mul,sub,poly

def clip(M,m):
    assert M>0 and m in (5,25)
    A=gcd(M,ds(15*g*d,38,M)-1,ds(1728*d,38,M)-1)
    if A==1:
        return 1
    mu,su,poly=ring(A,-356,49284)
    def pair(j):
        T=D(3*j,(0,1),(2,0),mu,su)
        L=T if m==5 else D(5,T,(2,0),mu,su)
        return tuple(a*a-356*a*b+49284*b*b for a,b in (poly(P,L),poly(Q,T)))
    A=gcd(A,*pair(d))
    for q in stock:
        if A==1:
            break
        j=d//q
        ap,bp=pair(j)
        for z in (ds(1728*j,38,A)-1,ap,bp):
            removed=gcd(A,z)
            A//=removed
            assert gcd(A,removed)==1
    return A

def selected_units(A,m):
    mu,su,poly=ring(A,-356,49284)
    Y=D(3*d,(0,1),(2,0),mu,su)
    I=mu(poly(B[m],Y),poly(Q,Y))
    a,b=mu(I,(0,1))
    root=(2*a-356*b)%A
    assert (root*root+356*root+49284)%A==0
    L=ds(3*d,root,A)
    L=L if m==5 else ds(5,L,A)
    assert poly(P,(L,0))==(0,0)
    assert poly(Q,(ds(3*d,-356-root,A),0))==(0,0)
    inv6=pow(6,-1,A)
    T=(-ds(576,38,A),ds(m,root,A),ds(11,-356-root,A))
    return tuple((3*t*inv6%A, (ds(3*d-1,t,A)-ds(3*d+1,t,A))*inv6%A)
                 for t in T)

def projected(M,units,n,q):
    assert n%q==0 and q%2
    mu,sub,_=ring(M,0,3)
    one=(1,0)
    def power(u,k):
        s=one
        for ch in bin(k)[2:]:
            s=mu(s,s)
            if ch=='1': s=mu(s,u)
        return s
    h,x,y=(power(u,n//q) for u in units)
    assert all(power(u,q)==one for u in (h,x,y))
    hi=(h[0],-h[1]%M)
    assert mu(h,hi)==one
    z,hx,hy=one,one,one
    totals=[((q-1)//2,0)]*2
    for _ in range(1,q):
        z,hx,hy=mu(z,hi),mu(hx,x),mu(hy,y)
        a,b=sub(one,z)
        inv=pow((a*a+3*b*b)%M,-1,M)
        for i,u in enumerate((hx,hy)):
            totals[i]=sub(totals[i],mu(u,(a*inv%M,-b*inv%M)))
    assert totals[0][1]==totals[1][1]==0
    return totals[0][0],totals[1][0]

def reader(M,m,qs):
    assert all(q in (9,*stock) for q in qs)
    A=clip(M,m)
    if A==1:
        return 1,{},{}
    units=selected_units(A,m)
    out={q:projected(A,units,N,q) for q in dict.fromkeys((9,*qs))}
    a,b=out[9]
    lanes={s:gcd(A,(a+b-s)*(a+b-s-9)) for s in (2,5,8)}
    assert prod(lanes.values())==A
    return A,out,lanes

def native():
    cases=((8566145281,2397345321,4706502153,1680348962,337995,38937024,611867520),
           (67763063787851521,3660932877745962,25041164466548384,51647144227538272,
            683977953285,29411051991255,5882210398251))
    A=prod(r[0] for r in cases)
    rows=[]
    for p,s,a,b,o,r,t in cases:
        lam=pow(s+3,2,p)
        assert s*s%p==10 and gcd(p*p,ds(15*g*d,38,p*p)-1)==p
        omega=pow(lam,30*E*d,p)
        eta=(omega-pow(omega,-1,p))%p
        assert eta*eta%p==p-3
        q=[]
        for raw,order in ((-pow(lam,576,p),o),(a,r),(b,t)):
            u=pow(raw,order//261,p)
            if pow(u,87,p)!=omega:
                u=pow(u,-1,p)
            v=pow(u,-1,p)
            q.append(((u+v)*pow(2,-1,p)%p,(u-v)*pow(2*eta,-1,p)%p))
        rows.append(q)
    def crt(col):
        return sum(z*(A//p)*pow(A//p,-1,p) for z,(p,*_) in zip(col,cases))%A
    units=tuple(tuple(crt(col) for col in zip(*x)) for x in zip(*rows))
    labels={q:projected(A,units,261,q) for q in (9,29)}
    view={p:[tuple(x%p for x in labels[q]) for q in (9,29)] for p,*_ in cases}
    assert list(view.values())==[[(7,4),(22,1)],[(7,7),(3,24)]]
    mu,_,_=ring(A,0,3)
    h,x,y=units
    x2=mu(x,x)
    aux=projected(A,(h,mu(mu(x2,x2),x),y),261,9)
    assert [(aux[0]+aux[1])%p%9 for p,*_ in cases]==[3,6]
    p,_,u,v,*_=cases[0]
    a,b=((z+pow(z,-1,p))%p for z in (u,v))
    assert a!=b and (a+b+356)%p==0 and (a*b-49284)%p==0
    def f(t): return t*t+356*t+49284
    a,b=(t+p if f(t)%(p*p)==0 else t for t in (a,b))
    cross=2*a*b+356*(a+b)+2*49284
    assert gcd(p*p,f(a),f(b))==p and gcd(p*p,f(a),f(b),cross)==1
    assert gcd(p*p,f(a),2*f(a))==p
    pstar=1+20736*55*d*4594128
    assert reader(pstar*pstar,5,(9,29))==reader(pstar*pstar,25,(9,29))==(1,{},{})
    print("native direct Fourier, ninth then stock digits:",view)
    print("auxiliary fifth power moves the two ninth reads to 3 and 6")
    print("native distinct-trace marginal gcd p and joint pencil gcd 1")
    print("797-bit progression candidate clips to 1 in both literal blocks")

if __name__=='__main__':
    guard=2*3*5*7*11*19*23*31*275*d
    assert gcd(ds(15*g*d,38,guard)-1,guard)==1
    if len(argv)==1:
        native()
    else:
        print(reader(int(argv[1]),int(argv[2]),tuple(map(int,argv[3:]))))
