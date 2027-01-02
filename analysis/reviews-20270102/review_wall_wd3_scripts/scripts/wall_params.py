"""Check every explicit parameter inequality used in WALL/MODEL.md §§2-6 (P-WALL-09).

All comparisons are done in the log domain with mpmath at 80 significant digits,
for several admissible r (r >= 2^128 as in MODEL §2).  Each line prints the two
sides (as natural logs or log2) and PASS/FAIL.  This re-derives the constants; it
does not re-use the author's model_bounds.py.
"""
import mpmath as mp

mp.mp.dps = 80
LN2 = mp.log(2)

results = []


def check(name, lhs, rhs, note=""):
    ok = lhs <= rhs
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: lhs={mp.nstr(lhs, 8)}  rhs={mp.nstr(rhs, 8)}  {note}")


def run(e):
    r = mp.mpf(2) ** e          # r = 2^e
    lnr = e * LN2
    L = mp.mpf(2) ** 32
    K = L ** 2
    Q = r ** 2
    V = 2 * r ** 16 * LN2     # V = log X, X = 2^(2 r^16)
    print(f"\n=== r = 2^{e} ===")
    # §2 pool of primes in (r^2, r^4]: GROWTH §2 gives sum log q/q >= 2 log r - 12,
    # each term <= 4 log r / r^2  ->  #primes >= r^2 (2 log r - 12)/(4 log r)
    npr = r ** 2 * (2 * lnr - 12) / (4 * lnr)
    check("pool size >= r^2/4", r ** 2 / 4, npr)
    check("two pools of 2r primes fit", 4 * r, npr)
    # log M <= 16 K r log r <= r^2/400
    check("16 K r log r <= r^2/400", 16 * K * r * lnr, r ** 2 / 400)
    # log b <= theta(B0) <= 8 B0/5 < 8 r/5 <= r^2/400  (r > B0)
    check("8r/5 <= r^2/400 (log b bound)", 8 * r / 5, r ** 2 / 400)
    # d <= e^{Q/100}: log d <= r^2/200
    check("log d <= Q/100", r ** 2 / 200, Q / 100)
    # Q^8 <= V <= Q^12 (compare logs)
    check("Q^8 <= V", 8 * mp.log(Q), mp.log(V))
    check("V <= Q^12", mp.log(V), 12 * mp.log(Q))
    # log(4000 d V) <= .01 V  => (M2) >= X^.99
    check("log(4000 d V) <= .01V", mp.log(4000) + r ** 2 / 200 + mp.log(V), V / 100)
    # deletions (log weight 20 X^.98 and M^5 log 4) are far below X^.99/4 primes
    check("ln(20 X^.98) < ln(X^.99/4)", mp.log(20) + mp.mpf('0.98') * V, mp.mpf('0.99') * V - mp.log(4))
    check("ln(M^5 ln4) < ln(X^.99/4)", 5 * r ** 2 / 400 + mp.log(mp.log(4)), mp.mpf('0.99') * V - mp.log(4))
    # §3: number of labels <= 2^(128 r+2) M <= exp(r^2/100)
    check("(128r+2)ln2 + r^2/400 <= r^2/100", (128 * r + 2) * LN2 + r ** 2 / 400, r ** 2 / 100)
    check("exp(r^2/100) <= X^.99/4", r ** 2 / 100, mp.mpf('0.99') * V - mp.log(4))
    # log p <= log 2X <= 2 r^16 <= 2^(r/4)
    check("log(2X) <= 2 r^16", LN2 + V, 2 * r ** 16)
    check("2 r^16 <= 2^(r/4)  [log2]", mp.log(2 * r ** 16, 2), r / 4)
    # (M6): per-q proportion <= 2/L + 1/q <= 4/L for q > r^2
    check("2/L + 1/r^2 <= 4/L", 2 / L + 1 / r ** 2, 4 / L)
    # prod (1+1/q) <= e^{2/r} < 2
    check("e^(2/r) < 2", mp.e ** (2 / r), mp.mpf(2))
    # (M7) rejections: 9 2^{72r} L^r (1 + M_D/r^{2r}) < M_D/4.
    # sufficient: 72*2^{104 r} < r^{2r}  and  9*2^{104r} < M_D/8, M_D >= 2^{-21r} r^{Lr} - 1
    check("ln72 + 104 r ln2 < 2 r ln r", mp.log(72) + 104 * r * LN2, 2 * r * lnr)
    lnMD = L * r * lnr - 21 * r * LN2            # log of 2^{-21r} r^{Lr}
    check("ln(72*2^{104r}) < ln M_D", mp.log(72) + 104 * r * LN2, lnMD - 1)
    # N_D <= 9 2^{-22r} D  <  M_D/4   (M_D ~ 2^{-21r} D)
    check("9*2^{-r} < 1/8", 9 * mp.mpf(2) ** (-r), mp.mpf(1) / 8)
    # availability: M_D (1 - 1/r - 1/4) - r - 1 > N_D   (non-units <= M_D/r + r, note the +r)
    check("1/r + 1/4 + 9*2^{-r}*(1+eps) < 1", 1 / r + mp.mpf(1) / 4 + 9 * mp.mpf(2) ** (-r) * 2, mp.mpf(1))
    # §5.1 constants
    rho = 4 * (L + 1) / K
    check("rho = 4(L+1)/K <= 2^-29", rho, mp.mpf(2) ** -29)
    qmin = r ** 2
    check("(2/K+1/q)(1/2+1/(2q)) <= 2/K", (2 / K + 1 / qmin) * (mp.mpf(1) / 2 + 1 / (2 * qmin)), 2 / K)
    check("(1+1/q)(2/K+1/q)(1/2+1/(2q)) <= 4/K", (1 + 1 / qmin) * (2 / K + 1 / qmin) * (mp.mpf(1) / 2 + 1 / (2 * qmin)), 4 / K)
    check("2^{3r} rho^r <= 2^{-26r} [log2, per r]", 3 + mp.log(rho, 2), mp.mpf(-26))
    check("(2+2^-29)^8 <= 2^9", (2 + mp.mpf(2) ** -29) ** 8, mp.mpf(2) ** 9)
    # §5.2: e >= r^{(L-2) r} >= 2^{21 r}
    check("2^{21r} <= r^{(L-2)r} [ln]", 21 * r * LN2, (L - 2) * r * lnr)
    # final assembly of (M1), phi(e)/e >= 1/2 (2r/r^2 <= 1/2), log p <= 2^{r/4}
    check("sum_{q in pool} 1/q <= 2r/r^2 <= 1/2", 2 * r / r ** 2, mp.mpf(1) / 2)
    # case ||W|| <= 2^{4r}: 2^{r/4} * 2 * (2^{-26r} + 2^{1-18r}) <= 2^{-r}
    lhs1 = r / 4 + 1 + mp.log(mp.mpf(2) ** (-26 * r) + mp.mpf(2) ** (1 - 18 * r), 2)
    check("case1 log2", lhs1, -r)
    # case 2^{4r} < ||W|| <= 2^{36r}: need 2^{r/4}*2*2^{-7r/4} <= 2^{-r}/2 and 2^{r/4}*2*2^{1-18r} <= 2^{-r}*2^{4r}/2
    check("case2a log2", r / 4 + 1 - 7 * r / 4, -r - 1)
    check("case2b log2", r / 4 + 2 - 18 * r, -r + 4 * r - 1)
    # case ||W|| > 2^{36r}: 2^{r/4}*2*(2^{-7r/4} + 2^{-3r}) <= 2^{-r}
    check("case3 log2", r / 4 + 1 + mp.log(mp.mpf(2) ** (-7 * r / 4) + mp.mpf(2) ** (-3 * r), 2), -r)


for e in (128, 129, 160, 256, 1024):
    run(e)

# §6: sum_{j=1}^J 8 j * j <= 8 J^3  (J >= 1)
ok6 = all(sum(8 * j * j for j in range(1, J + 1)) <= 8 * J ** 3 for J in range(1, 2000))
results.append(ok6)
print(f"\n[{'PASS' if ok6 else 'FAIL'}] §6: sum_{{j<=J}} 8j^2 <= 8 J^3 for 1<=J<2000")

print(f"\nTOTAL: {sum(results)}/{len(results)} PASS")
