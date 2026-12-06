from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from time import perf_counter

# Frozen #1434 Pell source. All counted sets are finite signed windows.

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256


M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400


B = (39480499, 2496966)


def mul(a, b, m):
    x,z = a
    u,v = b
    return (x*u+250*z*v)%m, (x*v+z*u)%m


def pell(e, m):
    a,b = (1,0),B
    while e:
        if e&1:
            a = mul(a,b,m)
        b,e = mul(b,b,m),e//2
    return a


def W(z):
    return 100*z**4+36*z*z+5


def active_rows():
    rows, primes = {},0
    for p in range(3,65001,4):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        primes += 1
        state = origin = pell(2*R,p)
        step = pell(2*M,p)
        chi = 1 if pow(250,(p-1)//2,p)==1 else -1
        roots = []
        for t in range(p-chi):
            if W(state[1])%p==0:
                roots.append(t)
            state = mul(state,step,p)
            if state==origin:
                T = t+1
                break
        else:
            raise AssertionError(p)
        if not roots:
            continue
        assert (p-chi)%T==0 and gcd(p,T)==1
        q = p*p
        jump = pell(2*M*T,q)
        assert tuple(a%p for a in jump)==(1,0)
        lifts = []
        for a in roots:
            at = pell(2*(R+M*a),q)
            u = W(at[1])%q
            v = W(mul(at,jump,q)[1])%q
            assert u%p==v%p==0
            b = a+T*((-(u//p)*pow(((v-u)//p)%p,-1,p))%p)
            assert W(pell(2*(R+M*b),q)[1])%q==0
            lifts.append(b)
        rows[p] = T,roots,lifts
    assert (primes,len(rows),sum(len(a) for _,a,_ in rows.values())) == (3257,103,221)
    pin = [(p,(T,A,[b%p for b in J])) for p,(T,A,J) in rows.items()]
    assert sha256(repr(pin).encode()).hexdigest() == (
        "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
    return rows


def join(a,m,b,n):
    d = gcd(m,n)
    if (b-a)%d:
        return None
    r = n//d
    return a+m*((b-a)//d*pow(m//d,-1,r)%r if r>1 else 0),m*r


def finite(components, lo, hi):
    den = prod(a[1] for a in components)
    lookup = []
    for _,d,loss,_ in components:
        by_modulus = defaultdict(dict)
        for a,m,c in loss:
            by_modulus[m][a] = c
        lookup.append((d,tuple(by_modulus.items())))
    stats = [0,0,0]

    @cache
    def inverse(m,n):
        return pow(m,-1,n) if n>1 else 0

    def suffix(i,x,scale):
        for d,groups in lookup[i:]:
            loss = sum(table.get(x%m,0) for m,table in groups)
            if loss:
                assert 0 <= loss <= d
                if loss==d:
                    return 0
                scale = scale//d*(d-loss)
        return scale

    def visit(i,a,m,scale,coef,first,last):
        if first==last:
            stats[1] += 1
            return coef*suffix(i,a+m*first,scale)
        stats[0] += 1
        answer = coef*scale*(last-first+1)
        for j in range(i,len(components)):
            _,d,loss,_ = components[j]
            next_scale = scale//d
            for b,n,c in loss:
                r = a+m*((b-a)*inverse(m,n)%n)
                period = m*n
                f,g = (lo-1-r)//period+1,(hi-r)//period
                stats[2] += 1
                if f<=g:
                    answer += visit(j+1,r,period,next_scale,-coef*c,f,g)
        return answer

    return Q(visit(0,0,1,den,1,lo,hi),den),tuple(stats)


def multiplicity(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m


def literal_w(k,m):
    e = 2*(R+M*k)
    z = pell(abs(e),m)[1]
    return W(z)%m  # W is even, so inversion leaves the value unchanged.


def lift(p,a,m,e):
    h = p**e
    q = h*p
    at = pell(2*(R+M*a),q)
    jump = pell(2*M*m,q)
    assert tuple(x%h for x in jump)==(1,0)
    f = W(at[1])%q
    g = W(mul(at,jump,q)[1])%q
    assert f%h==g%h==0
    t = (-(f//h)*pow(((g-f)//h)%p,-1,p))%p
    b = a+m*t
    assert literal_w(b,q)==0
    return b


def block_tables(rows,lo,hi):
    groups = []
    for p,(T,_,_) in rows.items():
        period = p*T
        part,remaining = [p],[]
        for m,old in groups:
            if gcd(m,period)>1:
                part.extend(old)
                period = lcm(m,period)
            else:
                remaining.append((m,old))
        groups = remaining+[(period,part)]
    out = []
    for period,part in groups:
        terms = {(0,1):1}
        for p in sorted(part):
            T,A,J = rows[p]
            factors = [(0,1,1)]+[(a,T,-1) for a in A]
            factors += [(b,T*p,1) for b in J if multiplicity(b,T*p,lo,hi)]
            after = defaultdict(int)
            for (a,m),c in terms.items():
                for b,n,d in factors:
                    key = join(a,m,b,n)
                    if key is not None:
                        after[key] += c*d
            terms = {key:c for key,c in after.items() if c}
        loss = {key:-c for key,c in terms.items()}
        loss[0,1] = loss.get((0,1),0)+1
        out.append((period,1,[(a,m,c) for (a,m),c in loss.items() if c],None))
    assert len(out)==92
    assert all(gcd(a[0],b[0])==1 for i,a in enumerate(out) for b in out[i+1:])
    return sorted(out,key=lambda a:-a[0])


def cap_pass(rows, k):
    return all(k%T not in A or k%(p*T) in J
               for p,(T,A,J) in rows.items())


def exact_depth(p, k, e):
    assert literal_w(k,p**e)==0
    while True:
        f = literal_w(k,p**(e+1))
        if f:
            assert f%p**e==0
            return e,f//p**e
        e += 1


def make_shells(rows,lo,hi):
    shells=[]
    pending={}
    for p,(T,_,J) in rows.items():
        for b in J:
            e,a,m=2,b,T*p
            while n:=multiplicity(a,m,lo,hi):
                if n==1:
                    k=a+m*((lo-1-a)//m+1)
                    pending[p,k]=e
                    break
                child=lift(p,a,m,e)
                if e%2 and n>multiplicity(child,m*p,lo,hi):
                    terms=[(a,m,1)]
                    if multiplicity(child,m*p,lo,hi):
                        terms.append((child,m*p,-1))
                    shells.append((p,e,terms))
                a,m,e=child,m*p,e+1
    return shells,pending


def enumerate_shells(rows,shells,lo,hi):
    points=set()
    work=0
    for _,_,terms in shells:
        a,m,_=terms[0]
        limits=range((lo-1-a)//m+1,(hi-a)//m+1)
        work+=len(limits)
        if len(terms)==2:
            b,n,_=terms[1]
            points.update(a+m*j for j in limits if (a+m*j)%n!=b)
        else:
            points.update(a+m*j for j in limits)
    return points, sum(cap_pass(rows,k) for k in points),work


def union_sources(shells,lo,hi):
    shellterms=[t for _,_,t in shells]
    H=len(shellterms)
    @cache
    def cnt(a,m):
        return multiplicity(a,m,lo,hi)
    stats=[0,0,0]
    def intersect(a,b):
        ans=defaultdict(int)
        for r,m,x in a:
            for s,n,y in b:
                stats[0]+=1
                key=join(r,m,s,n)
                if key is not None and cnt(*key):
                    ans[key]+=x*y
        return [(r,m,x) for (r,m),x in ans.items() if x]
    def count(terms):
        return sum(c*cnt(a,m) for a,m,c in terms)
    graph=[set() for _ in shellterms]
    edges=[]
    for i in range(H):
        for j in range(i+1,H):
            overlap = count(intersect(shellterms[i],shellterms[j]))
            if overlap:
                stats[1]+=1
                graph[i].add(j)
                edges.append((i,j,overlap))
    union=defaultdict(int)
    def record(terms,adj,sign):
        stats[2]+=1
        for a,m,c in terms:
            union[a,m]+=sign*c
        for j in sorted(adj):
            ext=intersect(terms,shellterms[j])
            if count(ext):
                record(ext,adj & graph[j],-sign)
    for i in range(H):
        record(shellterms[i],graph[i],1)
    return {k:v for k,v in union.items() if v},tuple(stats),edges


def restricted(blocks, lo, hi, seeds):
    stats=Counter()
    @cache
    def project(m,n):
        g = gcd(m,n)
        N = n//g
        inv=pow(m//g,-1,N) if N>1 else 0
        return g,N,inv
    total=0
    for (a,m),sign in seeds.items():
        L,U=(lo-1-a)//m+1,(hi-a)//m
        if L>U: continue
        pulled=[]
        for _,_,loss,_ in blocks:
            atoms=defaultdict(int)
            for b,n,c in loss:
                stats['projection']+=1
                g,N,v = project(m,n)
                if (b-a)%g: continue
                r=(b-a)//g*v%N
                if multiplicity(r,N,L,U):
                    atoms[r,N]+=c
            atoms = {k:v for k,v in atoms.items() if v}
            if atoms=={(0,1):1}:
                stats['constant zero']+=1
                break
            if atoms:
                pulled.append(tuple((r,n,c) for (r,n),c in atoms.items()))
        else:
            tables=[]
            for atoms in pulled:
                look=defaultdict(dict)
                for r,n,c in atoms:
                    look[n][r]=c
                tables.append(tuple(look.items()))

            @cache
            def point_pass(i,t):
                stats['point']+=1
                return int(all(sum(tab.get(t%n,0) for n,tab in row)==0 for row in tables[i:]))

            @cache
            def sub(i,a,m):
                stats['states']+=1
                f,l=(L-1-a)//m+1,(U-a)//m
                if f>l:return 0
                if f==l:return point_pass(i,a+m*f)
                ans=l-f+1
                for j in range(i,len(pulled)):
                    for r,n,c in pulled[j]:
                        stats['join']+=1
                        v=project(m,n)[2]
                        b=a+m*((r-a)*v%n)
                        M=m*n
                        if multiplicity(b,M,L,U):
                            ans-=c*sub(j+1,b,M)
                return ans
            total+=sign*sub(0,0,1)
            stats['cache']+=sub.cache_info().hits + point_pass.cache_info().hits
            point_pass.cache_clear()
            sub.cache_clear()
    return total,dict(stats)



def promotion_count(rows, pending, seeds):
    sites = set()
    failures = set()
    for (p,k),e in pending.items():
        if not cap_pass(rows,k):
            continue
        covered = sum(c for (a,m),c in seeds.items() if k%m==a)
        assert covered in (0,1)
        if covered:
            continue
        sites.add(k)
        v,_ = exact_depth(p,k,e)
        if v%2:
            failures.add(k)
    return len(sites),len(failures)

def check_overlaps(rows, shells, edges):
    controls = {
        (823,1439):(865571009591549, True, (572,770)),
        (823,3547):(-560158064815864, False, (155,2726)),
    }
    assert len(edges)==2
    for i,j,overlap in edges:
        p,e,left = shells[i]
        q,f,right = shells[j]
        k,passes,digits = controls[p,q]
        assert overlap==1 and e==f==3
        assert sum(c for a,m,c in left if k%m==a)==1
        assert sum(c for a,m,c in right if k%m==a)==1
        assert cap_pass(rows,k)==passes
        for r,digit in zip((p,q),digits):
            assert literal_w(k,r**4)==digit*r**3
    return sum(int(controls[shells[i][0],shells[j][0]][1])
               for i,j,_ in edges)

def main():
    parser = ArgumentParser()
    parser.add_argument('--benchmark-14',action='store_true',
                        help='also run the slower physical benchmark at 10^14')
    parser.add_argument('--check-cap',action='store_true',
                        help='replay both full depth-two CRT counts in Python')
    opt = parser.parse_args()
    rows = active_rows()
    cases = [
        (10**12,81,0,76645,85771,1761212070084,30,23,1761211993416),
        (10**13,140,0,767227,857913,17612120685383,44,42,17612119918114),
        (10**14,218,0,7672859,8579609,None,None,None,None),
        (10**15,225,2,76729250,None,None,None,None,None),
    ]
    for h,nsh,ng,want,physical,cap,unknown,odd,answer in cases:
        lo,hi = -h,h
        shells,pending = make_shells(rows,lo,hi)
        assert len(shells)==nsh
        start = perf_counter()
        seeds,gwork,edges = union_sources(shells,lo,hi)
        blocks = block_tables(rows,lo,hi)
        correction,work = restricted(blocks,lo,hi,seeds)
        compressed_sec = perf_counter()-start
        assert len(edges)==ng and correction==want
        raw = sum(c*multiplicity(a,m,lo,hi) for (a,m),c in seeds.items())
        if physical is not None:
            assert raw==physical
        print('compressed',h,correction,raw,len(seeds),gwork,work,
              'seconds',round(compressed_sec,6),flush=True)

        if h<=10**13 or (h==10**14 and opt.benchmark_14):
            start = perf_counter()
            sites,observed,visits = enumerate_shells(rows,shells,lo,hi)
            elapsed = perf_counter()-start
            assert (observed,len(sites))==(correction,raw)
            print('enumerated',h,observed,len(sites),visits,
                  'seconds',round(elapsed,6),flush=True)
            del sites

        if cap is not None:
            # Exact base counts from #3097 (10^12) and the independent
            # integer CRT replay (10^13). --check-cap replays both.
            if opt.check_cap:
                total,_ = finite(blocks,lo,hi)
                assert total==cap
            unresolved,new_odd = promotion_count(rows,pending,seeds)
            assert (unresolved,new_odd)==(unknown,odd)
            assert cap-correction-new_odd==answer
            print('literal',h,cap,correction,unresolved,new_odd,answer,flush=True)

        if h==10**15:
            assert check_overlaps(rows,shells,edges)==1
            # Two edges rule out triangles. Check that summing all of
            # the individual restricted shells would add one extra.
            individual = Counter()
            for _,_,terms in shells:
                for a,m,c in terms:
                    individual[a,m] += c
            assert restricted(blocks,lo,hi,individual)[0]==correction+1
            parts = [restricted(block_tables(rows,l,u),l,u,seeds)[0]
                     for l,u in ((lo,-1),(0,hi))]
            assert parts==[38364607,38364643] and sum(parts)==correction
            print('signed split',parts,'individually summed',correction+1)

if __name__ == '__main__':
    main()
