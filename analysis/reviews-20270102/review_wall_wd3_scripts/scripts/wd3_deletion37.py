"""DIRECTIONS §1 (37) and §3 (41) on random and adversarial instances.

Deletion rule: a prime l (with slopes s_l(q) in (Z/q)^*) is deleted if for some q there is NO
t in B_q(l) = {i*s_l(q) mod q : 1<=i<=U_q} occupied by >= R_q+1 current primes.
Checks: (i) #deleted <= sum_q floor((q-1) R_q / U_q); (ii) the survivor set does not depend on the
deletion order and equals the unique maximal subset satisfying all thresholds (brute force for
small instances); (iii) survivor set is monotone in the initial set; (iv) the bound is attained;
(v) the (41) chain  (sum_d W_d/d)^2 <= (sum 1/d) (1+1/R) P  with P = sum_d (q-1)/d sum_t M(M-1),
where W_d counts survivors at q = P^+(d) with U_q=1, R_q=R and M_{d,t} >= group sizes."""
import random, itertools
from math import floor

random.seed(20270102)


def B(slope, q, U):
    return {(i * slope) % q for i in range(1, U + 1)}


def survivors(primes, slopes, qs, U, R, order=None):
    cur = set(primes)
    deleted = []
    changed = True
    while changed:
        changed = False
        cand = sorted(cur) if order is None else [p for p in order if p in cur]
        for l in cand:
            if l not in cur:
                continue
            for q in qs:
                occ = {}
                for m in cur:
                    for t in B(slopes[m][q], q, U[q]):
                        occ[t] = occ.get(t, 0) + 1
                if not any(occ.get(t, 0) >= R[q] + 1 for t in B(slopes[l][q], q, U[q])):
                    cur.remove(l); deleted.append(l); changed = True
                    break
    return cur, deleted


def satisfies(S, slopes, qs, U, R):
    for l in S:
        for q in qs:
            occ = {}
            for m in S:
                for t in B(slopes[m][q], q, U[q]):
                    occ[t] = occ.get(t, 0) + 1
            if not any(occ.get(t, 0) >= R[q] + 1 for t in B(slopes[l][q], q, U[q])):
                return False
    return True


ok = True
worst = 0.0
for trial in range(400):
    qs = random.sample([3, 5, 7, 11, 13], random.randint(1, 3))
    U = {q: random.randint(1, q - 1) for q in qs}
    R = {q: random.randint(1, 3) for q in qs}
    n = random.randint(4, 13 if trial < 150 else 40)
    primes = list(range(n))
    # clustered slopes so that some groups survive
    slopes = {l: {q: random.choice(range(1, min(q, random.randint(2, q)))) for q in qs} for l in primes}
    S1, dele = survivors(primes, slopes, qs, U, R)
    bound = sum(floor((q - 1) * R[q] / U[q]) for q in qs)
    if len(dele) > bound:
        ok = False; print("bound violated", trial)
    worst = max(worst, len(dele) / bound if bound else 0)
    for _ in range(3):
        order = primes[:]; random.shuffle(order)
        S2, _ = survivors(primes, slopes, qs, U, R, order)
        if S2 != S1:
            ok = False; print("order dependence", trial)
    if not satisfies(S1, slopes, qs, U, R):
        ok = False; print("survivors violate thresholds", trial)
    if n <= 13:
        best = max((set(c) for k in range(n + 1) for c in itertools.combinations(primes, k)
                    if satisfies(set(c), slopes, qs, U, R)), key=len)
        # uniqueness of maximal: every satisfying subset is contained in S1
        for k in range(n + 1):
            for c in itertools.combinations(primes, k):
                if satisfies(set(c), slopes, qs, U, R) and not set(c) <= S1:
                    ok = False; print("a satisfying subset not inside survivors", trial)
        if best != S1:
            ok = False
    sub = set(random.sample(primes, max(1, n // 2)))
    S3, _ = survivors(sorted(sub), slopes, qs, U, R)
    if not S3 <= S1:
        ok = False; print("monotonicity", trial)
print("(37) bound, order-independence, maximality, monotonicity on 400 random instances:", "PASS" if ok else "FAIL",
      f" (max deleted/bound = {worst:.3f})")

# (iv) attainment: U_q = 1, every position t has exactly R primes  -> all (q-1)R deleted
q, R0 = 7, 3
primes = list(range((q - 1) * R0))
slopes = {l: {q: 1 + l // R0} for l in primes}
S, dele = survivors(primes, slopes, [q], {q: 1}, {q: R0})
att = len(dele) == (q - 1) * R0 == floor((q - 1) * R0 / 1)
print(f"(37) attained: q={q}, R={R0}, U=1: deleted {len(dele)} = bound {(q - 1) * R0}:", "PASS" if att else "FAIL")

# (v) the (41) Cauchy-Schwarz chain on random data
ok41 = True
for trial in range(2000):
    R = random.randint(1, 5)
    ds = random.sample(range(15, 400, 2), random.randint(1, 20))
    lhs_terms, sum_inv, Pv = 0.0, 0.0, 0.0
    for d in ds:
        q = random.choice([5, 7, 11, 13])
        M = [random.choice([0, 0, 1, random.randint(0, 3 * R + 3)]) for _ in range(q - 1)]
        W = sum(m for m in M if m > R)          # survivors sit in groups with M > R
        lhs_terms += W / d
        sum_inv += 1 / d
        Pv += (q - 1) / d * sum(m * (m - 1) for m in M)
    if lhs_terms ** 2 > sum_inv * (1 + 1 / R) * Pv + 1e-9:
        ok41 = False; print("chain fails", trial)
print("(41) chain (sum W/d)^2 <= (sum 1/d)(1+1/R) P on 2000 random instances:", "PASS" if ok41 else "FAIL")
print("ALL", "PASS" if (ok and att and ok41) else "FAIL")
