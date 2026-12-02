import argparse
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import combinations, product
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
P = (7,19,31,11,71)
P5 = (43,127,211,631,883)
M = prod(P)
R = 10**20
PHASES = tuple(product(range(2),range(18)))
LEFT = tuple(product(*(range(p) for p in P[:2])))
RIGHT = tuple(product(*(range(p) for p in P[2:])))


def pin_check():
    src = loads((HERE/"source-map.json").read_text())["sources"]
    for x in src:
        b = (HERE/x["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == x["git_blob"], x
    manifest = HERE/"manifest.json"
    if manifest.exists():
        for x in loads(manifest.read_text())["files"]:
            data=(HERE/x["path"]).read_bytes()
            assert len(data)==x["bytes"] and sha256(data).hexdigest()==x["sha256"], x
    print("frozen Git blobs",len(src))


def phase_lists():
    return [tuple(i for i,(c,d) in enumerate(PHASES)
                  if (r-3**c-5**d)%8 in (0,1,2,4,5)
                  and ((r-5**d)%3 or (r-5**d)%27 in (9,18))) for r in range(216)]


def ordmod(a,p):
    return next(k for k in range(1,p) if pow(a,k,p)==1)


def cells(primes, labels):
    # Independent inclusion–exclusion on collision histograms, using every
    # nonempty projection of the joint label table (including the full table).
    result = np.full(primes,len(labels),dtype=np.int16)
    vals = np.asarray(labels)
    for size in range(1,len(primes)+1):
        for axes in combinations(range(len(primes)),size):
            h = np.zeros(tuple(primes[i] for i in axes),dtype=np.int16)
            np.add.at(h,tuple(vals[:,i] for i in axes),1)
            shape = tuple(primes[i] if i in axes else 1 for i in range(len(primes)))
            if size%2:
                result -= h.reshape(shape)
            else:
                result += h.reshape(shape)
    assert 0 <= result.min() <= result.max() <= len(labels)
    return result.ravel()


def build_packets():
    orders = [(ordmod(9,p),ordmod(5**18,p)) for p in P]
    assert lcm(*(o[0] for o in orders[:2])) == 9
    assert all(o[1]==1 for o in orders[:2])
    assert lcm(*(o[0] for o in orders[2:])) == 105
    assert lcm(*(o[1] for o in orders[2:])) == 5
    for u in range(315):
        assert u%9%3==u%105%3
    assert len({(u%9,u%105) for u in range(315)}) == sum(
        a%3==b%3 for a,b in product(range(9),range(105))) == 315

    left = np.empty((36,len(LEFT),3),dtype=np.int16)
    right = np.empty((len(RIGHT),36,3),dtype=np.int16)
    for i,(c,d) in enumerate(PHASES):
        def label(u,v,primes):
            return [(pow(3,c+2*u,p)+pow(5,d+18*v,p))%p for p in primes]

        for r in range(3):
            left[i,:,r] = cells(P[:2],[label(u,0,P[:2]) for u in range(r,9,3)])
            labels = [label(u,v,P[2:]) for u,v in product(range(r,105,3),range(5))]
            right[:,i,r] = cells(P[2:],labels)
    return left,right


def class_packets(right):
    ids, counts, reps, inverse = {}, [], [], []
    for i,packet in enumerate(right):
        key = packet.tobytes()
        index = ids.get(key)
        if index is None:
            index=len(counts)
            ids[key]=index
            counts.append(0)
            reps.append(i)
        counts[index]+=1
        inverse.append(index)
    assert len(counts)==7552 and sum(counts)==len(RIGHT)
    return right[reps], np.asarray(counts,dtype=np.int32), np.asarray(inverse)


def direct_control(left, packet, inverse, lists):
    # Four fixed literal target tuples, independently checked in one CRT
    # modulus by gcd over the entire 315x5 grid in every phase.
    fixtures = ((3,3,3,3,3),(0,0,0,0,0),(6,18,30,10,70),(4,15,16,7,52))
    for seed in fixtures:
        address = sum(a*(M//p)*pow(M//p,-1,p) for a,p in zip(seed,P))%M
        ell,ri = LEFT.index(seed[:2]), RIGHT.index(seed[2:])
        direct=[]
        for i,(c,d) in enumerate(PHASES):
            up = [pow(3,c+2*u,M) for u in range(315)]
            vp = [pow(5,d+18*v,M) for v in range(5)]
            n = sum(gcd(x+y-address,M)==1 for x,y in product(up,vp))
            assert n == int(left[i,ell]@packet[inverse[ri],i])
            direct.append(n)
        if seed==(3,3,3,3,3):
            winner=max(lists[11],key=lambda i:(direct[i],-i))
            assert PHASES[winner]==(0,5) and direct[winner]==1341
    print("literal CRT controls",len(fixtures)*len(PHASES),"phase/count comparisons; r=11 winner (0,5) at 1341")


def lower_gains():
    d0=prod(F(p-1,p) for p in P)
    assert d0==F(2268000,3220063)
    W=F(7,4)
    inert=[p for p in range(7,35802,4) if all(p%t for t in range(2,isqrt(p)+1))]
    assert len(inert)==1913
    assert prod(F(p,p-1) for p in inert if p not in P)<W
    K=F(15007470831624601,14371504259765625)
    L5=prod(1+F(p-q,p*p*(q-1)) for p,q in zip(P5,(7,6,5,4,3)))
    assert L5==F(415071128604735251419050,412182348413972756153689)
    K5=K/L5
    C,D,E=(F(x,10**24) for x in (271772074279126736580,759407019371064967,291803558458345998))
    k=C-D
    old_probability=lambda v: E+(1-E)*k*v/(1+k*v)
    gains=[0]*1095
    for n in range(1095,1576):
        m=F(n,1575)/d0
        J=K5/m
        U=W*m
        c=(U-m)/(U*J-1)
        pi=(U-m)/(U-c)
        assert 0<c<m<U and pi/c+(1-pi)/U==J
        # Independent evaluation by subtracting the extremal two-point mean.
        value=old_probability(J)-pi*old_probability(1/c)-(1-pi)*old_probability(1/U)
        assert value>F(83,10**11)
        floor=(R*value.numerator)//value.denominator
        assert F(floor,R)<=value<F(floor+1,R)
        gains.append(floor)
    return gains


def integrate(left, packet, weights, lists, gains):
    scores = np.stack([left[i]@packet[:,i,:].T for i in range(36)])
    assert scores.dtype==np.int16 and 0<=scores.min()<=scores.max()<=1575
    assert int(weights.sum())*len(LEFT)==M==3220063
    unique={}
    for eligible in dict.fromkeys(lists):
        # Integer reduction on phase axis; add exact integer column weights
        # using separate score histograms, not a floating point bincount.
        best=np.maximum.reduce([scores[i] for i in eligible])
        low,high=int(best.min()),int(best.max())
        assert 1095<=low<=high<=1575
        hist=np.zeros(1576,dtype=np.int64)
        for lrow in best:
            np.add.at(hist,lrow,weights)
        count=int(hist.sum())
        assert count==M
        total=sum(int(h)*g for g,h in zip(gains,hist))
        digest=sha256(dumps(hist.tolist(),separators=(",",":")).encode()).hexdigest()
        unique[eligible] = {"seed_addresses":count,"min_winner":low,"max_winner":high,
                            "refund_total_on_1e20_grid":total,"histogram_sha256":digest}
    assert len(unique)==114
    return [{"r":r,**unique[eligible]} for r,eligible in enumerate(lists)]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--ledger",type=Path)
    args=parser.parse_args()
    pin_check()
    lists=phase_lists()
    left,right=build_packets()
    packet,weights,inverse=class_packets(right)
    direct_control(left,packet,inverse,lists)
    rows=integrate(left,packet,weights,lists,lower_gains())
    assert len(rows)==216 and all(row["seed_addresses"]==M for row in rows)
    total=sum(row["refund_total_on_1e20_grid"] for row in rows)
    least=min(row["refund_total_on_1e20_grid"] for row in rows)
    assert (total,least)==(75064209517827598188,337574579856702998)
    weakest=[row["r"] for row in rows if row["refund_total_on_1e20_grid"]==least]
    assert weakest==[18,42,66,90,114,138,162,186,210]
    assert total%(216*M*100)==34376594988
    assert least%(M*100)==87884298
    gain_global,gain_slice=total//(216*M*100),least//(M*100)
    assert (gain_global,gain_slice)==(1079231954,1048347749)
    log=(HERE/"sources/367/root.log").read_text().splitlines()
    frozen=next(line for line in log if line.startswith("2 "))
    assert frozen=="2 224885250841757 227577731963248 [23, 131]"
    _,a,b,*_=frozen.split()
    cap=(int(a)-gain_global,int(b)-gain_slice)
    assert cap==(224884171609803,227576683615499)
    print(len(packet),len(set(lists)),min(x["min_winner"] for x in rows),max(x["max_winner"] for x in rows))
    print(total, least)
    print(gain_global,gain_slice)
    print(*cap)
    print(weakest)
    if args.ledger:
        args.ledger.write_text(dumps({"score_denominator":R,"probability_denominator":10**18,
                                     "slice_rows":rows,"weakest_refund_slices":weakest,
                                     "old_worst_absolute_slices":[23,131],
                                     "new_actual_maximizing_slice_determined":False},indent=2)+"\n")


if __name__=="__main__":
    main()
