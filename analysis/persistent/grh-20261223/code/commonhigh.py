"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonhigh.py | cmp - code/receipts/commonhigh.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb, gcd, isqrt, lcm, prod
from itertools import product
from pathlib import Path
from runpy import run_path

c = run_path(str(Path(__file__).with_name("commonpair.py")))
fk, factors, divisors, I, JI, exp_bounds = (
    c[k] for k in ("fk", "factors", "divisors", "I", "JI", "exp_bounds")
)


def constants():
    assert exp_bounds(".693")[1] < 2 < exp_bounds(".694")[0]
    assert exp_bounds("1.993")[0] > F(22, 3)
    assert exp_bounds(".25")[1] < F("1.3")
    assert exp_bounds(1)[1] < F("2.72")
    h=128
    assert exp_bounds(5)[0]**5>1000*h*(h+2)
    assert F(".694")/F(".8")+F(".001")<F(".9")
    assert 1+F(".9")/F(".693")<3
    assert 1+h/F(".693")<2*h
    assert h*32<2**h
    assert F(24,h)-F("1.3")<-1
    assert F(16,h)-F("3.1")<-F(".5")
    assert F(64,3)*2*80*2*F("2.72")<2**15
    assert 2**h>2*h*(14+9*(h+1))
    assert h>184*F(".694")
    assert 3*183>500
    h=5000
    assert exp_bounds(5)[0]*exp_bounds(4)[0]>h
    assert 1-F(4*9,h)>F(".992")
    assert exp_bounds("4.35")[0]**2>h
    assert 1-4*F("8.7")/h>F(".993")
    z=F(4,h)
    assert z==F(".0008")
    assert F(".332")-F(".331")>z
    for mult,lo,hi,cap in [(2,".084",".12",".375"),(3,".056",".076",".42")]:
        assert F(lo)*mult>F(1,6)
        assert F(".5")-F(hi)-F(".4")/h>F(cap)+z
    for power,theta,cap in [(2,".548",".41"),(16,".492",".475")]:
        assert (1+(1-F(1,h))*(1-F(1,power)))*F(theta)>2*F(cap)+z
    assert F(".993")*F(".30")+F(".49")>2*F(".385")+z
    assert F(".993")*F(".43")>F(".42")+z
    assert F(".993")*F(".66999")/2>F(".33")+z
    print("first selection: H=128, H=5000, nine support tests OK")

    h=2**512
    R0=2**400
    assert (R0+512)*2**111<=h
    assert 32*(R0+512)+1 < h**4
    assert 48*(F(1,2**111)+F(1,2**55))<F(".00001")
    assert 33*F(1,2**111)*(1+1/F(".693"))<F(".00001")
    assert F(".48")+F(1,128)<F(".49")
    assert 2*F(1,128)+2*F(1,1024)+F(".48")+F(".0001")<F(".5")
    assert 384*8*h**4<h**5<2**(6*512) and 6*512<h
    assert F("2.02")*6>F("5.95")+F("8.75")*F(".701")
    assert F("2.42")*(F("2.02")*(3+F(4,27))+F(".70")/27)<16
    assert F(3,2)/F(".693")<F("2.2")
    assert F(13,7)**8 < 3**5
    assert (1+513+5*2**512)<2**515
    assert (2**514+22)*512 < h**3
    assert 4*2**384+52+8<2**390
    assert 82*1024*4**1024+82*2**387*2<2**2100
    assert 16*F(".693")>F("11.08")
    assert F(".08")*R0 > 2**390
    assert 2*F("2.72")*1000**2+1<2**23
    assert F(".016")+F(".001")<F(".11")
    assert 51+3*512+2*6<F(".0001")*h
    assert 2/(1-F("1.3")/2)<20
    assert F(4,3)*4*2**10*20*2**10<2**28
    eta=F(".0001")
    exponent= -3+eta+(1+eta)*F("1.993")-F(".25")+3*eta+F(28,h)
    assert exponent < -F("1.255")
    assert (F(".0009")+F(".24")-F("1.255")-1+eta)/2==-F("1.007")
    assert F(".007")*(h-1)>1000+10
    assert (h-1)**3>2**1500
    assert sum(F(1,2**i) for i in (500,1000,1500))<F(1,2**400)
    print("angular/support constants OK, (5831) exponent upper x10^5",
          (exponent*10**5).__ceil__())
    for cnum,lim in [(F(".317"),7),(F(".285"),2)]:
        gamma=F(".4999")-F("1.5")*cnum
        assert gamma>=F(".0244")
        assert (cnum/2+F(".000001"))/gamma < lim
        assert cnum/2+gamma>F(1,6)
    for cnum,lim in [(F(".317"),4),(F(".2999"),2)]:
        assert (F(".4999")-cnum)/(F(".9998")-3*cnum) < lim
        assert F(".5")-cnum+F(".4999")-cnum>cnum+F(".0001")
    print("remaining shape boundaries OK")


def extended_constants():
    for N in (128,129,192,255,256,300,511,512,600,1024,2048,4096):
        h=2**(4*N)
        R=2**(3*N+16)+4*N
        upper=F(1,3)-F(2,N)
        beta=F(1,6)-F(5,6*N)
        delta=F(1,16*N)
        u=F(1,256*N)
        if N==600:
            assert beta==F(119,720) and upper==F(".33")
        assert R*2**(N-17)<=h and (32*R+1)<h**4
        assert h>4/u
        assert 3*beta+F(1,N)==F(".5")-F(3,2*N)
        assert 3*beta+F(2,N)+F(2,8*N)==F(".5")-F(1,4*N)
        assert (2**(4*N+2)+22)*4*N<h**3
        assert 82*8*N*4**(8*N)+164*2**(3*N+3)<=2**(17*N)
        assert 3*N+10<=8*R and 2**(3*N+6)*100<R
        assert 2*(beta-delta)-upper==F(5,24*N)>4/h
        assert 2*F("2.72")*(16*N)**2+1<2**11*N**2
        assert (27+7*4*N)*10000<h
        assert F(".006")*(h-1)>1012 and (h-1)**2>2**1010
        assert beta>upper/2+u
        assert F(".5")-upper-4*u>F(1,6)
        assert F(".5")-upper/2-u-1/F(h)>upper+4/F(h)
        assert 1-2*upper-4*u-1/F(h)>upper+4/F(h)
        assert (F(".285")/2+u)/(F(".5")-F("1.5")*F(".285")-4*u)<2
        assert (F(".5")-F(".2999")-4*u)/(1-3*F(".2999")-8*u)<2
        assert F(".5")-F(1,2*N)+F("1.5")*u+F("1.8")/h+F(1,4*N) < F(".5")
        assert 32*R*(32*R+1)<h**2
        assert h>128*N
        assert F(1,8*N)<F(".5")-F("1.5")*upper-4*u
        assert F("1.5")*u+2*u<4*u
        assert 1-3*upper-4*u>F("4.9")/h
    print("moving cutoff: twelve N anchors from 128 to 4096 OK")
    assert F(".248")-F("1.8")/5000+F(".44") > F(".68")+F(4,5000)
    assert F(".5")-F(".101")-F(".181")>F(".198")
    assert F(".198")+(1-F(1,5000))*2*F(".179")/3-F("1.8")/5000 > F(".315")+F(4,5000)
    assert 2*(F(".32")-F(".9")/5000)+F(".105") > F(".74")+F(4,5000)
    assert 1+4+72*3+16<80*3
    assert F(64,3)*4*80*2*F("2.72")<2**16
    assert 13+20+13*20==293 and 293*4==1172
    assert F(1,2)**4>F(1,3**3)
    print("mixed split and subgroup constants OK")
    assert exp_bounds(".956")[0]>F(13,5)
    assert exp_bounds(".375")[1]<F("1.46")
    eta=F(".0001")
    exp2=-3+eta+(1+eta)*F(".956")-F(".375")+(2+3*F(".694"))*eta+F(28,2**512)
    assert exp2<-F("2.418")
    assert (F(".0009")+F("1.40")-F("2.418")-1+eta)/2<-F("1.008")
    assert F(1,6)-F(".006")>F(".16")
    assert F(5,2)**2<F(27,4)
    assert 34*F(8,3)<91 and 2+32/F("1.7")<32
    print("clipping and pair constants OK, (5872) exponent upper x10^5",
          (exp2*10**5).__ceil__())
    assert F("1.5")-F(".75")/256-F(".01")>F("1.4")
    assert F(".694")*130<96 and 96-80>3
    assert 19>F("2.2")+16
    assert 40*19*64//3<2**14
    assert 10*9*32**3<2**22
    print("joint direction constants OK")


def parts(n,least=1):
    if not n:yield ()
    for a in range(least,n+1):
        for rest in parts(n-a,a):
            yield (a,)+rest


def scaled_shapes():
    count=Counter()
    for total in range(25,34):
        N=128 if total<32 else (192 if total==32 else 600)
        beta=F(1,6)-F(5,6*N)
        upper=F(total,100)
        u=F(1,256*N)
        gamma=F(".5")-F("1.5")*upper-4*u
        assert upper<=F(1,3)-F(2,N)
        for fac in parts(total):
            bits=1
            for a in fac:bits|=bits<<a
            ds=[x for x in range(total+1) if bits>>x&1]
            count['all']+=1
            if any(min(2*x,50-x)>total for x in ds):continue
            count["no_interval"]+=1
            for merge in (0,1):
                # Equal weights can be distinct primes or powers of one prime.
                pr=list(Counter(fac).items()) if merge else [(a,1) for a in fac]
                repeat={0:0}
                omega={0:0}
                for w,k in pr:
                    v,om={},{}
                    for y,r in repeat.items():
                        for i in range(k+1):
                            l=y+i*w
                            v[l]=max(v.get(l,0),r+max(0,i-1)*w)
                            om[l]=max(om.get(l,0),omega[y]+i)
                    repeat,omega=v,om
                assert sorted(repeat)==ds
                if any(min(2*x,50-x)+repeat[x]>total for x in ds):continue
                d=max(x for x in ds if x<=100*beta)
                b=min(x for x in ds if 2*x>=total)
                if d*2>=total:
                    if 2*d>total:continue
                    assert min(fac)>100*gamma
                    assert all(k==1 for _,k in pr)
                    assert omega[d]<=(upper/2+u)/gamma
                    if upper<=F(".285"):assert omega[d]==1
                    count["balanced"]+=1
                else:
                    assert F(b,100)>F(".5")-upper-4*u
                    for w,k in pr:
                        v=1
                        items=list(fac)
                        items.remove(w)
                        for a in items:v|=v<<a
                        if b>=w and (v>>(b-w))&1:
                            assert w>=2*b-total>200*gamma and k==1
                    assert omega[b]<(F(".5")-upper-4*u)/(1-3*upper-8*u)
                    if upper<=F(".2999"):assert omega[b]==1
                    count["gap"]+=1
    print("support partitions on 0.01 grid",count["all"],"outside open interval",count["no_interval"],
          "balanced/gap witnesses",count["balanced"],count["gap"])


def smooth(n,z):
    return prod(p**b for p,b in factors(n) if p<=z)


def support_test():
    alt=balanced=constrained=0
    for n in range(3,2**15,2):
        ds=divisors(n)
        b=min(d for d in ds if d*d>=n)
        a=n//b
        assert a*b==n and a==max(d for d in ds if d*d<=n)
        assert all(s*a>=b for s,_ in factors(b))
        alt+=1
        for end in (32,64,128,256,512,1024):
            d=max(t for t in ds if t<=end)
            if d*d<n: continue
            e=n//d
            balanced+=1
            for z in (3,5,7,11):
                if d*z>end: continue
                A=smooth(n,z)
                assert A==smooth(d,z)
                assert d%A==0 and e*A<=d
                assert all(s>z for s,_ in factors(e*(d//A)))
                constrained+=1
    print("balanced shape tests: nearest pair",alt,"maximal",balanced,
          "small-factor bounds",constrained)


def projection_weight(r):
    t=F(3,4)
    weights={d:JI(d)*t**len(factors(d))/d for d in divisors(r)}
    G=sum(weights.values())
    N=sum(b-1 for _,b in factors(r))
    assert G<=2**10*F(11,8)**len(factors(r))*2**N
    assert G==prod(1+sum(JI(s**j)*t/s**j for j in range(1,b+1))
                   for s,b in factors(r))
    for z in (2,5,11,31,43):
        forced=prod(s**b for s,b in factors(r) if s>z)
        heavy=sum(w for d,w in weights.items() if d%forced==0)
        assert heavy*2**len(factors(forced))<=G
    plain={d:F(5,8)**len(factors(d))/c["J0"](d) for d in divisors(r)}
    total=sum(plain.values())
    assert total<=F(13,8)**len(factors(r))*2**N
    for z in (2,5,11,31,43):
        forced=prod(s**b for s,b in factors(r) if s>z)
        heavy=sum(w for d,w in plain.items() if d%forced==0)
        assert heavy*2**len(factors(forced))<=total


@lru_cache(None)
def adaptive(s,b):
    n=s**b
    def orbit(x,y):
        v=gcd(x,y,n)
        if v==n:return (v,0,0)
        x,y,w=x//v,y//v,n//v
        if x%s:return (v,0,(y*pow(x,-1,w))%w)
        return (v,1,(x*pow(y,-1,w))%w)
    count=Counter(orbit(x,y) for x in range(n) for y in range(n))
    tab={}
    for state in (0,1):
        used=0
        for i,orb in enumerate(sorted(count,reverse=bool(state))):
            size=count[orb]
            assert size==1 if orb[0]==n else size==n//orb[0]-n//(orb[0]*s)
            weight=min(2*size,n*n-used)
            tab[state,orb]=(F(weight,size),state^(i%2))
            used+=weight
        assert used==n*n
    return orbit,tab


def orbit_step(t,s,b,start):
    n=s**b
    orbit,tab=adaptive(s,b)
    line=c["line"](t,n)
    out=[0,0]
    for state in (0,1):
        for x,y in line:
            density,dest=tab[state,orbit(x,y)]
            assert 0<=density<=2
            out[dest]+=start[state]*density/n**2
    assert sum(out)<=2*sum(start)/n
    return out


def true_test():
    points=c["labels"]()
    for s in (3,5,31,37,41,97,997):
        for b in range(1,10):projection_weight(s**b)
    grams=numerical=nonuniform=angular=0
    unequal=tables=axis=joint=0
    special=assign=deep=0
    groups=defaultdict(list)
    for t in points:
        r=t.r
        projection_weight(r)
        groups[t.j,t.m,t.q,t.a].append(t)
        M=t.D*t.C
        U=M//t.h
        V=M//t.g
        assert gcd(U,V)==t.C and (U//t.C)*(V//t.C)==t.D//gcd(t.h,t.g)
        for w in divisors(M):
            u,v=gcd(w,U),gcd(w,V)
            assert pow(9,M//u,t.p)==pow(25,M//v,t.p)==1
            assert w%lcm(u,v)==0
            unequal+=u!=v
        if t.C**4>=t.X:
            special+=1
            assign+=any(u*u>=t.C and u**25<=t.X**4 for u in divisors(t.C))
        for d in divisors(t.C):
            m=(t.p-1)//(2*d)
            for s,b in factors(t.D):
                for condition,W,i,j in ((b>=2,d*s*s,d,d),
                                         (t.D//t.h%s==0,d*s,d*s,d),
                                         (t.D//t.g%s==0,d*s,d,d*s)):
                    if not condition:continue
                    assert M%W==0 and U%i==0 and V%j==0 and W*i*j==d**3*s**2
                    tables+=1
            for y0,Y in ((31,8),(29,32),(17,128)):
                y=y0
                while smooth(m,y)>Y:
                    y-=1
                E=smooth(m,y)
                if smooth(t.C//d,y)==1:
                    assert E==smooth(t.D,y)
                    b1=smooth(t.D//t.h,y)
                    b2=smooth(t.D//t.g,y)
                    assert not E%(b1*b2) and gcd(b1,b2)==1
                    assert U%(d*b1)==V%(d*b2)==0
                    axis+=1
                    for w in divisors(t.D//E):
                        block=E*w
                        if block>23:continue
                        assert smooth(block,y)==E
                        assert M%(d*block)==0 and smooth(M//(d*block),y)==1
                        law=c["line"](t,block)
                        assert all(pow(9,x*M//(d*block),t.p)==pow(25,z*M//(d*block),t.p)
                                   for x,z in law)
                        joint+=1
                F0=smooth(t.D,y)
                assert F0==E//gcd(E,t.C//d)
                w=E
                if y<y0:
                    z=y+1
                    while w*z<=Y:
                        w*=z
                    assert w*z>Y and m%w==0
                    deep+=1
                assert all(s>y for s,_ in factors(m//w))
                assert smooth(w,y)==E
                assert len(factors(m))-len(factors(w))<=len(factors(m//E))
                assert 2**len(factors(m))<=2**len(factors(w))*2**len(factors(m//E))
                angular+=1
        if max((s**b for s,b in factors(r)),default=1)>49:continue
        vec=[F(1),F(0)]
        record=[(1,F(1))]
        n=1
        for s,b in factors(r):
            vec=orbit_step(t,s,b,vec)
            n*=s**b
            record.append((n,n*sum(vec)))
        assert n==r
        val=t.D*sum(vec)/t.Q
        assert val==record[-1][1]
        nonuniform+=val!=1
        for v,cut in record:
            assert val<=2**len(factors(r//v))*cut
            numerical+=1
    for (j,m,q,a),group in groups.items():
        freq=Counter(t.D for t in group)
        largest=max(freq.values())
        for t in group:
            for v in divisors(t.r):
                rhs=F(4*largest,t.Q*v)
                assert sum(F(1,u.D) for u in group if not u.r%v)<=rhs
            for u in group:
                d=gcd(t.r,u.r)
                assert I(lcm(t.r,u.r))*d==I(t.r)*I(u.r)*sum(JI(v) for v in divisors(d))
                grams+=1
    print("prime support: C^4 >= X",special,"with divisor in [sqrt(C),X^.16]",assign)
    print("cutoff tests",angular,"noninitial",deep)
    print("adaptive orbit prefix checks",numerical,"non-Haar marginals",nonuniform)
    print("ordered pair projections",grams,"weighted divisor tests",len(points)+7*9)
    print("unequal root indices",unequal,"(5855) triples",tables,"axis cutoffs",axis)
    print("joint smooth and rough line tests",joint)


def restricted_subgroups():
    npoints=pairs=0
    for E in (1,3,5,7,9,15,21,25,27,35,45):
        points=[]
        for x in range(E):
            for y in range(E):
                wt,state=F(1),0
                for s,c in factors(E):
                    orbit,tab=adaptive(s,c)
                    n=s**c
                    multiplier,state=tab[state,orbit(x%n,y%n)]
                    wt*=multiplier
                points.append((x,y,wt))
        assert sum(w for _,_,w in points)==E**2
        for b1 in divisors(E):
            for b2 in divisors(E//b1):
                if gcd(b1,b2)!=1:continue
                b=b1*b2
                pairs+=1
                expectation=0
                for x,y,wt in points:
                    cnt=sum((u*x-v*y)%E==0 for u in range(0,E,b1)
                                                for v in range(0,E,b2))
                    G=gcd(E,b1*x,b2*y)
                    assert cnt==E*G//b
                    expectation+=wt*G
                    npoints+=1
                cap=prod((1+F(2,s) for s,_ in factors(E)),start=F(1))
                cap*=prod(1+2*j for _,j in factors(b))
                assert expectation<=E**2*cap
    print("restricted subgroup pairs",pairs,"kernel and density checks",npoints)


def support_rows():
    # A nonnegative integral weight suffices for the fixed-D identity (5843).
    def weight(n):
        return prod(2*s**(i-1) for s,i in factors(n))
    cases=0
    for W in (8,32,64,128):
        scale=sum(F(weight(n),n) for n in range(1,2*W))
        for D in range(3,300,2):
            mult=len(divisors(D))
            actual=sum(max(mult*weight(C),gcd(C,D)*weight(C//gcd(C,D)))
                       for C in range(W,2*W))
            assert actual<=4*W*mult*scale
            cases+=1
    print("fixed-order support bounds",cases)


def history():
    # Prime-block orbit example. The last update depends on a previous orbit.
    primes=(7,11,13)
    rows=[((),F(1),())]
    TV=[]
    norms=[]
    for s in primes:
        descent=[]
        variation=norm=F(0)
        for u,mass,deltas in rows:
            bad=set()
            if s!=13 or u[-1]%2:
                bad={-1,(1+sum(u))%(s+1)}
            alpha=F(1,s) if bad else F(0)
            assert alpha<F(1,4)
            norm+=mass*alpha*alpha*F(4,3)
            total=delta=F(0)
            for key in range(-1,s+1):
                haar=mass*F(1 if key==-1 else s-1,s*s)
                actual=F(0) if key in bad else haar/(1-alpha)
                total+=actual
                delta+=abs(actual-haar)/2
                if actual:
                    clip=min(F(1),haar/actual)
                    descent.append((u+(key,),actual,deltas+(1-clip,)))
            assert total==mass and delta==mass*alpha
            variation+=delta
        norms.append(norm)
        rows=descent
        TV.append(variation)
    assert sum(norms[:-1])<F(1,25)<=sum(norms)
    tau=F(1,25)/sum(norms)
    assert sum(25*tau*n for n in norms)==1
    assert sum((tau*t)**2 for t in TV)<=F(1,25)
    assert sum(mass for _,mass,_ in rows)==1
    assert all(sum(mass*d[k] for _,mass,d in rows)==TV[k] for k in range(3))
    for k in range(3):
        lhs=rhs=F(0)
        for u,mass,delta in rows:
            G=prod(s for s,v in zip(primes,u) if v==-1)
            lhs+=tau*mass*G*delta[k]
            rhs+=tau*mass*G*(isqrt(G-1)+1)
        assert lhs**3<=rhs**2*tau*TV[k]
    labels=[tuple((x%(s+1) if v%s==0 else None) for s in primes)
            for v in divisors(prod(primes)) for x in (0,3,5,9)]
    nseen=pairs=0
    for chosen in ((7,),(11,13),primes):
        vectors=[]
        for L in labels:
            support=[i for i,(s,key) in enumerate(zip(primes,L)) if s in chosen and key is not None]
            vector={}
            for j,(u,mass,delta) in enumerate(rows):
                if not all(key is None or val in (-1,key) for key,val in zip(L,u)):continue
                factor=prod(1-delta[i] for i in support)
                assert 0<=1-factor<=sum(delta[i] for i in support)
                vector[j]=factor
                nseen+=1
            vectors.append(vector)
        for L,V in zip(labels,vectors):
            for M,W in zip(labels,vectors):
                lhs=sum(rows[j][1]*v*W[j] for j,v in V.items() if j in W)
                cap=F(1)
                for s,x,y in zip(primes,L,M):
                    if x is None and y is None:continue
                    both=x is not None and y is not None and x!=y
                    cap*=F(1 if s in chosen else 2,s*s if both else s)
                assert lhs<=cap
                pairs+=1
    print("adaptive three-layer total mass",tau,"orbits",len(rows),
          "clipping loss checks",nseen,"Haar pair caps",pairs)


@lru_cache(None)
def projective(n):
    # Use a complete primitive vector, including charts that switch by prime.
    def key(x,y):
        assert gcd(x,y,n)==1
        return tuple(adaptive(s,b)[0](x%(s**b),y%(s**b)) for s,b in factors(n))
    reps={}
    for x in range(n):
        for y in range(n):
            if gcd(x,y,n)==1:
                reps[key(x,y)]=(x,y)
    assert len(reps)==n*prod(1+F(1,s) for s,_ in factors(n))
    return key,reps


def projective_tests():
    checks=short=0
    for n in range(3,54,2):
        _,reps=projective(n)
        for v in divisors(n):
            project,all_lines=projective(v)
            preimages=Counter(project(x,y) for x,y in reps.values())
            assert len(preimages)==len(all_lines) and len(set(preimages.values()))==1
            checks+=1
            if v==1:continue
            for length in range(1,min(v-1,3)+1):
                for x in range(-length,length+1):
                    for y in range(-length,length+1):
                        if max(abs(x),abs(y))!=length:continue
                        t=gcd(v,x,y)
                        _,reduced=projective(v//t)
                        hits=sum((x*b-y*a)%v==0 for a,b in reps.values())
                        assert hits*len(reduced)==len(reps)
                        short+=1
    ranges=(4,6,8,12)
    histogram=Counter()
    for line in product(*(range(n) for n in ranges)):
        score=0
        for v,n in zip(line,ranges):
            score+=((v+score)%n<n//2)
        histogram[score]+=1
    assert all(histogram[i]==comb(4,i)*prod(ranges)//16 for i in range(5))
    print("equal lift tests",checks,"nonzero integer vector reductions",short,
          "adaptive score histogram",[histogram[i] for i in range(5)])


if __name__=="__main__":
    constants()
    extended_constants()
    scaled_shapes()
    support_test()
    restricted_subgroups()
    support_rows()
    history()
    projective_tests()
    true_test()
