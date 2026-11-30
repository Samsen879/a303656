"""Independent exact arithmetic controls for the fixed HC-LT audit."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from math import isqrt, lcm
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
RESIDUES = (10, 14)


def require(test, label):
    if not test:
        raise ValueError(label)


def emit(label, value):
    print(label, json.dumps(value, default=str, sort_keys=True))


def mean(values):
    return sum(values, F(0))/len(values)


def powers(base, maximum):
    value = 1
    while value <= maximum:
        yield value
        value *= base


def labels(X):
    return [(c,d,a+b) for c,a in enumerate(powers(3,X//2))
            for d,b in enumerate(powers(5,X//2)) if a+b<=X//2]


def prime_sieve(N):
    sieve = bytearray(b'\1')*(N+1)
    sieve[:2] = b'\0\0'
    for p in range(2,isqrt(N)+1):
        if sieve[p]:
            sieve[p*p::p] = b'\0'*((N-p*p)//p+1)
    return [p for p in range(2,N+1) if sieve[p]]


def norm_masks(X):
    """Odd valuation via the parity of divisibility by prime powers."""
    N = 2*X
    small = [0]*(N+1)
    large = [0]*(N+1)
    for p in prime_sieve(N):
        if p%4 != 3:
            continue
        bit = 1 << p
        target = small if p<=X//2 else large
        for pp in powers(p,N):
            if pp != 1:
                for j in range(pp,N+1,pp):
                    target[j] ^= bit
    return small,large


def tier(n):
    if n%24 in RESIDUES or n%120 in (16,116):
        return 0
    return 1 if n%24 in (16,20) else 2


def slices(X):
    H = labels(X)
    require([(c,d) for c,d,h in H if h==28]==[(1,2),(3,0)], 'original two labels at h=28')
    small,large = norm_masks(X)
    by_mod = Counter()
    true, survivors, false = 0,0,0
    targets = defaultdict(list)
    for n in range(X,2*X+1):
        norms = 0
        for c,d,h in H:
            m = n-h
            if small[m]:
                continue
            survivors += 1
            if not large[m]:
                true += 1
                norms += 1
                continue
            q = large[m].bit_length()-1
            require(large[m]==1<<q and m in (q,2*q) and q>X//2, 'unique bad decomposition')
            require(m!=2*q or h<n-X, 'strict even-target height')
            require(not(n%24 in RESIDUES or n%120==116), 'zero leakage')
            if n%24 in (16,20):
                require(c==0 and d%2==int(n%24==20), 'axis-only false label')
            if n%120==16:
                require((c,d)==(0,0) and q%60==7, 'one possible prime exception')
            false+=1
            by_mod[n%24]+=1
        targets[n%24].append(norms)
    require(survivors==true+false, 'literal decomposition')
    if X==4096:
        require((len(H), true,survivors,false)==(35,38041,50359,12318)
                and [by_mod[r] for r in (10,14,16,20)]==[0,0,182,127], 'pinned #1077 totals')
    moments = {}
    for r in RESIDUES:
        vals=targets[r]
        mu=mean(vals)
        sec=mean([v*v for v in vals])
        first=X+(r-X)%24
        mass=Counter()
        count=Counter()
        for i,v in enumerate(vals):
            x=(first+24*i)%7
            mass[x]+=v
            count[x]+=1
        conditional_square=F(sum(F(mass[t]**2,count[t]) for t in count),len(vals))
        projection=conditional_square-mu*mu
        residual=sec-conditional_square
        require(residual>=0 and projection>=0,'finite orthogonal energy identity')
        moments[r] = dict(size=len(vals),total=sum(vals),raw_second=sec,variance=sec-mu*mu,
                          mod7_projection=projection,mod7_residual=residual,zero=vals.count(0))
    if X==4096:
        require([moments[r]['variance'] for r in RESIDUES]==[F(18379,7225),F(22081,7225)],
                'finite #1080 centered variances')
        require([moments[r]['mod7_projection'] for r in RESIDUES]==[F(40093,578000),F(168089,578000)]
                and [moments[r]['mod7_residual'] for r in RESIDUES]==[F(84131,34000),F(94023,34000)],
                'finite actual-fiber #1080 projection and residual')
    emit('fixed',dict(X=X,labels=len(H),distinct=len({h for _,_,h in H}),
                      true=true,survivors=survivors,false=false,
                      bad_by_residue=[by_mod[r] for r in range(24)], boolean_moments=moments))


def tiers():
    density=Counter(tier(r) for r in range(120))
    require(density=={0:12,1:8,2:100}, 'three disjoint exact mod120 tiers')
    allowed=(4,8,10,14)
    rates=[sum((r-h)%24 in ((7,11,19,23) if r%2 else (14,22)) for h in allowed)
           for r in range(24)]
    require(sum(rates)==24 and all(rates[r]==0 for r in (10,14,16,20)), 'bad lead-term table')
    emit('tiers',dict(densities=[F(density[i],120) for i in range(3)], leading_numerators=rates))


def sum_two(n):
    return any(isqrt(n-a*a)**2==n-a*a for a in range(isqrt(n)+1))


def moving():
    X,k=2*3**24+20,14
    A=3**k
    H=labels(X)
    for r in RESIDUES:
        d0=int(r==14)
        for rho in range(r%8,32,8):
            residue=5**d0+2*A
            step=96*A
            anchor=(residue+3*A*((rho-residue)*pow(3*A,-1,32)%32))%step
            start=X+(anchor-X)%step
            cs=[c for c in range(0,8,2) if (3**c+5**d0-rho+8)%32==0]
            require(len(cs)==1, 'unique even exponent lane')
            shifts=[h for c,d,h in H if c>=k+1 and c%8==cs[0]
                    and (d-d0)%(8*A)==0 and 8*5**d<=X]
            counts=[]
            for n in range(start,2*X+1,step):
                require(n%24==r, 'actual progression is nested in a zero-leak slice')
                total=0
                for h in shifts:
                    u,rem=divmod(n-h,8*A)
                    require(rem==0 and u>0 and u%12==1, 'fixed-modulus quotient at both actual endpoints')
                    total+=sum_two(u)
                counts.append((n,total))
            ns=len(counts)
            S=sum(v for n,v in counts)
            T=sum(v*v for n,v in counts)
            if rho==r:
                require((ns,len(shifts),S,T)==(1230,2,1545,2475), 'pinned #1078 moving moments')
                controls=[next(n for n,v in counts if v==i) for i in range(3)]
                endpoints={10:[566690950090,565313455018,565772620042],
                           14:[566690950094,565313455022,565772620046]}
                require(controls==endpoints[r], 'published actual 0/1/2 controls')
            emit('moving',dict(r=r,rho=rho,modulus=step,labels=len(shifts),size=ns,first_total=S,
                               raw_second_total=T,variance=F(T,ns)-F(S,ns)**2,
                               zeros=sum(v==0 for n,v in counts)))


def binary_density(x, modulus=8):
    if modulus==2:
        return 1
    if x%2==0:
        return binary_density(x//2,modulus//2)
    return 2*int(x%4==1)


def axes(base, M, count):
    values=[]
    v=1
    for i in range(count):
        values.append((i%2,v))
        v=v*base%M
    require(v==1, 'closed power cycle')
    return values


def buckets(r,p,q=None):
    M = p*q if q else p
    period=lcm(2,p-1,q-1 if q else 1)
    raw=Counter()
    for (ci,a),(di,b) in product(axes(3,M,period),axes(5,M,period)):
        h8=(3 if ci else 1)+(5 if di else 1)
        h3=2 if di else 1
        w3=binary_density((r-h8)%8)*(1 if (r-h3)%3==0 else 4)
        raw[(a+b)%M]+=w3
    weight=[F(raw[i],3*period**2) for i in range(M)]
    require(sum(weight)==F(13,12), 'weighted exponent mean')
    return raw,weight,period


def partitions(r):
    raw,H,_=buckets(r,7,11)
    mu=F(13,12)
    Hp=[sum(H[i::7]) for i in range(7)]
    Hq=[sum(H[i::11]) for i in range(11)]
    # Inclusion-exclusion on the two divisibility indicators instead of
    # convolving each target with every address, as the pinned replay does.
    a,b=F(8,7),F(12,11)
    P=[a*mu-u for u in Hp]
    Q=[b*mu-u for u in Hq]
    J=[a*b*mu-b*Hp[i%7]-a*Hq[i%11]+H[i] for i in range(77)]
    for p,profile in [(7,P),(11,Q)]:
        _,single,_=buckets(r,p)
        require(single==[sum(H[i::p]) for i in range(p)], 'direct cycle matches joint marginal')
        require([mean(J[i::p]) for i in range(p)]==profile, 'target CRT marginal')
    def energy(v):
        return mean([(f-mu)**2 for f in v])
    mixed=mean([(x-P[i%7]-Q[i%11]+mu)**2 for i,x in enumerate(J)])
    e=[energy(P),energy(Q),mixed,energy(J)]
    expected={10:[F(29,23814),F(169,121000),F(29,20010375),F(3768871,1440747000)],
              14:[F(43,23814),F(169,121000),F(43,20010375),F(4616879,1440747000)]}
    require(e==expected[r] and sum(e[:3])==e[-1], 'both exact projected energy rows')
    triples={10:(F(71,63),F(263,252),F(419,378)),14:(F(83,84),F(845,756),F(817,756))}
    t=triples[r]
    require(P==[t[0] if i==0 else t[1] if i in (1,2,4) else t[2] for i in range(7)],
            'mod7 target weights')
    for p in (19,23,31):
        C,W,T=buckets(r,p)
        rem=sum(C.values())%p
        require(rem and energy([(1+F(1,p))*mu-w for w in W])>=F(rem*(p-rem),9*T**4*p*p),
                'integer bucket obstruction beyond fixed known primes')
    return dict(mean=mu,mod7=P,mod11=Q,mod77=J,address_bins_scaled=[raw[i] for i in range(77)],
                energies=e)


def sieve_local():
    # Independent finite controls for the literal v_p=1 exclusions.
    for p in (3,7,11,19):
        m=p*p
        for delta, expected in [(1,2*(p-1)),(p,p),(m,p-1)]:
            forbidden=sum((t%p==0 and t%m!=0) or
                          ((t+delta)%p==0 and (t+delta)%m!=0) for t in range(m))
            require(forbidden==expected, 'two affine forbidden families and degeneracies')
    emit('sieve control',dict(primes=[3,7,11,19],disjoint='2(p-1)',shift_multiple_p='p',
                              shift_multiple_p2='p-1'))


def main():
    for item in json.loads((ROOT/'source-map.json').read_text()):
        data=(ROOT/item['file']).read_bytes()
        require(sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==item['blob'],item['file'])
    for name,hash_ in json.loads((ROOT/'manifest.json').read_text()).items():
        require(sha256((ROOT/name).read_bytes()).hexdigest()==hash_,name)
    tiers()
    slices(4096)
    slices(8192)
    moving()
    sieve_local()
    table={r:partitions(r) for r in RESIDUES}
    emit('projection',table)
    saved=ROOT/'projections.json'
    if saved.exists():
        require(json.loads(json.dumps(table,default=str))==json.loads(saved.read_text()),'stored full target tables')

if __name__=='__main__':
    main()
