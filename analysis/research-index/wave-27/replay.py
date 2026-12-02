#!/usr/bin/env python3
"""Independent #356 cross-check of the physical catalog and two native controls."""
from array import array
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
Y = 5_000_000
BASE = {5, 7, 11, 13, 17, 23, 29, 43, 67, 73, 79, 97, 131}
P = 14313820977786159949514260155877218653109836317364232438000000
Q = P // 9
GAPS = (37,41,47,59,83,103,107,139,367,439,499,523)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sieve(limit):
    # Store the smallest divisor of composite odd numbers only.
    spf = array('I', [0]) * (limit//2+1)
    for p in range(3, isqrt(limit)+1, 2):
        if not spf[p//2]:
            for i in range(p*p, limit+1, 2*p):
                if not spf[i//2]:
                    spf[i//2] = p
    return spf


def factors(n, spf):
    out = {}
    while n > 1:
        q = 2 if n % 2 == 0 else spf[n//2] or n
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        out[q] = e
    return out


def minimal_order(base, m, group_order, primes):
    order = group_order
    for q in primes:
        while order % q == 0 and pow(base, order//q, m) == 1:
            order //= q
    require(pow(base,order,m)==1, 'power order')
    return order


def order_factors(n, primes):
    out = {}
    for q in primes:
        while n % q == 0:
            n //= q
            out[q] = out.get(q,0)+1
    require(n==1,'order prime factorization')
    return out


def depth_threshold(q):
    e = 1
    while 2*q**(e+1) <= Y:
        e += 1
    return e


def physical_catalogue(panel):
    spf = sieve(Y)
    sha_catalogue, sha_prefix = sha256(), sha256()
    hand = {11, 151, 223, 37, 22271, 347779}
    examples, omitted = {}, []
    groups = defaultdict(list)
    depths = [factors_small_parent(P), factors_small_parent(Q)]
    count, h_count, bridge, frozen, prefix = 0, 0, 0, 0, 0
    frozen_candidates = set()
    for p in range(5, Y+1, 2):
        if spf[p//2]:
            continue
        count += 1
        m = p if p % 4 == 3 else p*p
        group = p-1 if m == p else p*(p-1)
        candidates = tuple(factors(p-1,spf)) + ((p,) if m != p else ())
        a = minimal_order(9,m,group,candidates)
        b = 1 if p==5 else minimal_order(5**18,m,group,candidates)
        orders = [order_factors(a,candidates), order_factors(b,candidates)]
        q = max({*orders[0],*orders[1]})
        e = max(d.get(q,0) for d in orders)
        sha_catalogue.update(f'{p}\t{m}\t{a}\t{b}\t{q}\t{e}\n'.encode())
        if p in hand:
            examples[p]=(m,a,b,q,e)
        hard = p>=q*q
        h_count += hard
        in_bridge = hard or p in BASE or 101<q<=2213
        bridge += in_bridge
        fixed = in_bridge and (q<=101 or e<depth_threshold(q))
        frozen += fixed
        in_prefix = hard or p in BASE or (q>101 and p<2*q**(e+1))
        if in_prefix:
            prefix += 1
            sha_prefix.update(f'{p}\n'.encode())
        else:
            frozen_candidates.add(p)
            if p not in panel:
                omitted.append(p)
        require(not fixed or in_prefix, 'bridge row outside prefix in frozen base')
        if fixed:
            add_orders(depths,orders)
        elif in_prefix:
            require(q>101 and p<2*q**(e+1), 'wing condition')
            if p==q:
                require(p%4==1 and e==1, 'physical main digit')
            else:
                t,r=divmod(p-1,2*q**e)
                require(r==0 and 1<=t<q, 'order of wing row')
            groups[q,e].append(orders)
    require(len(frozen_candidates)==80 and panel<=frozen_candidates, 'fixed panel membership')
    require((count,h_count,bridge,frozen,prefix)==(348511,53474,66260,58496,348431),'physical sizes')
    require(tuple(omitted)==GAPS and count-len(omitted)==348499,'final physical gaps')
    require(sha_catalogue.hexdigest()=='f63298bf4d170fb0d831f52ef9643eef1bed5635aaa2566f810fd2067d46b6fc','full catalog digest')
    require(sha_prefix.hexdigest()=='6b6d97538bd22cb3f13a578512dab800aab61309771fbd1229b7609806cb3c8c','inherited prefix digest')
    axis_groups = 0
    axis_slacks = []
    for (q,e), rows in sorted(groups.items()):
        first = [r for r in rows if r[0].get(q,0)==e]
        second = [r for r in rows if r[0].get(q,0)!=e]
        require(len(rows)<q,'fresh subgroup capacity')
        for axis, sub in enumerate((first,second)):
            if not sub:
                continue
            require(depths[axis].get(q,0)<e and all(r[axis].get(q,0)==e for r in sub),'nonfresh restoration digit')
            axis_groups += 1
            axis_slacks.append((q-len(sub),q,e,axis,len(sub)))
        for row in rows:
            add_orders(depths,row)
    require((axis_groups,len(groups),min(axis_slacks))==(195222,195211,(106,107,3,0,1)), 'restoration groups')
    return dict(rows=count,hard=h_count,bridge=bridge,retained_before_restoration=frozen,
                inherited_prefix=prefix,covered=count-len(omitted),gaps=omitted,
                axis_groups=axis_groups,combined_groups=len(groups),min_axis_slack=min(axis_slacks),
                catalog_sha256=sha_catalogue.hexdigest(),prefix_sha256=sha_prefix.hexdigest(),
                examples=examples)


def factors_small_parent(n):
    # The frozen low periods have no prime factor above 101.
    out = {}
    for q in range(2,102):
        while n%q==0:
            n//=q
            out[q]=out.get(q,0)+1
    require(n==1,'unexpected low parent primes')
    return out


def add_orders(depths,orders):
    for depth, fs in zip(depths,orders):
        for q,e in fs.items():
            depth[q]=max(depth.get(q,0),e)


def controls(examples):
    # m=223 at the two real low parents. Any physical row p>=5 with target
    # zero reads 2 or 10, except the eventual p=5 row which reads 1 or 9,
    # if y is a positive multiple of all its periods. This uses the catalog.
    m,a,b,*_=examples[223]
    require(P%a==0 and Q%b==0,'row 223 must already be read by frozen parent')
    lifts=[[pow(9,x+i*P,m)+pow(5,18*(j+1)*Q,m) for i,j in product(range(2),repeat=2)]
           for x in (0,1)]
    require([set(z%m for z in row) for row in lifts]==[{2},{10}],'literal row 223')
    # Fresh-digit boundary outside the height cutoff, retained earlier indices.
    p=5062103
    require(all(p%d for d in range(2,isqrt(p)+1)), 'boundary physical prime')
    exact=minimal_order(9,p,p-1,(2,131,139)),minimal_order(5**18,p,p-1,(2,131,139))
    require(exact==(131*139**2,)*2 and p<2*139**3,'boundary orders')
    old_y_periods=[examples[u][2] for u in (347779,22271)]
    from math import lcm
    y=lcm(Q,*old_y_periods)
    # Across both nominal 139-digits, old rows never change and the boundary
    # row hits the same literal forbidden residue at every pair.
    step_x=lcm(P,*(examples[u][1] for u in (347779,22271)))
    def value(x,y):
        return (pow(9,x,p)+pow(5,18*y,p))%p
    require(step_x%exact[0]==y%exact[1]==0,'frozen depth along both axes')
    xs=[pow(9,P+i*step_x,p) for i in range(139)]
    ys=[pow(5,18*(y+j*y),p) for j in range(139)]
    hits=sum((a+b)%p==969766 for a,b in product(xs,ys))
    require(hits==139**2,'physical frozen-digit countercontrol')

    # Direct mod-25 frame for two anchor rows and the opposing 29^2
    # orientation at the same literal state. No independence substitution.
    stripes=[0]*5
    for x,y0 in product(range(25),repeat=2):
        if all((pow(3,1+2*x,p)+pow(5,18*y0,p))%p!=t for p,t in ((11,10),(151,0))):
            stripes[x%5]+=1
    counts=Counter((v-3*u)%841 for u,v in product(
        [pow(81,x,841) for x in range(203)], [pow(5,18*j,841) for j in range(203)]))
    require(stripes==[120,95,95,95,120] and counts[4]==max(counts.values())==87,'joint sign frame')
    return {
      'row223': {'modulus':m,'periods':[a,b],'phase':[0,0],'old_targets':0,'new_target':2,
                 'frozen_low_parent_labels':[2,10],'lifts_per_parent_checked':4},
      'beyond_cutoff':{'prime':p,'main_index':139,'depth':2,'orders':exact,'frozen_by_rows':[347779,22271],
                       'forbidden_target':969766,'lift_pairs_hitting':hits,'lift_pairs_total':139**2},
      'sign':{'phase':[1,0],'anchor_targets':[10,0],'alive_by_x_mod_5':stripes,'stripe_denominator':125,
               'unconditional':str(Fraction(sum(stripes),625)),'max_conditional':str(Fraction(max(stripes),125)),
               'opposing_targets_mod_25_841':[3,4],'raw_bound':str(Fraction(87,5*203**2)),
               'literal_join':str(Fraction(87*120,5*203**2*125))}
    }


if __name__=='__main__':
    specification=json.loads((ROOT/'scope.json').read_bytes())
    panel=set(specification['physical_rows']['fixed_panel'])
    catalogue=physical_catalogue(panel)
    print(json.dumps({'catalogue':catalogue,'controls':controls(catalogue['examples'])},
                     ensure_ascii=False,sort_keys=True,indent=2))
