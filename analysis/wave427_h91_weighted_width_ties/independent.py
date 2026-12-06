#!/usr/bin/env python3
"""Wave 427: independent progression sieve for exact H91 width signatures."""
from collections import Counter
from dataclasses import dataclass
from hashlib import sha1, sha256
from heapq import merge
from itertools import groupby
from json import loads
from math import lcm
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
LOW, HIGH = 1999999990000001, 2000000010000001
LEFT, SPAN = 1000000003000000, 2**20
RIGHT = LEFT+SPAN-1
FIXED_CUTOFF = 100000


@dataclass(frozen=True)
class Row:
    prime: int
    periods: tuple
    residue_layers: tuple
    left_odd: int
    left_hits: tuple
    clipped: tuple
    ceilings: tuple

    def depth(self, representative):
        return max((d for d,m in enumerate(self.periods[:-1],1)
                    if representative%m==0),default=0)


def starts(a,m,lo,hi):
    return range(lo+(a-lo)%m,hi+1,m)


def hits(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m


def occupancy(m,lo=LOW,hi=HIGH):
    return hits(0,m,lo,hi)


def load_orbit():
    path=HERE/"prior_roots.py"
    assert sha256(path.read_bytes()).hexdigest()=="863baffdb340304351aae7fcf2fc50a9c9cbbb169cad5e417464ea62500ac990"
    ns=run_path(str(path))
    return ns["SignedOrbit"](*ns["sources"]())


def exact_odd(orbit,p,lo,hi):
    # Depth one is a signed difference of residue-class counts. Every
    # address that survives to depth two is evaluated individually.
    T,roots=orbit.roots[p]
    return sum(hits(a,T,lo,hi)-hits(b,p*T,lo,hi)
               +sum(orbit.depth(p,k,2)[0]%2 for k in starts(b,p*T,lo,hi))
               for a,(b,_) in roots.items())


def row_tables(orbit):
    rows=[]
    for p,(T,roots) in sorted(orbit.roots.items()):
        if occupancy(T)==0:
            continue
        periods=[T,p*T]
        remainders=[tuple(sorted(roots)),tuple(roots[a][0] for a in sorted(roots))]
        derivatives=tuple(roots[a][1] for a in sorted(roots))
        # Keep the repair modulus even when there is no width aligned at it.
        while occupancy(periods[-1]):
            m=periods[-1]
            e=len(periods)
            remainders.append(tuple(orbit.lift(p,z,m,e,s)
                                    for z,s in zip(remainders[-1],derivatives)))
            periods.append(m*p)
        counts=[0]+[sum(hits(z,m,LEFT,RIGHT) for z in rr)
                    for m,rr in zip(periods,remainders)]
        odd=exact_odd(orbit,p,LEFT,RIGHT)
        clip=[0]
        ceilings=[0]
        for d in range(1,len(periods)):
            # Parity of min(v,d) is the alternating sum of the nested
            # indicators [v>=1] - [v>=2] + ... + (-1)^(d-1)[v>=d].
            clipped=sum((-1)**(i+1)*counts[i] for i in range(1,d+1))
            guaranteed=(SPAN//periods[d])*len(remainders[d]) if d%2 else 0
            clip.append(clipped)
            ceilings.append(odd-counts[d+1]+clipped-guaranteed)
        rows.append(Row(p,tuple(periods),tuple(remainders),odd,
                        tuple(counts),tuple(clip),tuple(ceilings)))
    return rows


def color(width,periods):
    return lcm(*(p for p in periods if width%p==0))


def lattice(periods,lo,hi):
    # Reverse generator order versus the published replay. Descendants
    # of a discarded join would have to be multiples inside the same cut.
    live={1}
    for p in sorted(periods,reverse=True):
        layer={lcm(z,p) for z in live}
        live|={z for z in layer if occupancy(z,lo,hi)}
    return live


def ordered_hits(m,lo,hi):
    return ((w,m) for w in starts(0,m,lo,hi))


def width_colors(periods,lo,hi):
    # Sieve the literal integer widths using sorted arithmetic streams.
    # One group per physical width, with no use of the lattice/pruning.
    streams=(ordered_hits(m,lo,hi) for m in sorted(periods))
    for width,group in groupby(merge(*streams),lambda x:x[0]):
        yield width,lcm(*(m for _,m in group))


def exact_rank(orbit,rows,w,by_prime):
    signed=[]
    for row in rows:
        d=row.depth(w)
        if not d:
            continue
        p=row.prime
        r=exact_odd(orbit,p,LEFT+w,RIGHT+w)
        outgoing=row.left_hits[d+1]
        incoming=sum(hits(z,row.periods[d],LEFT+w,RIGHT+w)
                     for z in row.residue_layers[d])
        value=row.left_odd+r-outgoing-incoming
        assert value<=row.ceilings[d]
        lo_lift=row.left_odd-row.clipped[d]
        ri_lift=r-row.clipped[d]
        if d%2:
            assert -outgoing<=lo_lift<=0 and -incoming<=ri_lift<=0
            assert incoming>=len(row.residue_layers[d])*(SPAN//row.periods[d])
        else:
            assert 0<=lo_lift<=outgoing and 0<=ri_lift<=incoming
        assert by_prime[p] is row
        signed.append((p,d,row.left_odd,r,outgoing,incoming,value))
    return sum(r[-1] for r in signed),signed


def tiny_control():
    pp=(2,3,5,9,19)
    lo,hi=30,30
    states=lattice(pp,lo,hi)
    assert states=={1,2,3,5,6,10,15,30}
    assert dict(width_colors(pp,lo,hi))=={30:30}
    # Endpoints are closed. 6 at 30 is feasible despite not occurring as an exact signature.
    assert occupancy(6,lo,hi)==1 and occupancy(6,lo+1,lo+1)==0
    print("tiny feasible/realized",len(states),1)


def main():
    pins=loads((HERE/"PINNED-HEADS.json").read_bytes())
    for n,blob in pins["blobs"].items():
        raw=(HERE/n).read_bytes()
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob
    tiny_control()
    orbit=load_orbit()
    rows=row_tables(orbit)
    by_prime={r.prime:r for r in rows}
    assert len(rows)==103
    periods={m for row in rows for m in row.periods[:-1]}
    assert len(periods)==134
    states=lattice(periods,LOW,HIGH)
    assert len(states)==3407 and all(color(z,periods)==z and occupancy(z)>0 for z in states)
    signatures={z:tuple((r.prime,d) for r in rows if (d:=r.depth(z)))
                for z in states}
    assert len(set(signatures.values()))==len(states)
    ceilings={z:sum(by_prime[p].ceilings[d] for p,d in sig)
              for z,sig in signatures.items()}
    counted=Counter()
    selected=[]
    max_rows=0
    first_max_rows=None
    for w,representative in width_colors(periods,LOW,HIGH):
        counted[representative]+=1
        if ceilings[representative]>=FIXED_CUTOFF:
            selected.append(w)
        n=len(signatures[representative])
        if n>max_rows:
            max_rows=n
            first_max_rows=w
    counted[1]=HIGH-LOW+1-sum(counted.values())
    assert counted[1]>0 and set(counted)<=states
    # Check every divisibility count by summing over all realized signatures,
    # independently of the stream grouping that produced the histogram.
    for z in states:
        assert occupancy(z)==sum(n for m,n in counted.items() if m%z==0)
    absent=states-set(counted)
    assert len(counted)==3288 and len(absent)==119
    fingerprint=sha256("".join(f"{m} {n}\n" for m,n in sorted(counted.items())).encode()).hexdigest()
    print("native feasible/realized",len(states),len(counted),"unrealized",len(absent),
          "empty",counted[1],"histogram SHA-256",fingerprint)
    if absent:
        z=min(absent)
        memberships=Counter(color(w,periods) for w in starts(0,z,LOW,HIGH))
        assert sum(memberships.values())==occupancy(z) and z not in memberships
        assert (z,memberships)==(11279941,Counter({13321610321:1}))
        print("native missing exact signature",z,"widths",tuple(starts(0,z,LOW,HIGH)),
              "real signatures",sorted(memberships.items()))

    ranked=sorted(((exact_rank(orbit,rows,w,by_prime)[0],w) for w in selected),
                 key=lambda v:(-v[0],v[1]))
    assert len(set(selected))==len(selected)==13 and ranked[0]==(121375,1999999996826844)
    score_counts=Counter(score for score,_ in ranked)
    second=max(score for score in score_counts if score!=ranked[0][0])
    assert second==109728 and score_counts=={121375:1,109728:5,109726:6,109722:1}
    ties=[w for score,w in ranked if score==second]
    assert ties==[1999999992017877,1999999995223855,1999999998429833,
                  2000000003238800,2000000008047767]
    rest=max(v for m,v in ceilings.items() if m in counted and v<FIXED_CUTOFF)
    assert rest<=99928<second
    deep_real=max(ceilings[z] for z in counted if any(d>=2 for _,d in signatures[z]))
    deep_feasible=max(ceilings[z] for z in states if any(d>=2 for _,d in signatures[z]))
    assert deep_real<=deep_feasible==83244
    print("rank exact",ranked,"unscored upper",rest,
          "depth-two upper realized/feasible",deep_real,deep_feasible)
    for w in (ranked[0][1],*ties):
        score,ledger=exact_rank(orbit,rows,w,by_prime)
        print("native winner or runner",w,score,"signature",color(w,periods),ledger)

    assert (max_rows,first_max_rows)==(5,1999999990946788)
    assert exact_rank(orbit,rows,first_max_rows,by_prime)[0]==46896
    mixed_w=2000000001619537
    mixed,mixed_rows=exact_rank(orbit,rows,mixed_w,by_prime)
    assert mixed==67208
    print("native early five-row control",first_max_rows,46896,"mixed even case",mixed_w,mixed_rows)
    for w in (ranked[0][1],mixed_w):
        for p,d,_,r,_,incoming,saving in exact_rank(orbit,rows,w,by_prime)[1]:
            row=by_prime[p]
            print("parity",w,p,d,"clipped",row.clipped[d],"actual-in",r,
                  "next-in",incoming,"saving",saving,"row-bound",row.ceilings[d])

    best,w=ranked[0]
    raw=sum(exact_odd(orbit,p,LEFT,RIGHT)+exact_odd(orbit,p,LEFT+w,RIGHT+w)
            for p in orbit.roots)
    raw_floor=sum(exact_odd(orbit,p,LEFT,RIGHT)+len(roots)*(
                  SPAN//T-(-(-SPAN//(p*T))))
                  for p,(T,roots) in orbit.roots.items())
    assert (raw,raw-best,raw_floor,raw_floor-best)==(265394,144019,265081,143706)
    print("row visits",raw,raw-best,"uniform lower bounds",raw_floor,raw_floor-best)


if __name__=="__main__":
    main()
