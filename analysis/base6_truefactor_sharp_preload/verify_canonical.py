"""Independent integer-only replay of the canonical base-6 factor certificate.

Run: python3 -I -B verify_canonical.py [canonical_base6_mesh_inputs.json]
No generator module is read or imported. Python 3.9+; assertions enabled.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter, process_time


def N(z):
    return z[0]*z[0] + z[1]*z[1]


def prime(p, proof):
    factors = {int(q): int(e) for q, e in proof['factors'].items()}
    F = prod(q**e for q, e in factors.items())
    assert F == int(proof['F']) and (p-1) % F == 0 and F*F > p
    for q, e in factors.items():
        assert q >= 2 and e > 0 and all(q % d for d in range(2, isqrt(q)+1))
        a = int(proof['bases'][str(q)])
        assert pow(a, p-1, p) == 1
        assert gcd(pow(a, (p-1)//q, p)-1, p) == 1


def rotate(z, g):
    # Direct rational rotation matrix, independently of Gaussian quotient code.
    a, b = g
    p, c, s = a*a+b*b, a*a-b*b, 2*a*b
    x, rx = divmod(c*z[0]+s*z[1], p)
    y, ry = divmod(c*z[1]-s*z[0], p)
    assert rx == ry == 0 and x*x+y*y == N(z)
    return x, y


def crt(rows):
    T = prod(p for _, p in rows)
    a = sum(r*(T//p)*pow(T//p, -1, p) for r, p in rows) % T
    assert all(a % p == r % p for r, p in rows)
    return a, T


def digest(nums):
    return sha256('\n'.join(format(n, 'x') for n in nums).encode()).hexdigest()


def replay(path):
    wall0, cpu0 = perf_counter(), process_time()
    data = json.loads(Path(path).read_text())
    L, K = int(data['L']), int(data['K'])
    assert L >= 1 and K % 4 == 0
    A, B = 9**L, 25**L
    H, D, E = 3*A+25*B, 12*B-3*A, A+10*B
    h, c = D-5, 13*(B//5)-A-1
    Delta = h*h+20*E
    alpha = Delta-100, 20*(h+10)
    M = 40*D*E*Delta*N(alpha)
    m = M//4096
    assert M == int(data['M']) == 4096*int(data['m']) and m % 2 == 1
    assert m % (D*E) == 0 and m % (N(alpha)//128) == 0
    rows, ps = [], set()
    groups = {1: {'bulk': [], 'corrector': []}, 2: {'bulk': [], 'corrector': []}}
    for item in data['packs']:
        a, b, p, r = (int(item[k]) for k in ('a','b','norm','y_root'))
        assert N((a,b)) == p and p not in ps
        assert a % m == 1 and b % m == 0
        assert a % 4096 == 7 and b % 4096 == 2
        assert a % (2*D*E) == 1 and b % (2*D*E) == 0
        assert gcd(p, 10*D*E*Delta*N(alpha)) == gcd(a,b) == 1
        prime(p, item['proof'])
        I = -a*pow(b, -1, p) % p
        assert I*I % p == p-1
        assert pow(Delta, (p-1)//2, p) == 1
        assert pow(alpha[0]+alpha[1]*I, (p-1)//2, p) == 1
        assert pow(alpha[0]-alpha[1]*I, (p-1)//2, p) == p-1
        assert item['F_conjugate_legendre'] == -1
        j = int(item['base6_axis_index'])
        assert p % 24 == 13 and j == (p-5)//8
        assert pow(6,4*j+2,p) == p-1
        sign = 1 if j % 2 == 0 else -1
        forward = (pow(6,2*j+1,p)+sign*I) % p == 0
        backward = (pow(6,2*j+1,p)-sign*I) % p == 0
        assert forward != backward
        assert item['base6_direction'] == ('original' if forward else 'conjugate')
        # Verify the root by raw coordinates modulo p, not the stored quadratic.
        t = (5*r*r-h*r+5+3*h-E)*pow(10,-1,p) % p
        u, v = h-3*t, t
        if item['edge'] == 1:
            u, v = u+1, v+3
        else:
            assert item['edge'] == 2
            u, v = u+3-r, v-1-3*r
        assert (u+I*v) % p == 0
        rows.append((r,p)); ps.add(p)
        groups[item['edge']][item['kind']].append((a,b))
    Y = 1 << (K//4)
    lo, hi = 13*Y//16, 7*Y//8
    answers = []
    reversed_failures = 0
    for target in data['targets']:
        r5 = int(target['u_mod5'])
        residue, T = crt([(10*r5,50)]+rows)
        assert T.bit_length() == data['period_bits'] and T < hi-lo
        y = lo+(residue-lo) % T
        assert y == int(target['y']) and lo <= y < hi and y % 50 == 10*r5
        z = y//10
        t = 50*z*z-h*z+c
        P = h-3*t, t
        ends = {1:(P[0]+1,P[1]+3), 2:(P[0]+3-y,P[1]-1-3*y)}
        S, n = N(P), N(P)+H
        assert 1 << K <= S < 1 << (K+1)
        assert n % 120 == 6+24*r5 == target['n_mod120']
        assert n % 96 == 78 and n.bit_length() == target['n_bits']
        all_q, counts, bin_counts, span_nanounits = set(), [], [], []
        for edge in (1,2):
            Q, gap = ends[edge], (D,E)[edge-1]
            label = (2*L+2,2*L) if edge == 1 else (2*L,2*L+1)
            assert N(Q) == S+2*gap == n-3**label[0]-5**label[1]
            raw = Q[0]-P[0], Q[1]-P[1]
            assert 64*K*(K+1)*(N(raw)//2) < S
            states = [Q]
            for g in groups[edge]['bulk']:
                states += [rotate(R,g) for R in states]
            edge_q = set()
            for bin_index,g in enumerate(groups[edge]['corrector']):
                qs, us = set(), []
                for R0 in states:
                    R = rotate(R0,g)
                    dx, dy = R[0]-P[0], R[1]-P[1]
                    assert dx % 2 == dy % 2 == 1 and gcd(dx,dy) == 1
                    q, rem = divmod(dx*dx+dy*dy,2)
                    determinant = dx*P[1]-dy*P[0]
                    assert rem == determinant % 2 == 0 and q % 2 == 1
                    assert 2*q*S == (gap-q)**2+determinant**2
                    assert 64*K*K*q < S < 64*K*(K+1)*q
                    u = 64*K*K*(K+1)*q-K*S
                    center = (17 if edge == 1 else 41)+2*bin_index
                    assert (2*center-1)*S < 128*u < (2*center+1)*S
                    qs.add(q); us.append(u)
                assert len(qs) == 1 << len(groups[edge]['bulk'])
                span_nanounits.append((10**9*(max(us)-min(us))+S-1)//S)
                assert not edge_q & qs
                edge_q |= qs; bin_counts.append(len(qs))
            assert not all_q & edge_q
            all_q |= edge_q; counts.append(len(edge_q))
            points = sorted(64*K*K*(K+1)*q-K*S for q in edge_q)
            left, right = ((S//4,3*S//8) if edge == 1 else (5*S//8,3*S//4))
            points = [left,*points,right]
            assert all(0 <= b-a and 64*(b-a) < 3*S for a,b in zip(points,points[1:]))
            for a,b in groups[edge]['bulk']+groups[edge]['corrector']:
                p = a*a+b*b
                assert (a*Q[0]+b*Q[1]) % p == (a*Q[1]-b*Q[0]) % p == 0
                assert (a*Q[0]-b*Q[1]) % p or (a*Q[1]+b*Q[0]) % p
                reversed_failures += 1
        assert counts == target['counts'] and bin_counts == target['bin_counts']
        answer = dict(class120=n%120,class1728=n%1728,norm_bits=S.bit_length(),
                      counts=counts,bin_counts=bin_counts,span_nanounits=span_nanounits,
                      n_sha256_hex=digest([n]),all_q_sha256_hex=digest(sorted(all_q)))
        answers.append(answer)
        print(answer,flush=True)
    assert len({r['class120'] for r in answers}) == 5
    out = dict(input=str(path),prime_count=len(ps),period_bits=T.bit_length(),
               targets=answers,reversed_division_failures=reversed_failures,
               elapsed_seconds=perf_counter()-wall0,cpu_seconds=process_time()-cpu0)
    print('PASS',len(ps),'certified primes;',sum(sum(r['counts']) for r in answers),
          'primitive critical chords;',reversed_failures,'reversed divisions rejected',flush=True)
    return out


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv)>1 else 'canonical_base6_mesh_inputs.json'
    result = replay(path)
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+'\n')
