"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonsmall.py | cmp - code/receipts/commonsmall.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as R
from functools import lru_cache
from itertools import permutations, product
from math import gcd, prod
from pathlib import Path
from runpy import run_path

common = run_path(str(Path(__file__).with_name("commonpair.py")))
fk, factors, divisors, inflate, exp_bounds = (
    common[k] for k in ("fk", "factors", "divisors", "I", "exp_bounds")
)


def numerical_bounds():
    H = 10**6
    e = R(1, H)
    rho = R(".24998")
    margin = R(".251")
    eta = R(".24")
    assert exp_bounds(7)[0]**2 > H
    assert (1-56*e)/4 > rho
    assert exp_bounds("6.1")[0]**3 > 90*H/R("1.3")
    assert R("1.3")*R("18.3")/H < R(".000024")
    assert exp_bounds(".693")[1] < 2
    assert R(".9")/R(".693") < R("1.3")
    assert exp_bounds(4)[0] > 18
    assert 2 * R(".029") < R(".0614") < (1+rho)/4-margin-8*e
    assert 2 * R(".0057") < (1+rho)*R(".21")-margin-8*e
    assert (1+rho-eta)/4 > margin+8*e
    r_max = (margin-rho*(1-margin)+8*e)/(1-rho)
    r = R(".08503")
    assert r_max < r
    g = (margin-rho/2+8*e-(1-rho)*r)/(1-rho-eta)
    assert 1-margin-e-2*r-g > R(".4568")
    assert (1+rho)/4-margin-8*e > R(".06148")
    assert 4*(1-margin-e)>R("2.995")
    assert R("2.995")*R(".06148")>R(".1841")
    assert (R(".1841")-R(".000024"))/2-e > R(".092")
    assert R(".198")+(1+rho)*R(".1015")-R(".3")-8*e > R(".0248")
    assert R(".198")+(1+rho-R(".23"))*R(".1015")>R(".3")+8*e
    assert R(".3")-R(".198")-2*rho*R(".1015")+8*e < R(".05127")
    assert 2*R(".05127")/(1-rho)<R(".13672")
    assert (1-rho)/(1-2*rho)>R("1.4999")
    assert 1/(1-2*rho) < 2
    theta = R(".05")
    lower = 1-margin-theta-e-2*((1-2*rho)*(R(".25")-theta/2)
                                -theta/2+R(".003")+14*e)/(1-rho)
    assert lower > R(".457")
    assert 2*(1-2*rho)/(1-rho)-1>R(".33")
    assert 2*(1-rho)/(1-rho)-1 == 1
    assert R(".25")-R(".003")-12*e>R(".2469")
    assert (1-57*e)/4>rho
    assert exp_bounds(1)[1]<3
    assert 36*(1+1/R(".693"))*R(3,2)**2<200
    assert exp_bounds("6.4")[0]**3>200*H/R("1.3")
    assert R("1.3")*R("19.2")/H<R(".000025")
    assert R(".9")+R(".9")+3==R("4.8")
    assert R("4.8")-6+9*e < -1
    assert 10/(rho-eta)<1003
    off=1-margin-e-2*r-1003*e**2-R(".0001")
    assert off>R(".5788")
    Dcap=rho*(1-margin-e)-10*e**2
    assert Dcap>R(".1872")
    assert (Dcap-R(".000025"))/2>R(".0935")
    assert rho*R(".2321")-11*e**2>2*R(".029")
    assert 45*rho>11
    assert (R(".004")+18*e)/(rho-R(".2"))<R(".0804")
    assert 22/(rho-eta)<2205
    assert 1-margin-2*r-R(".0804")-3*e>R(".4985")
    assert rho*R(".2469")-10*e**2>R(".0617")
    assert R(".496")-(1-rho)*R(".25")-13*e-10*e**2>R(".3084")
    assert rho*(1-margin-2*e)-10*e**2>R(".1872")
    assert R(".004")+(19+R(".01"))*e+2*e**2<R(".00402")
    anchored=rho*(1-margin-R(".30")-R(".01"))-R(".00402")
    assert anchored>R(".1057")
    print("H>=10^6 rational checks, lower endpoints x10^6 floor",
          [int(10**6*t) for t in (1-margin-e-2*r-g,lower,off,Dcap,anchored)])
    # (6268)-(6275). At H>=10^6 the worst ln(H)/sqrt(H) is at the left.
    assert exp_bounds(".70")[0]>2
    assert R(".70")/4+R(1,3)<R(".51")
    assert R(".1872")-margin+R(".064")-e>R(".00019")
    assert exp_bounds("6.9")[1]**2 < H
    assert R(".125")*R("13.8")-R("1.52")-11*e>R(".2")
    assert rho*(1-margin-e)-R(".004")-19*e > R(".1832")
    assert R(".1832")-margin+R(".069")-e>R(".001")
    assert R("1.3")*R("15.4")*e+e**2<R(".000021")
    assert R(".9")*e+R(".000021")+R(".9")*45*e+e**2<R(".0001")
    assert (R(".25")+7*e)/(1-56*e)<R(".251")
    assert R("2.7")/R("13.8")+R(".251")<R(".45")
    assert R("1.125")+R(".45")==R("1.575")
    assert 10**6//(4*14)>=17850 and 10**6//(41*14)>=1742
    assert R(".499")-R("1.575")/4>R(".105")
    assert R(".499")-R("1.575")/41>R(".46")
    assert R(".497")-7*R(".064")==R(".049")
    base=2*margin-1+R(".497")+R(".0001")
    assert 2-R("1.125")*R("13.8") < 0
    thick=base
    keyed=2*margin-1+R(".492")+R(".0001")+R(".004")+R("15.9")*e+e**2
    assert base==R("-.0009") and thick==base and keyed<R("-.0018")
    assert R(".423")-R("1.25")*R(".30")==R(".048")
    assert R(".423")-R("1.25")*R(".25")==R(".1105")
    print("(6274)-(6275) upper endpoints x10^9 ceil",
          [-int(-x*10**9) for x in (base,thick,keyed)])


def block_choices():
    # Integer weights stand for logarithms of four primes.  Saturate the
    # budget one prime digit at a time.  Check both alternatives of (6231).
    rho, eta = 24998,24000
    scale = 10**5
    used = Counter()
    for exps in product(range(4),repeat=4):
        atoms=[(w,k) for w,k in zip((2,3,5,7),exps) if k]
        if not atoms: continue
        n=sum(w*k for w,k in atoms)
        sigma=sum(w*k for w,k in atoms if k>=2)
        rep=sum(w*(k-1) for w,k in atoms)
        singles=[w for w,k in atoms if k==1]
        for flags in product((0,1),repeat=len(atoms)):
            good=sum(w for (w,k),f in zip(atoms,flags) if f)
            twice=sum(w for (w,k),f in zip(atoms,flags) if f and k>=2)
            steps=[]
            reserve=[]
            for (w,k),f in zip(atoms,flags):
                if f:
                    steps.append((2*w,(scale+rho-eta)*w))
                    steps.extend([(w,scale*w)]*(k-1))
                elif k>1:
                    steps.append((2*w,(scale+rho)*w))
                    steps.extend([(w,scale*w)]*(k-2))
                else:
                    reserve.append((w,rho*w))
            target=sigma+2*good-twice
            assert target==sum(h for h,_ in steps)
            for limit in range(n+1):
                size=score=0
                for h,v in steps+reserve:
                    if size+h>limit:break
                    size+=h
                    score+=v
                if target>=limit:
                    assert limit-size<14
                    assert 2*score >=(scale+rho-eta)*size
                    used["cut"]+=1
                else:
                    assert limit-size<7
                    assert score==rho*size+(scale-rho)*rep+(scale-rho-eta)*good
                    used["fill"]+=1
        if not singles: continue
        for prices in product((1,5,12),repeat=len(singles)):
            ordered=sorted(zip(singles,prices),key=lambda x:R(x[1],x[0]))
            for W2 in range(sigma+1,n+1):
                target=W2-sigma
                h=v=0
                for w,x in ordered:
                    if 2*(h+w)>target: break
                    h+=w
                    v+=x
                assert target-2*h<14
                assert 2*v*sum(singles)<=target*sum(prices)
                used["average"]+=1
    print("slot tests (6231) cut fill and (6235) cost average",
          used["cut"],used["fill"],used["average"])


def short_vectors():
    nchecks=nlines=nonprimitive=0
    for d in range(1,95,2):
        reps=set()
        units=[x for x in range(d) if gcd(x,d)==1]
        for a in range(d):
            for b in range(d):
                if gcd(a,b,d)!=1:continue
                reps.add(min((u*a%d,u*b%d) for u in units))
        assert len(reps)==d*prod(1+R(1,s) for s,_ in factors(d))
        nlines+=len(reps)
        weights=[]
        for a,b in reps:
            v=min([d]+[max(min(i*a%d,-i*a%d),min(i*b%d,-i*b%d))
                         for i in range(1,d)])
            weights.append(R(1,v*v))
        assert sum(weights)<=36*(1+d.bit_length())*common["J0"](d)**2
        for a in range(-6,7):
            for b in range(-6,7):
                if a==b==0:continue
                t=gcd(a,b,d)
                n=sum((a*v-b*u)%d==0 for u,v in reps)
                size=(d//t)*prod(1+R(1,s) for s,_ in factors(d//t))
                assert n*size==len(reps)
                assert n*d<=t*len(reps)
                nchecks+=1
                nonprimitive+=t>1
    print("primitive lines and exact reduced-vector counts",
          nlines,nchecks,"nonprimitive",nonprimitive)


@lru_cache(maxsize=4096)
def line(p,d):
    assert d<=101
    if isinstance(p,Synthetic):
        return frozenset((p.slope(d)*a%d,a) for a in range(d))
    return common["line"](p,d)


def kummer_tests(points):
    cnt=Counter()
    ex={}
    for p in points:
        M=p.C*p.D
        for local in (False,True):
            for d in divisors(p.r) if local else (1,):
                if d>81: continue
                power=p.Q if local else 1
                n=p.D//(power*d)
                for f in divisors(n):
                    v=d*f
                    if v>81: continue
                    xi=line(p,v)
                    a,b=min((i,k) for i,k in xi if gcd(i,k,v)==1)
                    assert {(x%d,y%d) for x,y in xi}==line(p,d)
                    for s,k in factors(f):
                        if k>1: continue
                        w=s**(dict(factors(d)).get(s,0)+1)
                        assert (a%w,b%w) in line(p,w)
                    for c in divisors(p.C):
                        t=c*v
                        assert pow(9,(p.p-1)//t*a,p.p)==pow(25,(p.p-1)//t*b,p.p)
                        assert pow(9,(p.p-1)//c,p.p)==pow(25,(p.p-1)//c,p.p)==1
                        if t<=31: ex[t,v,a,b]=True
                        for y in divisors(n//f):
                            m=c*v*power*y
                            assert t<=m and M%m==0
                            w=c*c*v
                            assert m*w==c**3*power*v*v*y
                            cnt[local]+=1
                            cnt["overlap"]+=gcd(c,v*power*y)>1
                            cnt["lift"]+=gcd(f,d)>1
    for t,v,a,b in ex:
        n=t//v
        W={((i*v+h*a)%t,(k*v-h*b)%t)
           for i in range(n) for k in range(n) for h in range(v)}
        assert len(W)==n*n*v
    print("arithmetic (6206) global local, overlap c, higher digit, subgroups",
          cnt[False],cnt[True],cnt["overlap"],cnt["lift"],len(ex))


def projection_tests(points):
    groups=defaultdict(list)
    for t in points:
        if t.r<=81 and t.Q<=97:
            groups[t.j,t.q,t.Q].append(t)
    counts=Counter()
    for cohort in groups.values():
        cohort.sort(key=lambda t:(t.p%103,t.p))
        # Simulate arbitrary deletions, then reverse top assignments on U3.
        chosen=[p for p in cohort if p.p%5!=1]
        top=defaultdict(set)
        shares={}
        for p in reversed(chosen):
            key=p.D,line(p,p.r)
            now=top[key]
            tx=line(p,p.Q)
            shares[p]=R(len(tx-now),p.Q)
            counts["fraction"]+=0<shares[p]<1
            counts["zero"]+=not shares[p]
            now.update(tx)
        keys=defaultdict(list)
        for p in chosen:
            for d in divisors(p.r): keys[d,line(p,d)].append(p)
        projection=sum(d*sum((shares[p]*inflate(p.r)/p.D for p in rows),R(0))**2
                       for (d,_),rows in keys.items())
        pairs=R(0)
        for p in chosen:
            for t in chosen:
                d=gcd(p.r,t.r)
                n=len(line(p,d)&line(t,d))
                val=0
                for v in divisors(d):
                    if line(p,v)==line(t,v): val+=int(v/common["J0"](v))
                assert n==val
                pairs+=shares[p]*shares[t]*inflate(p.r)*inflate(t.r)*n/(p.D*t.D)
                counts["pairs"]+=1
        assert pairs<=projection
        for (d,xi),rows in keys.items():
            sameD=defaultdict(list)
            for p in rows: sameD[p.D].append(p)
            lhs=d*sum((shares[p]*inflate(p.r)/p.D for p in rows),R(0))**2
            rhs=R(0)
            for bucket in sameD.values():
                selected=set(bucket)
                record=defaultdict(set)
                mass=R(0)
                for p in reversed(cohort):
                    if p.D!=bucket[0].D or line(p,d)!=xi: continue
                    record[line(p,p.r)].update(line(p,p.Q))
                    if p not in selected: continue
                    m=R(sum(map(len,record.values())),p.Q)
                    mass+=shares[p]
                    assert 1<=m and mass<=m
                    rhs+=2*shares[p]*inflate(p.r)**2*m/(p.D*p.Q)
                    counts["suffix"]+=1
            h=sum(R(rows[0].Q*d,D) for D in sameD)
            assert lhs<=rhs*h
            counts["rows"]+=1
    print("(6214)-(6219) pairs, suffix checks and rows",counts["pairs"],
          counts["suffix"],counts["rows"],"shares partial zero",
          counts["fraction"],counts["zero"])


class Synthetic:
    """Only the line combinatorics is tested by these extra labels."""
    def __init__(self,r,Q,u,v,i):
        self.j,self.q,self.r,self.Q,self.D,self.p=99,7,r,Q,r*Q,i
        self.u,self.v=u,v

    def slope(self,d):
        if self.r%d==0: return self.u
        assert d==self.Q
        return self.v


@lru_cache(maxsize=4096)
def key_projection(t,e):
    assert t.D%e==0
    lo,hi=gcd(t.r,e),gcd(t.Q,e)
    f=line(t,lo)
    g=frozenset((x%hi,y%hi) for x,y in line(t,t.Q))
    assert lo*hi==e and len(f)==lo and len(g)==hi
    if not isinstance(t,Synthetic):
        x,y=min((x,y) for x,y in f if gcd(x,y,lo)==1)
        z,w=min((x,y) for x,y in g if gcd(x,y,hi)==1)
        i=x+lo*((z-x)*pow(lo,-1,hi)%hi)
        k=y+lo*((w-y)*pow(lo,-1,hi)%hi)
        assert gcd(i,k,e)==1
        assert pow(9,i*(t.D//e),t.p)==pow(25,k*(t.D//e),t.p)
    return f,g


def anchor_tests(points):
    groups=defaultdict(list)
    counts=Counter()
    price=R(0)
    expected=R(0)
    for p in points:
        if p.r>81 or p.Q>97: continue
        wp=R(1+p.p%17,100000)
        expected+=wp*len(divisors(p.r))**2
        for d in divisors(p.r):
            groups[p.j,p.q,p.Q,d,line(p,d),p.D].append(p)
    support=Counter()
    for (j,q,Q,d,xi,D),rows in groups.items():
        r=D//Q
        weights={p:1+p.p%17 for p in rows}
        support[j,q,Q,d,xi]+=R(sum(weights.values()),100000)
        hist=defaultdict(Counter)
        top=defaultdict(set)
        distinct=set()
        for p in rows:
            f,g=key_projection(p,D)
            distinct.add((f,g))
            top[f].update(g)
            for s,a in factors(D//d):
                for h in range(1,a+1):
                    m=s**h*gcd(d,s**20)
                    hist[s,h][key_projection(p,m)]+=weights[p]
        mass=R(sum(map(len,top.values())),Q)
        assert R(q-1,q)*len(distinct)<=mass<=len(distinct)
        counts["union"]+=1
        counts["partial"]+=mass<len(distinct)
        for t in rows:
            def prob(s,h):
                m=s**h*gcd(d,s**20)
                return R(hist[s,h][key_projection(t,m)],sum(weights.values()))
            def price_atom(s,h):
                # Rational multiplicative surrogate for X^T(s^h).
                return R(3*s**(h-1),2)/inflate(s)
            expected_max=prod(max([R(1)]+[prob(s,h)*price_atom(s,h)
                                for h in range(1,a+1)]) for s,a in factors(D//d))
            maximum=R(0)
            for v in divisors(D//d):
                assert inflate(d*v)<=inflate(d)*inflate(v)
                f,g=key_projection(t,d*v)
                assert {(x%d,y%d) for x,y in f}==xi
                post=prod(prob(s,h)*price_atom(s,h) for s,h in factors(v))
                maximum=max(maximum,post)
                counts["extension"]+=1
                counts["repeat"]+=gcd(v,d)>1
                counts["top"]+=v%q==0
            assert maximum==expected_max
            counts["maximum"]+=1
        for v in divisors(D//d):
            actual={}
            for t in rows:
                value=prod(R(hist[s,h][key_projection(t,s**h*gcd(d,s**20))],
                             sum(weights.values())) for s,h in factors(v))
                z=key_projection(t,d*v)
                assert z not in actual or actual[z]==value
                actual[z]=value
            assert sum(actual.values())<=1
            counts["normalization"]+=1
    for (j,q,Q,d,xi),w in support.items():
        price+=min(1,d*w)*inflate(d)/d
    assert price<=expected
    print("(6250) anchor keys, (6255) products, extensions, repeated, top, masses,"
          " (6266) union rows, partial",len(support),counts["maximum"],
          counts["extension"],counts["repeat"],counts["top"],
          counts["normalization"],counts["union"],counts["partial"])


def dynamic_test(toys):
    # Small synthetic positive integer weights and capacities for (6247).
    # Use each trigger separately and recompute all current thresholds.
    counts=Counter()
    for tagged,weighted in product((False,True),repeat=2):
        active=list(toys)
        bands=Counter()
        ranks={}
        L=1+tagged
        K=2*L
        while active:
            total=Counter()
            cells=defaultdict(lambda:defaultdict(set))
            table=defaultdict(lambda:defaultdict(list))
            for p in active:
                a=p.Q,p.r,line(p,p.r)
                total[a]+=1
                cells[a,p.D][line(p,p.r)].update(line(p,p.Q))
            for p in active:
                a=p.Q,p.r,line(p,p.r)
                m=sum(map(len,cells[a,p.D].values()))//p.Q
                assert m>=1
                weight=1+int(weighted)*(p.p%4)
                for d in divisors(p.r):
                    for e in (p.r,p.D):
                        if e==d: continue
                        z=key_projection(p,e)
                        for b1,b2 in product(range(total[a].bit_length()),
                                             range(m.bit_length())):
                            key=(p.Q,d,line(p,d),e,p.r.bit_length(),
                                 int(tagged and p.p%2),b1,b2)
                            table[key][z].append((p,weight))
            removed=set()
            for key,bucket in table.items():
                values={z:sum(w for p,w in rows) for z,rows in bucket.items()}
                W=sum(values.values())
                assert 0<W<=ranks.get(key,W)
                ranks[key]=W
                z=max(values,key=values.get)
                if values[z]*K>=W*L:
                    band=W.bit_length()-1
                    assert 2**band<=W<2**(band+1)
                    bands[key,band]+=1
                    assert bands[key,band]*L<=2*K
                    removed={p for p,_ in bucket[z]}
                    counts["trigger"]+=1
                    counts["multistep"]+=sum(n for (k,a),n in bands.items()
                                              if k==key)>1
                    break
                assert len(bucket)*L>K
            if not removed:
                counts["multi"]+=len(table)
                break
            active=[p for p in active if p not in removed]
        counts["left"]+=len(active)
    print("synthetic (6247)-(6252) triggers, repeated keys, terminal rows,"
          " survivors",counts["trigger"],counts["multistep"],
          counts["multi"],counts["left"])


def true_pair():
    # COMMONLINE (4858), repeated here to check the use of effective
    # multiplicities, without enumerating either large current orbit.
    p,t=(common["Label"](k) for k in (68896759,127951123))
    assert p.j==t.j and p.D==t.D and p.r==t.r==3
    assert line(p,p.r)==line(t,t.r)
    q=p.Q
    assert q==p.q==t.q==t.Q
    for i in range(1,2001):
        a=pow(9,p.r*i,p.p)
        b=pow(9,t.r*i,t.p)
        # Only a short nonzero vector on one line is needed.
        if i==1:
            powers={pow(25,p.r*k,p.p):k for k in range(1,3001)}
        k=powers.get(a)
        if k is not None:
            assert b!=pow(25,t.r*k,t.p)
            assert 1+R(q-1,q)==R(3280797,1640399)
            print("true same-order pair",p.p,t.p,"top witness",i,k,
                  "effective top union",1+R(q-1,q))
            return
    raise AssertionError("missing witness")


def true_rows():
    # Exact primality by the order D modulo every prime factor of p.
    patterns=set()
    for primes in ((3,7,13,23,29,61,67,107,181,223),
                   (3,7,17,23,41,53,61,79,163,223)):
        D=prod(primes)
        assert factors(D)==tuple((s,1) for s in primes)
        lines=[]
        row=[]
        for c in (3,5):
            p=2*c*D+1
            assert p%4==3 and p.bit_length()-1==54 and D**2>p
            for b in (9,25):
                assert pow(b,D,p)==1
                assert all(gcd(pow(b,D//s,p)-1,p)==1 for s in primes)
            assert fk.periods(p)==(D,D) and fk.top_prime(p)==223
            slopes=[]
            for s in primes:
                values=[i for i in range(s)
                        if pow(9,i*(D//s),p)==pow(25,D//s,p)]
                assert len(values)==1
                slopes.append(values[0])
            lines.append(slopes)
            row.append(p)
        assert lines[0][0]==lines[1][0]==1
        pattern=tuple(i==j for i,j in zip(*lines))
        assert pattern==(True,)+(False,)*9
        patterns.add(pattern)
        print("true rows j=54, q=223, d=3, h=g=D",D,row,lines)
    assert len(patterns)==1


def recover_levels():
    # All lists of 5 slopes over Z/9 are sampled, with repeated slopes.
    # The rule itself uses just agreement, not a slope chart.
    checked=ties=equal=0
    for seq in product(range(9),repeat=5):
        levels={}
        for i in range(1,len(seq)):
            real=[int((seq[i]-seq[k])%3==0)+int(seq[i]==seq[k]) for k in range(i)]
            earlier=real.index(max(real))
            ties+=real.count(real[earlier])>1
            equal+=real[earlier]==2
            for k in range(i):
                lv=real[earlier]
                if k!=earlier:
                    pair=min(k,earlier),max(k,earlier)
                    lv=min(lv,levels[pair])
                levels[k,i]=lv
                assert real[k]==lv
                checked+=1
    print("(6273) depths reconstructed, tied choices, duplicate projections",
          checked,ties,equal)


def record_erosion():
    # Combinatorial tests of monotonicity. Four synthetic rows have the
    # same q=19, d=3; their second low factors are distinct. At each
    # low factor the slope is the parity class, at the top the column.
    counts=Counter()
    for t in (2,3):
        for case in range(160):
            mask=(case*730517+95479)%(1<<20) if case else (1<<20)-1
            active={s:{c for c in range(5) if (mask>>(5*i+c))&1}
                    for i,s in enumerate((5,7,11,13))}
            seen=set()
            old=None
            passed=0
            while True:
                tables=defaultdict(set)
                for s,columns in active.items():
                    n=Counter(c%2 for c in columns)
                    for group in permutations(sorted(columns),t):
                        flags=tuple(c%2 for c in group)
                        f=tuple((n[v].bit_length(),
                                 ((1+n[v]*18)//19).bit_length()) for v in flags)
                        levels=tuple(tuple(product(range(a),range(b))) for a,b in f)
                        for limits in product(*levels):
                            tables[group,flags,limits].add(s)
                if old is not None:
                    assert all(k in old and rows<=old[k] for k,rows in tables.items())
                assert seen.isdisjoint(tables)
                old=tables
                scarce=next((k for k,v in tables.items() if len(v)<=2),None)
                if scarce is None:
                    counts["remaining"]+=len(tables)
                    counts["passed"]+=bool(tables)
                    break
                seen.add(scarce)
                for s in tables[scarce]:
                    active[s].difference_update(scarce[0])
                passed+=1
                counts["groups"]+=1
                counts["rows"]+=len(tables[scarce])
            counts["repeated"]+=passed>=2
    print("synthetic ordered comparisons, triggered, charged rows,"
          " multiple steps, rich endings, terminal records",
          320,counts["groups"],counts["rows"],counts["repeated"],
          counts["passed"],counts["remaining"])


if __name__=="__main__":
    numerical_bounds()
    block_choices()
    short_vectors()
    points=common["labels"]()
    kummer_tests(points)
    projection_tests(points)
    anchor_tests(points)
    true_pair()
    toys=[]
    for r,Q,u in product((3,9,15,45),(7,49),range(1,5)):
        for k in range(1,3+(u+r)%4):
            toys.append(Synthetic(r,Q,u,(1,2,2,8,15)[k-1],len(toys)))
    print("synthetic records",len(toys))
    projection_tests(toys)
    anchor_tests(toys)
    dynamic_test(toys)
    regular=[Synthetic(15,7,u,v,4*u+v) for u,v in product(range(15),range(1,5))]
    print("regular synthetic records",len(regular))
    anchor_tests(regular)
    dynamic_test(regular)
    true_rows()
    recover_levels()
    record_erosion()
