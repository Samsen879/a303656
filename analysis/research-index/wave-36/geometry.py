"""Exact independent enumeration and signed transport controls for #1086/#1089."""
from collections import Counter
from fractions import Fraction as F
from math import comb,isqrt
import json

N=3**540+5**270+7986363-3**113-5**200
S=39929
n,rem=divmod(N,441)
assert not rem and n%S==0 and n%(S*S)
assert S==100**2+173**2 and all(S%p for p in range(2,isqrt(S)+1))
M,T=3**64,2**16
R=isqrt(n)
step=125*M
ell=R-step*T+1
c,d=-19929,34600

def require(v,description):
    if not v:
        raise ValueError(description)

def emit(name,v):
    print(name,json.dumps(v,sort_keys=True))

def root(a,p,depth,r):
    # Digit enumeration, including the step at p=39929 used by the controls.
    b=p
    require((r*r-a)%p==0,'valid seed')
    for _ in range(1,depth):
        next_b=b*p
        candidates=[r+z*b for z in range(p) if ((r+z*b)**2-a)%next_b==0]
        r,=candidates
        b=next_b
    return r

def crt(a,m,b,q):
    return (a*q*pow(q,-1,m)+b*m*pow(m,-1,q))%(m*q),m*q

r5=[a for a in range(125) if (n-a*a)%125 in (25,100)]
require(r5==[1,26,99,124],'exact mod125 gate')
starts=[ell+(crt(3,M,a,125)[0]-ell)%step for a in r5]
for first in starts:
    require(first-step<ell<=first<=first+(T-1)*step<=R<first+T*step,'inclusive endpoints')
    counts=Counter(((first-3)//M+125*j)%3**7 for j in range(T))
    require(len(counts)==2187 and set(counts.values())=={29,30},'actual descendant coverage')

lo_x,hi_x=min(starts),max(starts)+step*(T-1)
center=lo_x+M*((hi_x-lo_x)//(2*M))
K=max((center-lo_x)//M,(hi_x-center)//M)

def polynomial(a,x,s,Q,b0,degree):
    require((a-x*x-b0*b0)%Q==0,'polynomial anchor')
    values=[b0]
    unit=pow(2*b0,-1,Q)
    for i in range(1,degree+1):
        target=-2*x*s if i==1 else -s*s if i==2 else 0
        b=(target-sum(values[j]*values[i-j] for j in range(1,i)))*unit%Q
        values.append(b)
    require(all(b%s**i==0 for i,b in enumerate(values)) if s==M else True,'parent step divisibility')
    return values

def brute(a,degree,q,desc=False):
    Q=M**(degree+1)
    b=polynomial(a,center,M,Q,root(a-center*center,3,64*(degree+1),1),degree)
    if desc:
        m=3**7
        for h in range(m):
            g=[m**i*sum(comb(j,i)*b[j]*h**(j-i) for j in range(i,degree+1))%Q
               for i in range(degree+1)]
            direct=polynomial(a,center+M*h,M*m,Q,g[0],degree)
            require(g==direct and g[0]%3==1,'descendant coefficients')
    y0=a-hi_x*hi_x
    ymin=isqrt(y0)+(isqrt(y0)**2!=y0)
    ymax=isqrt(a-lo_x*lo_x)
    require(0<=q*ymin<=q*ymax<Q,'safe multiplication of the real ordinate')
    w=[(q*x+Q//2)%Q-Q//2 for x in b]
    counts=[]
    candidates=[]
    hits=[]
    for x in starts:
        k0=(x-center)//M
        lane=[]
        for s in (1,-1):
            offsets=[s*w[i]*K**i for i in range(2,degree+1,2)]
            odd=sum(abs(w[i])*K**i for i in range(3,degree+1,2))
            low=q*ymin-sum(max(0,v) for v in offsets)-odd
            high=q*ymax-sum(min(0,v) for v in offsets)+odd
            require(0<=high-low<Q-1,'one wrapped affine interval')
            current=(s*q*(b[0]+b[1]*k0)-low)%Q
            stride=s*q*b[1]*125%Q
            count=0
            for j in range(T):
                if current<=high-low:
                    count+=1
                    k=k0+125*j
                    X=center+M*k
                    v=0
                    for z in reversed(b):
                        v=(v*k+z)%Q
                    Y=s*v%Q
                    if ymin<=Y<=ymax:
                        require((X*X+Y*Y-a)%Q==0,'exact modular candidate')
                        candidates.append((X,Y))
                        if X*X+Y*Y==a:
                            hits.append((X,Y))
                current+=stride
                if current>=Q:
                    current-=Q
            lane.append(count)
        counts.append(lane)
    return counts,candidates,hits

def numer(x,y,g):
    return -c*x-g*d*y,g*d*x-c*y

def rotate(x,y,g):
    a,b=numer(x,y,g)
    require(a%S==b%S==0,'both rotation numerators integral')
    return a//S,b//S

def oriented(x,y,g):
    return (100*x+g*173*y)%S==(100*y-g*173*x)%S==0

def in_strip(X,Y,g):
    return S*ell<=numer(X,Y,-g)[0]<=S*R

def main():
    Q=M**5
    K0=125*T//2
    H0=isqrt(n-ell*ell)
    A2=isqrt(isqrt(4*Q//(3*H0*K0)))
    A3,A4=K0*A2,K0*K0*A2
    product=A2*A3*A4
    require(K<=K0 and product*H0<Q and
            F(product*H0+1,Q)+F(K0**2,A2)+F(2*K0**3,A3)+F(K0**4,A4)<F(1,80),
            'literal Dirichlet width guarantee')
    cubic=brute(n,3,3122062313365210187902401466197848426)
    quartic=brute(n,4,5920509542049825576035194755800606321077218881392315966982375635344,True)
    require(cubic[0]==[[831,830],[832,830],[833,832],[834,833]],'cubic indices')
    require(quartic==([[309,309],[309,308],[308,309],[310,311]],[],[]),'quartic indices and zero modular/exact hits')
    emit('parent',dict(x_min=ell,x_max=R,parent_modulus=M,descendants=2187,addresses=4*T,
                       cubic=sum(map(sum,cubic[0])),quartic=sum(map(sum,quartic[0])),modular_hits=0,apriori_width_lt_1_over_80=True))

    require(c*c+d*d==S*S and d%25==0 and c%5 and S%5,'rotation and valuation invariance')
    bound=isqrt(n-ell*ell)+1
    require((-c)*ell>d*bound and d*ell>-c*bound and 5*((-c)*R+d*bound)<3*S*R,'strict oriented sectors')
    u=root(n-9,3,64,1)
    inverse=pow(S,-1,M)
    labels={(g,s):tuple(z*inverse%M for z in numer(3,s*u,g)) for g in (1,-1) for s in (1,-1)}
    require(len(set(labels.values()))==4 and len({v[0] for v in labels.values()})==2,'four joint labels')
    guards=[]
    posmult={1:(2366614618940240962608644468503454660208192988206643080130690922731,1464),
             -1:(19802073680158543521977937459525364405545470418997228293770777505373,2071)}
    x=starts[0]+(T-1)*step
    A=n-x*x
    yp=next(y for y in range(isqrt(A)+1,isqrt(A)+376) if y%3 and (y*y-A)%125==0)
    n0=x*x+yp*yp
    qr=24203976073268224937509917089812999134413941898218862041013243801331
    cb,mb,hb=brute(n0,4,qr)
    require(n0>n and isqrt(n0)==R and n0%125==n%125 and yp%5==0 and yp%25
            and sum(map(sum,cb))==2359 and mb==hb==[(x,yp)],'independent #1086 positive')
    emit('parent nearby control',dict(affine_candidates=2359,hit=1,literal=False))
    for g,(q,count) in posmult.items():
        p5=next(j for j in range(125) if (A-j*j)%125==0)
        y,m=crt(root(A,3,64,1),M,p5,125)
        y,m=crt(y,m,root(A,S,2,g*173*x*pow(100,-1,S)%S),S*S)
        y+=m*((isqrt(A)-y)//m+1)
        npos=x*x+y*y
        require(npos>n and isqrt(npos)==R and (npos-n)%m==0,'nearby positive, never literal n')
        rows,cands,hits=brute(npos,4,q)
        require(sum(map(sum,rows))==count and cands==hits==[(x,y)],'full brute nearby positive')
        for s in (1,-1):
            sig=g*s
            X,Y=rotate(x,s*y,sig)
            require(labels[sig,s]==(X%M,Y%M) and oriented(X,Y,-sig)
                    and not oriented(X,Y,sig) and rotate(X,Y,-sig)==(x,s*y)
                    and 0<5*X<3*R and sig*Y>0 and Y%5==0 and Y%25
                    and X*X+Y*Y==npos and in_strip(X,Y,sig),'both signed target images')
        X,Y=rotate(x,y,g)
        # Nearby arithmetic controls each remove only one transport guard; norms differ from n.
        delta=-g*125*S
        yy=Y+delta
        rx,_=rotate(X,yy,-g)
        require(in_strip(X,yy,g) and oriented(X,yy,-g) and yy%5==0 and yy%25 and
                X%M==labels[g,1][0] and yy%M!=labels[g,1][1] and rx%M!=3,'Y-residue guard')
        xx2,yy2=rotate(x+step*S,y,g)
        require(oriented(xx2,yy2,-g) and (xx2%M,yy2%M)==labels[g,1] and yy2%5==0 and yy2%25
                and not in_strip(xx2,yy2,g),'inverse-strip guard')

        require(Y%S,'positive endpoint has unit Y at split prime')
        wrong_X=-g*173*Y*pow(100,-1,S)%S
        jump=(X-wrong_X)*pow(step,-1,S)%S
        require(jump>0,'wrong orientation requires nonzero translation')
        options=[X-step*(jump+i*S) for i in range(2)]
        xx=next(xp for xp in options if (xp*xp+Y*Y)%(S*S))
        require(oriented(xx,Y,g) and not oriented(xx,Y,-g) and in_strip(xx,Y,g)
                and (xx%M,Y%M)==labels[g,1] and Y%5==0 and Y%25
                and any(t%S for t in numer(xx,Y,-g)),'orientation guard and fractional inverse')
        require(all(v!=n and v%S==0 and v%(S*S)
                    for v in (X*X+yy*yy,xx2*xx2+yy2*yy2,xx*xx+Y*Y)),'guards on nonliteral norms with v_S=1')
        guards.append(dict(source_orientation=g,affine_hits=count,true_nearby=1,
                           drops_distinguished=['Y_residue','inverse_strip','orientation']))
    emit('transport',dict(labels={str(k):v for k,v in labels.items()},positive_controls=guards))

if __name__=='__main__':
    main()
