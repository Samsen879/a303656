#!/usr/bin/env python3
"""Independent compact exact controls for A303656 historical Wave 459."""
from collections import Counter
from fractions import Fraction as F
from math import floor, gcd


def progression(x, a, modulus):
    return range(floor((x-a)/modulus)+1, floor((2*x-a)/modulus)+1)


def capped_valuation(n, p, cap):
    for v in range(cap):
        if n % p != 0:
            return v
        n //= p
    return cap


def forbidden(n, label, p):
    return (n-label) % p == 0 and (n-label) % (p*p) != 0


def collision(modulus, enclosure, period3, period5):
    values = Counter()
    for c,d in enclosure:
        powers3 = [pow(3,c+4*i,modulus) for i in range(period3)]
        powers5 = [pow(5,d+4*j,modulus) for j in range(period5)]
        values.update((a+b)%modulus for a in powers3 for b in powers5)
    count = sum(values.values())
    return F(sum(m*m for m in values.values()),count*count)


def gram_control():
    p, m = 11, 432*343
    cases = (
        (4,((1,3),(3,1)),(3,1),(7,5)),
        (220,((1,1),(3,3)),(1,1),(3,7)),
    )
    for b,phase,(c,d),(e,f) in cases:
        s,t = 3**c+5**d,3**e+5**f
        assert (t-s)%p==0 and (t-s)%p**2!=0
        assert (b-s)%16==(b-t)%16==4 and s%3==t%3==2
        assert (c%4,d%4) in phase and (e%4,f%4) in phase
        h0 = collision(11,phase,5,5)
        h1 = collision(121,phase,5,55)
        assert h0 == F(13,125) and h0-h1 == F(26,275)

        # Derive each local least-squares contrast from its actual atom law.
        mul = Counter(int(forbidden(n,s,p))+int(forbidden(n,t,p))
                      for n in range(p*p))
        assert mul == {0:110,1:2,2:9}
        union = {int(k>0):sum(mul[j] for j in mul if (j>0)==(k>0))
                 for k in (0,1)}

        def fit(law):
            mean = F(sum(j*c for j,c in law.items()), p*p)
            moment2 = F(sum(j*j*c for j,c in law.items()), p*p)
            return mean/moment2, 1-mean*mean/moment2

        alpha0, mu0 = fit(mul)
        alpha1, mu1 = fit(union)
        assert (alpha0,alpha1)==(F(10,19),1)
        assert (mu0,mu1)==(F(2099,2299),F(10,11))
        gain = (mu0-mu1)/F(101,121)
        assert gain == F(9,1919) and gain*(h0-h1)==F(234,527725)

        a = b+432
        x = 1200*m + F(a,2) + F(1,4)
        totals = [F(0),F(0)]
        for k in progression(x,a,m):
            n = a+m*k
            reads = int(forbidden(n,s,p)) + int(forbidden(n,t,p))
            totals[0] += (1-alpha0*reads)**2
            totals[1] += (1-alpha1*int(reads>0))**2
        assert totals==[F(395921,361),F(1092)]
        assert len(progression(x,a,m))==1201
        assert len(progression(x-F(1,2),a,m))==1200
        assert a+2400*m<=2*x<a+2400*m+1
        print("#767", b, (s,t), len(progression(x,a,m)), totals, "gain", gain)

    # Obtain any required order directly from the complete unit group size.
    def order(base, mod, phi):
        return next(k for k in range(1,phi+1) if phi%k==0 and pow(base,k,mod)==1)
    for b,phase,_,_ in cases:
        probs = {}
        for i,j in ((1,1),(2,1),(1,2),(2,2),(0,1),(0,2)):
            mod = 11**i*31**j
            phi = (11**(i-1)*10 if i else 1)*31**(j-1)*30
            probs[i,j] = collision(mod,phase,order(81,mod,phi),order(625,mod,phi))
        both = probs[1,1]-probs[2,1]-probs[1,2]+probs[2,2]
        independent = F(26,275)*(probs[0,1]-probs[0,2])
        assert (both,independent)==(F(436,76725),F(1508,383625))
    print("#767 joint at 11/31 and the false marginal product", both, independent)


def odd_depth_control():
    p,x = 7,F(2**57)
    for (c,d,e,f), expected, expected_residuals in zip(
        ((3,1,5,7),(3,1,9,19),(3,19,17,21)),
        ((251902019973859,250234714822350),
         (292750996185837,291083691034328),
         (292750996185837,291778401514123)),
        ((F(-64,49),F(-2465,2401)),(F(-32,49),F(-897,2401)),
         (F(11,49),F(-11,343))),
    ):
        s,t = sorted((3**c+5**d,3**e+5**f))
        assert t<=2*x and s%16==t%16 and s!=t and c!=e and d!=f
        a = next(b for b in (4,220) if (b-t)%16==4)
        h = (t-s)//4
        start = F(a-t,4)
        assert start.denominator==1
        offset = int(start)
        assert offset%4==1 and offset%3 and (offset+h)%3
        slots = progression(x,a,432)
        lo,hi = slots.start,slots.stop-1
        values, residuals = [], []
        for r in (1,2):
            q = p**(2*r)
            keep = [k for k in range(q) if
                    capped_valuation(offset+108*k,p,2*r)%2==0 and
                    capped_valuation(offset+108*k+h,p,2*r)%2==0]
            values.append(sum((hi-k)//q-(lo-1-k)//q for k in keep))
            residuals.append(values[-1]-len(slots)*F(len(keep),q))
            v = capped_valuation(h,p,20)
            full = F(p,p+1)-F(1,(p+1)*p**v)
            assert 0<=F(len(keep),q)-full<=F(2,(p+1)*q)
        assert tuple(values)==expected and values[1]<values[0]
        assert tuple(residuals)==expected_residuals

        # Move the same native atom across both real window cuts.
        if h==19584:
            atom = a+432*200
            for cut, inclusion in ((F(atom)-F(1,4),True),
                                   (F(atom),False),
                                   (F(atom,2)-F(1,4),False),
                                   (F(atom,2),True)):
                assert t<=2*cut
                physical = [a+432*k for k in progression(cut,a,432)]
                lo_u,hi_u = (cut-t)/4,(2*cut-t)/4
                quotient = [u for u in range(floor(lo_u)+1,floor(hi_u)+1)
                            if (u-offset)%108==0]
                assert quotient == [(n-t)//4 for n in physical]
                assert (atom in physical)==inclusion
        print("#769", h, a, len(slots), values, residuals)


def labels(upper):
    c = 3
    result = []
    while 3**c+5<=upper:
        d = 1
        while (v:=3**c+5**d)<=upper:
            result.append((v,c,d))
            d += 2
        c += 2
    return result


def endpoint_control():
    P = 49*121
    for r, expected in (
        (1,(1249478,1249459,-19660748)),
        (2,(1249689,1249708,18852107)),
    ):
        x = 432*(P+r)
        rows = labels(2*x)
        main,physical = F(0),F(0)
        pairs = 0
        for s,c,d in rows:
            for t,e,f in rows:
                if s%16!=t%16 or s==t or c==e or d==f:
                    continue
                pairs += 1
                a = next(b for b in (4,220) if (b-s)%16==4)
                p_mask,q_mask = [
                    tuple(forbidden(z,s,p) or forbidden(z,t,p) for z in range(p*p))
                    for p in (7,11)]
                rp,rq = F(sum(p_mask),49),F(sum(q_mask),121)
                mean = 1/(1+rp/(1-rp)+rq/(1-rq))
                slots = progression(F(x),a,432)
                a_p,a_q = mean/(1-rp),mean/(1-rq)
                weight = {(u,v):(1-a_p*u-a_q*v)**2 for u in (0,1) for v in (0,1)}
                # Sum across the full physical interval, with no period subtraction.
                atoms = Counter((p_mask[n%49],q_mask[n%121])
                                for k in slots for n in (a+432*k,))
                main += len(slots)*mean
                physical += sum(weight[uv]*count for uv,count in atoms.items())
                assert a+432*slots.start>x and a+432*(slots.stop-1)<=2*x
        delta = physical-main
        assert pairs==312 and len(progression(F(x),4,216))==2*(P+r)
        assert (floor(main),floor(physical),floor(delta*10**6))==expected
        print("#773", r, x, pairs, P+r, 2*(P+r), expected)


def endpoint_phase_control():
    # Factor the joint period only after checking coprimality on both axes.
    local = {}
    for p in (7,11):
        q = p*p
        axes = [next(k for k in range(1,p*(p-1)+1) if pow(b,k,q)==1)
                for b in (9,25)]
        values = Counter((27*pow(9,i,q)+5*pow(25,j,q))%q
                         for i in range(axes[0]) for j in range(axes[1]))
        local[p] = axes, values
    assert [local[p][0] for p in (7,11)]==[[21,21],[5,55]]
    assert all(gcd(a,b)==1 for a,b in zip(local[7][0],local[11][0]))

    def local_states(p,n):
        values = local[p][1]
        state = Counter()
        for s,m in values.items():
            for t,l in values.items():
                depth = capped_valuation(t-s,p,2)
                bad = forbidden(n,s,p) or forbidden(n,t,p)
                state[depth,bad] += m*l
        return state

    def rho(p,depth):
        return (F(2*(p-1),p*p),F(1,p),F(p-1,p*p))[depth]

    def deviation(n):
        states = [local_states(p,n) for p in (7,11)]
        total = F()
        for (i,b),m in states[0].items():
            for (j,d),l in states[1].items():
                p,q = rho(7,i),rho(11,j)
                mu = 1/(1+p/(1-p)+q/(1-q))
                total += m*l*((1-b*mu/(1-p)-d*mu/(1-q))**2-mu)
        return total/(sum(states[0].values())*sum(states[1].values()))

    for r,expected in ((1,-9855116),(2,2037227)):
        result = sum(deviation(a+432*k)
                     for a in (4,220) for k in range(r,2*r))/2
        assert floor(result*10**8)==expected
        print("#773 independent common-period limit", r, expected)


if __name__ == "__main__":
    gram_control()
    odd_depth_control()
    endpoint_control()
    endpoint_phase_control()
