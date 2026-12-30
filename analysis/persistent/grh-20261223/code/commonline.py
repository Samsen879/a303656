"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonline.py | cmp - code/receipts/commonline.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

cp = run_path(str(Path(__file__).with_name("commonpair.py")))
Label, line, fk = cp["Label"], cp["line"], cp["fk"]
divisors, factors, exp_bounds = cp["divisors"], cp["factors"], cp["exp_bounds"]


def constants():
    assert exp_bounds(".69")[1] < 2 < exp_bounds(".694")[0]
    assert exp_bounds(6)[0] > 225 and exp_bounds(1)[0] > 2
    H = 5600
    assert F(".69") * 8191 > H
    assert 210 + 20 * (H + 1) < F(".0001") * (2**H)
    assert 2 * F(".694") / H < F(".00025")
    assert 8 * H < 2**(H//20)
    assert 4 * H < 2**H and 1 + F(12, 1) / F("7.6") + 1 < 5
    assert F(5, H) < F(".001")
    assert 2**7 * 2**8 > 3**8  # 1/(1-2^(-7/8)) < 3
    assert F(".0012") * 2**8192 > 4 * 8192
    assert sum(F(1, 2**i) for i in (64, 64, 75, 63, 70, 70, 100, 100, 200)) < F(1, 2**60)
    assert F(".7499") - F(".00025") - F(".0004") - F(".00005") == F(".7492")
    assert F(".7492") - F(".748") == F(".0012")
    assert 41 + 1 < 16 * 3
    # All power comparisons after (4807) and (4813), in units 10^-5.
    assert max(2*20000+3*11500, 2*24000+3*8800, 3*12000+3*12800) <= 74600
    t = 37505
    assert 2*t == 75010
    assert max(2*t+500-1100, t+2*500+36000, 3*t+12000-50000) == 74515
    assert max(2*t+100+2000-F(25005, 8), 3*t-38000) == 74515
    assert 2**200 * H**3 < 2**210 * (2**H)**3
    # Worst endpoints for the affine parameter constraints in (4818)-(4822).
    cuts = 0
    for a0, a1, b0, b1, g0, g1, length in (
        (12090, 25000, 0, F(1,4), 10, F(1,4), 35000),
        (14900, 23500, 10, 0, 23500, 0, 30600),
        (19800, 20100, 3000, 0, 20100, 0, 31100),
    ):
        for a in (a0,a1):
            b, g = b0 + b1*a, g0 + g1*a
            lo, hi = 26600+b-a, 23600-b
            assert 0 <= b <= 12500 and 0 < lo <= hi < 24980
            assert g <= hi
            assert (lo+g if b1 else 2*lo) <= hi
            assert F(a,2)-b-38000 >= -length
            assert 1000+b+100000-a-lo == 74400
            assert 1000+b+50000+hi == 74600
            assert 75010+b+1000-(b+1600) == 74410
            assert 75010+b+37505-F(a,2)+F(a,2)-b-38000 == 74515
            cuts += 1
    assert 12500+3200+12500-38000 < 0
    assert 74980 > 5*14990 and 2*14990 > 22500 and 2*12490 > 22500
    assert 18*12490 < exp_bounds(1)[0]*100000
    assert F(".7501") - F(".006") - F(".74965") == -F(".00555")
    assert F(".00555")/6 == F(".000925")
    assert 1 - 1/(1+F(".00555")*F(".69")) > F(".003")
    assert F(24)/F(".003") < 2**13
    assert F(H+1, 2**(H//2)) + 2*F(".694")/H < F(".0003")
    assert 2*F(4,3)*30*2**13 < 2**20
    assert F(".00045")+F(".0003")-F(".000925") < -F(".0001")
    assert 25*18*(144*F(1,2**156)+F(1,2**500)) < F(1,2**140)
    assert 6*14990>75010 and 75010-50000<25300<26000-600
    assert 3*7498>8*2811 and 5*7501<18*2084 and 6*1249<7498
    assert 2*134<270 and 2*320-3060<260
    assert 1+270+max(5000+2084,10000-2811)==7460
    assert 1+7501+max(260-320,3001-3060)==7443
    assert 1+7501-1499-1249+2501==7255
    assert 2*F("2.72")*F("1.19")<7 and F("1.19")**4>2
    assert 18*1250<exp_bounds(1)[0]*10000
    assert 4*7498 > 3*9997 and 4*7501 < 3*10002
    assert 268*10002 < 269*10000
    assert 200+3*H < F(".9997")*(210+20*(H+1))
    assert exp_bounds(1)[0] > F("2.7") and F("2.7")**9 > H
    assert 220+5*9 < F(".10")*H and 3*F("2.72")**4 < 6**3
    assert 6*F("1.19")<8
    assert 2500-268+1==2233 and 2233+1==2234
    assert 2250-2234-10==6
    assert 2*134==268 and 270+max(7189,7084)==7459
    assert 10000-2540==5000+2460==7460
    assert 9997*2543>10000*2542 and 10002*2457<10000*2458
    assert F(28125,10)-2543>268 and 2457-2084>268
    assert 2501+2543==5044 and 2501-2457==44
    assert 4500+1250-5044==706 and 3*2250//2-3126-44==205
    assert 4000+1250-5044==206 and F(8000,3)-2501-44>121
    assert 2*2*4**2*2**201<=2**210
    assert 9997*2502>10000*2501 and 3*9997>25000
    assert 3000-2543==2457-2000==457
    print("constants OK; affine endpoint checks", cuts)


def oriented(w):
    return w[0] > 0 or (w[0] == 0 and w[1] > 0)


def height(w):
    return max(map(abs,w))


def shortest(xi,d):
    L = isqrt(d)
    hits = [(u,v) for u in range(L+1) for v in range(-L,L+1)
            if oriented((u,v)) and (u%d,v%d) in xi]
    h = min(map(height,hits))
    return [w for w in hits if height(w) == h]


def nested_lines(i,records):
    # Canonical true-order bins in (4840), small capacity for the tests.
    count=0
    stable=0
    Y=2**i
    grid=[2**k for k in range(2*i+1)]
    for reverse in (False,True):
        for cap in (1,2):
            active=sorted(records,key=lambda row:row[0],reverse=reverse)
            previous=None
            seen=set()
            while active:
                rows=defaultdict(lambda:defaultdict(set))
                number=Counter()
                for p,D,Q,xi,eta,high in active:
                    rows[D,(Q,xi)][eta].update(high)
                    number[D]+=1
                mass={(D,key):F(sum(map(len,unions.values())),key[0])
                      for (D,key),unions in rows.items()}
                for D in number:
                    assert sum(w for (D0,xi),w in mass.items() if D0==D)<=number[D]
                weights=Counter()
                for (D,key),w in mass.items():
                    weights[key]+=2*Y*cp["I"](D//key[0])*w/D
                assert max(weights.values())<=Y**2 and min(weights.values())>=1
                line_lists={}
                for t in grid:
                    hist=Counter(xi for (D,xi),w in mass.items() if w>=t)
                    if hist:
                        for u in grid:
                            if u>max(hist.values()):
                                break
                            line_lists[t,u]={xi for xi,n in hist.items() if n>=u}
                    ids={xi for xi,n in weights.items() if n>=t}
                    if ids:
                        line_lists[t,0]=ids
                if previous is not None:
                    assert all(a<=previous[k] for k,a in line_lists.items())
                previous=line_lists
                remove=set()
                for pos,select in line_lists.items():
                    if 0<len(select)<=cap:
                        assert pos not in seen
                        seen.add(pos)
                        remove.update(select)
                assert len(remove)<=len(line_lists)*cap
                if remove:
                    active=[row for row in active if (row[2],row[3]) not in remove]
                else:
                    stable+=1
                    assert (cap+1)*max(weights.values())<=2*sum(weights.values())
                    assert (cap+1)*sum(w*w for w in weights.values())<=2*sum(weights.values())**2
                    for B in set(mass.values()):
                        hist=Counter(xi for (D,xi),w in mass.items() if w>=B)
                        half=Counter(xi for (D,xi),w in mass.items() if 2*w>=B)
                        assert sum(2*n>=max(hist.values()) for n in half.values())>cap
                        orders={D for (D,xi),w in mass.items() if 2*w>=B}
                        assert 4*max(number.values())*len(orders)>cap*B*max(hist.values())
                    active=active[1:]
                count+=1
    return count,stable


def group_tests():
    # Cross-window grouping is allowed for the product divisibility checks.
    members = defaultdict(set)
    top = defaultdict(set)
    directions = defaultdict(set)
    rows = defaultdict(set)
    row_counts = Counter()
    primitive = set()
    shared = defaultdict(set)
    projected_orders = defaultdict(list)
    blocks = defaultdict(list)
    general = defaultdict(list)
    events = Counter()
    seen = set()
    for p in fk.inert_primes(7,2**18-1):
        h,g = fk.periods(p)
        if lcm(h,g) > 2400:
            continue
        P = Label(p)
        seen.add(p)
        events["labels"] += 1
        events["equal"] += h==g
        events["top_power"] += P.a>1
        events["prime_C"] += len(factors(P.C))==1 and factors(P.C)[0][1]==1
        events["repeated_low_factor"] += any(e>1 for _,e in factors(P.r))
        r,Q,D = P.r,P.Q,P.D
        lines = {d:line(P,d) for d in divisors(r)}
        full = shortest(lines[r],r)
        high = line(P,Q)
        assert len(high)==Q
        for d,xi in lines.items():
            shared[Q,d,xi].update(full)
            i=((D**4).bit_length()-1)//3
            assert 2**(3*i)<=D**4<2**(3*i+3)
            record=(p,D,Q,xi,lines[r],high)
            general[Q.bit_length()-1,d,i].append(record)
            if fk.is_prime(d):
                projected_orders[Q,d,i].append(record)
                if P.a==1:
                    blocks[Q.bit_length()-1,d,i].append(record)
            events["projections"] += 1
            assert frozenset((i%d,j%d) for i,j in lines[r])==xi
            b = D//d
            assert b == Q*(r//d)
            row = D,d,xi
            low = lines[r]
            key = row,low
            rows[row].add(key)
            top[key].update(high)
            row_counts[row]+=1
            shortest_points=shortest(xi,d)
            events["ties"]+=len(shortest_points)>1
            for w in shortest_points:
                events["vectors"]+=1
                u,v=w
                assert height(w)**2<=d
                members[b,w].add(p)
                directions[b,w].add(row)
                f=gcd(u,v)
                u0,v0=u//f,v//f
                primitive.add((u0,v0))
                events["nonprimitive"]+=f>1
                events["nonprimitive_equal"]+=f>1 and h==g
                assert d%f==0 and (d//f)**2>=d
                assert gcd(u0,v0)==1 and oriented((u0,v0))
                assert f==next(i for i in range(1,f+1) if (u0*i%d,v0*i%d) in xi)
                for s in divisors(d//f):
                    assert frozenset((u0*i%s,v0*i%s) for i in range(s))==lines[s]
                    assert P.C*D*2==p-1 and ((p-1)//2)%(Q*s)==0
                    assert pow(9,u0*((p-1)//s),p)==pow(25,v0*((p-1)//s),p)
                    events["projected_tests"]+=1
                if h==g and d>1:
                    assert gcd(u0,d//f)==gcd(v0,d//f)==1
    assert {23,67,1399,6991}<=seen
    m = {}
    for row,keys in rows.items():
        D,d,xi=row
        q=max(s for s,_ in factors(D))
        Q=q**dict(factors(D))[q]
        m[row]=sum(F(len(top[key]),Q) for key in keys)
        assert all(len(top[key])<=Q*Q for key in keys)
        assert 1<=m[row]<=row_counts[row]
        if d>1 and d==D//Q:
            events["heavy_low_rows"]+=m[row]>1
            events["strict_union_discount"]+=m[row]<row_counts[row]
    for (b,w),ps in members.items():
        u,v=w
        A=9**(b*max(u,0))*25**(b*max(-v,0))
        B=9**(b*max(-u,0))*25**(b*max(v,0))
        delta=abs(A-B)
        assert 0<delta<=225**(b*height(w))
        assert delta%prod(ps)==0
        occupied = sum(m[row] for row in directions[b,w])
        assert occupied<=len(ps)
        events["products"]+=1
        events["cross_D_products"]+=len({row[0] for row in directions[b,w]})>1
    for (u,v),(x,y) in combinations(primitive,2):
        R=max(abs(u),abs(v),abs(x),abs(y))
        assert (u*y-v*x)**2>=1
        assert (u*u+v*v)*(x*x+y*y)<=4*R**4
        events["determinants"]+=1
    for (Q,d,xi),vectors in shared.items():
        for (u,v),(x,y) in combinations(vectors,2):
            det=u*y-v*x
            assert det%d==0
            if d>1 and det:
                events["shared_det"]+=1
                assert abs(det)>=d
    assert events["heavy_low_rows"] and events["nonprimitive_equal"]
    assert events["shared_det"]>0
    assert events["cross_D_products"] and events["strict_union_discount"]
    for (Q,d,i),records in projected_orders.items():
        steps,stable=nested_lines(i,records)
        events["nested_steps"]+=steps
        events["stable_tables"]+=stable
    for (b,d,i),records in blocks.items():
        steps,stable=nested_lines(i,records)
        events["block_steps"]+=steps
        events["stable_blocks"]+=stable
        events["mixed_blocks"]+=len({row[2] for row in records})>1
    for (b,d,i),records in general.items():
        steps,stable=nested_lines(i,records)
        events["general_steps"]+=steps
        events["stable_general"]+=stable
        sub=[row for row in records if fk.periods(row[0])==(row[1],row[1])
             and fk.is_prime((row[0]-1)//(2*row[1]))]
        if sub:
            steps,stable=nested_lines(i,sub)
            events["prime_equal_steps"]+=steps
            events["stable_prime_equal"]+=stable
    assert min(events["stable_tables"],events["stable_blocks"],events["mixed_blocks"])>0
    print("true labels p<2^18, D<=2400",dict(sorted(events.items())))


def support_tests():
    # Finite integer checks of dyadic vector counts and multiplicity factors.
    supports=0
    for A in (1,2,4,8,16,32,64):
        for B in (1,2,4,8,16,32,64):
            vectors=[(u,v) for u in range(1-2*A,2*A) for v in range(1-2*B,2*B)
                     if A<=max(1,abs(u))<2*A and B<=max(1,abs(v))<2*B and (u or v)]
            assert len(vectors)<=16*A*B
            assert all(height(w)<2*max(A,B) for w in vectors)
            supports+=1
    greedy=0
    for d in range(3,8000,2):
        ps=[s for s,e in factors(d) for _ in range(e)]
        for lo in (2,3,5,10,13,31,127):
            hi=max(max(ps),min(lo**2,lo*max(ps)))
            if d<=hi:
                continue
            if max(ps)>=lo:
                result=max(ps)
            else:
                result=1
                for s in ps:
                    result*=s
                    if result>=lo:
                        break
            assert d%result==0 and lo<=result<=hi
            greedy+=1
    print("dyadic vector boxes", supports, "greedy divisors", greedy)


def repeated_row():
    # A single low line, two actual primes, prime common indices and equal orders.
    ps=(68896759,127951123)
    Q=1640399
    assert fk.is_prime(Q)
    counts=[]
    for p,C in zip(ps,(7,13)):
        assert fk.is_prime(p) and fk.is_prime(C) and p%4==3
        P=Label(p)
        assert P.h==P.g==P.D==3*Q and P.Q==Q and P.j==26 and P.C==C
        assert pow(3,(p-1)//2,p)==p-1
        assert line(P,3)==frozenset((i,i) for i in range(3))
        # Test equality of the top lines by their point counts in one small box.
        t=isqrt(Q)
        cols=[pow(25,3*v,p) for v in range(-t,t+1)]
        counts.append(sum(cols.count(pow(9,3*u,p)) for u in range(1,t+1)))
    assert counts==[2,1]
    assert pow(9,Q,prod(ps))==pow(25,Q,prod(ps))
    m=F(2*Q-1,Q)
    assert 1<m<2
    print("equal-order prime-index pair",ps,"parity 10 j=26 r=3 top box",counts,"m",m)


def rough():
    valid=contents=distinct=0
    for q in fk.primes_upto(61)[2:]:
        for m in (3,4):
            for ps in combinations_with_replacement(fk.primes_upto(q-1)[1:],m):
                r=prod(ps)
                D=q*r
                if D<=q**3 or ps[0]**6<=D:
                    continue
                valid+=1
                distinct+=len(set(ps))==m
                assert all(s**18<=D**5 and (q*s)**8>D**3 for s in ps[:-1])
                assert all((s*s*q)**6<D**5 for s in ps[:-1])
                assert ps[0]**3*q<=D
                for b in divisors(r):
                    if b*b>r:
                        continue
                    contents+=1
                    assert r//b>q
                    s=next(t for t in ps if (r//b)%t==0)
                    assert s**6>D and s**18<=D**5 and (q*s)**8>D**3
    true=0
    for p in (11551,1332319):
        assert fk.is_prime(p)
        P=Label(p)
        r,q,D=P.r,P.q,P.D
        assert P.h==P.g==D and q==P.Q and D>q**3 and P.C==3
        assert min(s for s,_ in factors(D))**6>D
        xi=line(P,r)
        for u,v in shortest(xi,r):
            b=gcd(u,v)
            assert r%b==0 and r//b>q
            s=min(t for t,_ in factors(r//b))
            assert s**6>D and s**18<=D**5 and (q*s)**8>D**3
            assert (u//b%s,v//b%s) in line(P,s)
            true+=1
    assert valid>distinct>0
    print("rough q<=61 orders",valid,"squarefree",distinct,"contents",contents,
          "shortest vectors p=11551,1332319",true)


def mass_tests():
    # Integer bin inequalities used in (4825), including the cyclic boundary.
    cases=0
    for n in range(4,70):
        vals=[(37*i**2+5*i+11*n)%109 for i in range(n)]
        idx=sorted(range(n), key=lambda i:-vals[i])
        Z=sum(vals)
        for B in range(1,n):
            vals[idx[B-1]]=0
            assert max(vals)*(B+1)<=Z
            assert sum(x*x for x in vals)*(B+1)<=Z*Z
            near=sum(vals[i]*(vals[i-1]+vals[i]+vals[(i+1)%n]) for i in range(n))
            assert near*(B+1)<=3*Z*Z
            cases+=1
    print("near-angle cyclic bin budgets", cases)
    # Reverse ownership in (4512), with arbitrary omissions of individual labels.
    tests=0
    for Q in (3,5,9,25,27):
        lines=[{(i,i*a%Q) for i in range(Q)} for a in (1,2,4,1,10,7)]
        used=set()
        owned=[]
        for s in reversed(lines):
            owned.append(s-used)
            used.update(s)
        owned.reverse()
        assert sum(map(len,owned))==len(used)
        for mask in range(1<<len(lines)):
            keep=[i for i in range(len(lines)) if (mask>>i)&1]
            mass=sum(len(owned[i]) for i in keep)
            assert mass<=len(set().union(*(lines[i] for i in keep)))
            tests+=1
    print("top ownership subsets",tests)


if __name__=="__main__":
    constants()
    group_tests()
    repeated_row()
    rough()
    support_tests()
    mass_tests()
