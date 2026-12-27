"""Plan or evaluate authorized exact §9.1 pair shards on a saved panel."""
import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import asdict, dataclass
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd, isqrt
from pathlib import Path

PARITIES = tuple(product(range(2), repeat=2))


def strip(h, ell):
    while h % ell == 0:
        h //= ell
    return h


def band(ell):
    for ceiling, label in ((31, "head<=31"), (100, "31<ell<=100"),
                           (300, "100<ell<=300"), (1000, "300<ell<=1000")):
        if ell <= ceiling:
            return label
    return "ell>1000"


def size_bin(n):
    return (n-1).bit_length()


@dataclass(frozen=True)
class Pair:
    p: int
    q: int
    ell: int
    h: int
    k: int
    j: int
    l: int

    @property
    def shared(self):
        h,k,j,l = (strip(x,self.ell) for x in (self.h,self.k,self.j,self.l))
        return gcd(h,j),gcd(k,l)

    @property
    def coarse_dot(self):
        d,e = self.shared
        a,b = self.h*self.k,self.j*self.l
        fp,fq = min(self.h,self.k),min(self.j,self.l)
        return min(fp*fq, fp*min(self.j//d,self.l//e), fq*min(self.h//d,self.k//e))

    def haar(self,dot):
        d,e = self.shared
        return Fraction(dot*d*e,self.h*self.k*self.j*self.l)

    @property
    def schedule_c(self):
        """Factor for an unordered Haar term: both orientations, I, and round denominator."""
        low = strip(self.h*self.k*self.j*self.l,self.ell)
        weight = Fraction(2) if self.ell>31 else Fraction(8,3)
        for r in prime_factors(low):
            weight *= Fraction(4,3) if r<=31 else 2
        return weight

    @property
    def cost(self):
        """Integer work proxy. It is not a CPU or memory limit."""
        d,e = self.shared
        area = d*e
        if area == 1:
            return 4*(marginal_proxy(self.p,self.h,self.k)+marginal_proxy(self.q,self.j,self.l))
        gp,gq = gcd(self.h,self.k),gcd(self.j,self.l)
        reps = (1+(self.p-1)//gp)*(1+(self.q-1)//gq)
        return 4*(self.h*self.k+self.j*self.l + reps*area*area)

    @property
    def key(self):
        return (self.p,self.q)


def marginal_proxy(p,h,k):
    if h == k == (p-1)//2:
        return 128
    return p*p.bit_length()+h+k


@lru_cache(maxsize=4096)
def prime_factors(n):
    q = 2
    factors = []
    while q*q <= n:
        if n % q == 0:
            factors.append(q)
            n = strip(n,q)
        q += 1
    if n > 1:
        factors.append(n)
    return tuple(factors)


def make_plan(raw, limit):
    if not 0 < limit <= 250_000:
        raise ValueError("invalid work-unit proxy limit")
    rows = csv.DictReader(raw.decode("ascii").splitlines(), delimiter="\t")
    if rows.fieldnames != ["p","h3","h5","top","top_pp","H"]:
        raise ValueError("unexpected period header")
    rounds = defaultdict(list)
    previous = 3
    for row in rows:
        p,h,k,ell,_,H = (int(row[key]) for key in rows.fieldnames)
        if not (previous < p <= 30_000 and p%4==3 and prime_factors(p)==(p,) and
                0<h<p and 0<k<p and (p-1)%h==0 and (p-1)%k==0
                and ell>1 and ell==max(prime_factors(h*k),default=1) and H==max(h,k)):
            raise ValueError(f"invalid prefix row {p}")
        rounds[ell].append((p,h,k))
        previous = p
    buckets = defaultdict(list)
    deferred = []
    summary = defaultdict(lambda: [0,0,0,Fraction(0),Fraction(0)])
    for ell, members in rounds.items():
        for (p,h,k),(q,j,l) in combinations(members,2):
            pair = Pair(p,q,ell,h,k,j,l)
            d,e = pair.shared
            bucket = (band(ell),size_bin(max(h*k,j*l)),size_bin(d*e))
            row = summary[bucket]
            row[0] += 1
            row[1] += pair.cost
            row[2] += pair.cost > limit
            coarse = pair.haar(pair.coarse_dot)
            row[3] += coarse
            row[4] += coarse*pair.schedule_c
            if pair.cost > limit:
                deferred.append(pair)
            else:
                buckets[bucket].append(pair)
    shards = []
    for key,pairs in sorted(buckets.items()):
        chunk, cost = [], 0
        for pair in pairs:
            if cost+pair.cost > limit:
                shards.append(chunk)
                chunk,cost = [],0
            chunk.append(pair)
            cost += pair.cost
        if chunk:
            shards.append(chunk)
    return dict(input_sha256=sha256(raw).hexdigest(), rows=sum(map(len,rounds.values())),
                proxy_limit=limit, shards=[[asdict(p) for p in chunk] for chunk in shards],
                deferred=[asdict(p) for p in deferred],
                buckets=[[*key,*row[:3],str(row[3]),str(row[4])] for key,row in sorted(summary.items())])


def orbit(base, p, length):
    points = [1]
    for _ in range(1,length):
        points.append(points[-1]*base%p)
    if len(set(points)) != length or points[-1]*base%p != 1:
        raise ValueError("inconsistent native order")
    return points


def representatives(p,h,k,d,e,c):
    x,y = orbit(9,p,h),orbit(25,p,k)
    g = gcd(h,k)
    step_x = h//g
    gamma = pow(9,step_x,p)
    step_y = y.index(gamma)
    fibres = defaultdict(Counter)
    u,v = c
    for a,b in product(range(h),range(k)):
        z = (3**u*x[a]+5**v*y[b])%p
        fibres[z][a%d,b%e] += 1
    unseen = set(fibres)
    reps = []
    while unseen:
        z = min(unseen)
        reps.append(fibres[z])
        t = z
        for _ in range(g if z else 1):
            unseen.remove(t)
            t = t*gamma%p
    return reps,(step_x%d,step_y%e)


def shift_subgroup(d,e,*generators):
    group = {(0,0)}
    queue = [(0,0)]
    for a,b in queue:
        for x,y in generators:
            step = ((a+x)%d,(b+y)%e)
            if step not in group:
                group.add(step)
                queue.append(step)
    return sorted(group)


def cosets(d,e,shifts):
    labels = {}
    for a,b in product(range(d),range(e)):
        if (a,b) not in labels:
            for x,y in shifts:
                labels[(a+x)%d,(b+y)%e] = (a,b)
    return labels


def profile(histogram, labels):
    items = defaultdict(list)
    for cell,count in histogram.items():
        items[labels[cell]].append(count)
    return {cell:sorted(counts,reverse=True) for cell,counts in items.items()}


def upper_bound(first,second):
    # Every allowed translation permutes entries within each coset.
    bound = 0
    for cell in first.keys() & second.keys():
        a,b = first[cell],second[cell]
        rearranged = sum(x*y for x,y in zip(a,b))
        cauchy = isqrt(sum(x*x for x in a)*sum(y*y for y in b))
        bound += min(rearranged,cauchy,sum(a)*b[0],sum(b)*a[0])
    return bound


def maximize(first,second,d,e,shifts):
    labels = cosets(d,e,shifts)
    lhs = [(x,profile(x,labels)) for x in first]
    rhs = [(x,profile(x,labels)) for x in second]
    best,tested,pruned = 0,0,0
    for (a,pa),(b,pb) in product(lhs,rhs):
        if upper_bound(pa,pb) <= best:
            pruned += 1
            continue
        for x,y in shifts:
            tested += 1
            best = max(best,sum(n*b.get(((i+x)%d,(j+y)%e),0) for (i,j),n in a.items()))
    return best,tested,pruned


def packed_orbit(values, scale, p):
    coefficients = bytearray(2*p)
    for v in values:
        coefficients[2*(scale*v%p)] = 1
    return int.from_bytes(coefficients,"little")


def marginal_maxima(p,h,k):
    if h == k == (p-1)//2:
        for base in (9,25):
            if pow(base,h,p)!=1 or any(pow(base,h//r,p)==1 for r in prime_factors(h)):
                raise ValueError("inconsistent quadratic-residue order")
        # Nonzero fibre count is (p-2-(s+t)*chi(z)+s*t)/4.
        # The zero fibre has h points for opposite signs and zero otherwise.
        return [(p+1)//4 if (pow(3,i*h,p)*pow(5,j*h,p))%p==1 else h
                for i,j in PARITIES]
    x,y = orbit(9,p,h),orbit(25,p,k)
    spectra = []
    for i,j in PARITIES:
        a,b = packed_orbit(x,3**i,p),packed_orbit(y,5**j,p)
        # Ordinary coefficients are <= min(h,k) < 2**16; folding counts
        # the cyclic fibre without any carries into adjacent coefficients.
        digits = (a*b).to_bytes(4*p,"little")
        values = [digits[t]+256*digits[t+1] for t in range(0,4*p,2)]
        spectra.append(max(a+b for a,b in zip(values[:p],values[p:],strict=True)))
    return spectra


def evaluate(pair):
    d,e = pair.shared
    if d*e == 1:
        # Each marginal can choose its own target. There is no phase alignment.
        return [a*b for a,b in zip(marginal_maxima(pair.p,pair.h,pair.k),
                                   marginal_maxima(pair.q,pair.j,pair.l),strict=True)]
    out = []
    for c in PARITIES:
        first,g = representatives(pair.p,pair.h,pair.k,d,e,c)
        second,h = representatives(pair.q,pair.j,pair.l,d,e,c)
        out.append(maximize(first,second,d,e,shift_subgroup(d,e,g,h))[0])
    return out


def canonical(payload):
    return json.dumps(payload,sort_keys=True,separators=(",",":")).encode()


def plan_id(plan):
    return sha256(canonical(plan)).hexdigest()


def work(plan,index):
    shards = plan["shards"]
    if not 0 <= index < len(shards):
        raise ValueError("unknown shard")
    pairs = [Pair(**row) for row in shards[index]]
    for pair in pairs:
        p,q,ell,h,k,j,l = asdict(pair).values()
        if not (3<p<q<=30_000 and p%4==q%4==3 and prime_factors(p)==(p,)
                and prime_factors(q)==(q,) and all(0<x<r and (r-1)%x==0
                      for x,r in ((h,p),(k,p),(j,q),(l,q)))
                and ell>1 and max(prime_factors(h*k),default=1)==ell
                and max(prime_factors(j*l),default=1)==ell):
            raise ValueError("invalid pair specification")
    if sum(pair.cost for pair in pairs) > min(plan["proxy_limit"],250_000):
        raise ValueError("shard exceeds proxy cap")
    return dict(plan=plan_id(plan),shard=index,
                pairs=[[p.p,p.q,evaluate(p)] for p in pairs])


def merge(plan,receipts):
    """Verify provenance and completeness of trusted worker outputs, then sum."""
    seen = set()
    costs = defaultdict(lambda: [Fraction(0) for _ in PARITIES])
    schedule = defaultdict(lambda: [Fraction(0) for _ in PARITIES])
    key = plan_id(plan)
    for receipt in receipts:
        index = receipt["shard"]
        if type(index) is not int or index in seen or receipt["plan"]!=key or not 0<=index<len(plan["shards"]):
            raise ValueError("foreign or duplicate receipt")
        seen.add(index)
        for raw, row in zip(plan["shards"][index],receipt["pairs"],strict=True):
            pair = Pair(**raw)
            p,q,dots = row
            if (p,q)!=pair.key or len(dots)!=4 or any(type(x) is not int or not 0<=x<=pair.coarse_dot for x in dots):
                raise ValueError("invalid pair receipt")
            for i,dot in enumerate(dots):
                haar = pair.haar(dot)
                costs[pair.ell][i] += haar
                schedule[pair.ell][i] += haar*pair.schedule_c
    if len(seen)!=len(plan["shards"]):
        raise ValueError("missing shard receipts")
    return dict(plan=key, complete_panel=not plan["deferred"],
                deferred_pairs=len(plan["deferred"]),
                unordered_haar_by_top={ell:list(map(str,x)) for ell,x in sorted(costs.items())},
                schedule_c_ordered_by_top={ell:list(map(str,x)) for ell,x in sorted(schedule.items())})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode",required=True)
    p = modes.add_parser("plan")
    p.add_argument("prefix", type=Path)
    p.add_argument("--limit",type=int,default=250_000)
    w = modes.add_parser("work")
    w.add_argument("plan",type=Path)
    w.add_argument("shard",type=int)
    m = modes.add_parser("merge")
    m.add_argument("plan",type=Path)
    m.add_argument("receipts",type=Path)
    args = parser.parse_args()
    if args.mode == "plan":
        result = make_plan(args.prefix.read_bytes(),args.limit)
    else:
        plan = json.loads(args.plan.read_text())
        result = (work(plan,args.shard) if args.mode=="work" else
                  merge(plan,[json.loads(r) for r in args.receipts.read_text().splitlines()]))
    print(canonical(result).decode())


if __name__ == "__main__":
    main()
