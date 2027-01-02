"""Exact rational checks of every exponent / constant used in WD3 §§3-4, REPORT §§3.2-3.5,
ARITHMETIC §§1-4, TABLE (10),(11),(15), DIRECTIONS (37)-(42).  v is a free symbol; we check the
identities symbolically (as linear/quadratic functions of v) with Fractions and test the sign
conditions on a fine grid of v in (0, 1/1000]."""
from fractions import Fraction as F

res = []


def eq(name, a, b):
    ok = a == b
    res.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {a} == {b}")


def pos(name, f):
    grid = [F(k, 10 ** 6) for k in range(1, 1001)]
    ok = all(f(v) > 0 for v in grid)
    res.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} > 0 on v in (0, .001]")


# exponents are written as  c0 + c1*v  -> store (c0, c1)
C = (F(1, 3), F(3, 2)); Y = (F(1, 2), F(3, 4)); L0 = (F(1, 2), F(23, 10)); H = (F(1, 4), F(-1))
T = (F(1, 2), F(71, 30)); Dstar = (F(1, 2), F(1, 15))
# T = r D_* / k with r = X^{5v/2}, k ~ X^{v/5}/2  (the factor 2 is kept separately)
eq("T exponent = 5/2 - 1/5 + 1/15 (v-coeff)", F(5, 2) - F(1, 5) + F(1, 15), T[1])
eq("D_* = X^{1/2+8 delta}, delta=v/120", 8 * F(1, 120), Dstar[1])
# losses (4)
eq("L0/T exponent", L0[1] - T[1], F(-1, 15))
eq("C^{3/2}/T exponent", F(3, 2) * C[1] - T[1], F(-7, 60))
eq("C^{3/2} const part = 1/2", F(3, 2) * C[0], F(1, 2))
eq("Y^{3/2}/(H T) exponent", F(3, 2) * Y[1] - H[1] - T[1], F(-29, 120))
eq("Y^{3/2}/H const part = 1/2", F(3, 2) * Y[0] - H[0], F(1, 2))
eq("unnormalised C^{3/2} v-coeff = 2.25", F(3, 2) * C[1], F(9, 4))
eq("unnormalised Y^{3/2}/H v-coeff = 2.125", F(3, 2) * Y[1] - H[1], F(17, 8))
# numeric value of (4) at X^v = 2^120
tot = F(1, 2 ** 8) + 44 * F(1, 2 ** 14) + 44 * F(1, 2 ** 29)
eq("(4) total at X^v=2^120", tot, F(884747, 134217728))
res.append(tot < F(1, 100)); print(f"[{'PASS' if tot < F(1,100) else 'FAIL'}] (4) total < .01: {float(tot):.6f}")
# Y < l^{1-3v} from l > L0
pos("(1/2+2.3v)(1-3v)-(1/2+.75v) = v(.05-6.9v)", lambda v: (F(1, 2) + F(23, 10) * v) * (1 - 3 * v) - (F(1, 2) + F(3, 4) * v))
eq("... identity", ((F(1, 2) + F(23, 10) * F(1, 7)) * (1 - 3 * F(1, 7)) - (F(1, 2) + F(3, 4) * F(1, 7))),
   F(1, 7) * (F(5, 100) - F(69, 10) * F(1, 7)))
# (S): T/Y exponent
eq("T/Y exponent 97/60", T[1] - Y[1], F(97, 60))
eq("(S) margin 97/60 - 1.6 = 1/60", F(97, 60) - F(8, 5), F(1, 60))
# d > P^+(d)^2 on D_v(X): 1/3+1.5v > 2*2.15 v
pos("C exponent - 2*(43/20)v", lambda v: F(1, 3) + F(3, 2) * v - 2 * F(43, 20) * v)
# ARITHMETIC §4 (9)
# Z = (TU)^{1/3}: Z^2 exponent 1/3 + 71v/45 ; minus C's 1/3+3v/2 -> 7v/90
eq("Z^2 v-coeff", F(2, 3) * T[1], F(71, 45))
eq("Z^2 - C margin 7/90", F(71, 45) - F(3, 2), F(7, 90))
eq("H1 = Y^{3/2}/T exponent 1/4 - 149/120 v", (F(3, 2) * Y[0] - T[0], F(3, 2) * Y[1] - T[1]), (F(1, 4), F(-149, 120)))
eq("H1 - H margin 29/120", F(149, 120) - 1, F(29, 120))
pos("BT range (9): 97/60 - (1/2+71v/30)", lambda v: F(97, 60) - (F(1, 2) + F(71, 30) * v))
pos("BT range §2: (1-v)(1/2+2.3v) - (1/2+3v/4) = v(1.05-2.3v)", lambda v: (1 - v) * (F(1, 2) + F(23, 10) * v) - (F(1, 2) + F(3, 4) * v))
# ARITHMETIC (6): Y^2/L0 exponent 1/2 - .8v
eq("Y^2/L0 exponent", (2 * Y[0] - L0[0], 2 * Y[1] - L0[1]), (F(1, 2), F(-4, 5)))
eq("log(L/d) >= (31/20)vV: L0 - Y v-coeff", L0[1] - Y[1], F(31, 20))
# TABLE: r D_*/k = 2T (with k <= X^{v/5}/2); T k/D_* = X^{5v/2}/2
eq("T k / D_* exponent 5/2", T[1] + F(1, 5) - Dstar[1], F(5, 2))
# TABLE (15): 2(71/30)/3 + 5/2 + 1/15 = 373/90
eq("(15) exponent", 2 * F(71, 30) / 3 + F(5, 2) + F(1, 15), F(373, 90))
# DIRECTIONS §2: 7/60 + 3/2 = 97/60 ; 43/20 - 3/2 = 13/20
eq("(38) (q-1)R_q/U_q exponent", F(7, 60) + F(3, 2), F(97, 60))
eq("U_q max exponent", F(43, 20) - F(3, 2), F(13, 20))
# DIRECTIONS §3: R_q >= X^{v/4}: 12/5 - 43/20
eq("R_q lower exponent", F(12, 5) - F(43, 20), F(1, 4))
# mass loss exponent: 12/5 + 1/10 = 5/2   (sqrt k ~ X^{v/10})
eq("(39) mass-loss exponent", F(12, 5) + F(1, 10), F(5, 2))
# (41): r/sqrt(k) exponent 5/2 - 1/10 = 12/5 ; squared 24/5
eq("(41) r/sqrt k exponent", F(5, 2) - F(1, 10), F(12, 5))
eq("(41) squared", 2 * F(12, 5), F(24, 5))
# (42): E_tab exponent 12/5 vs (9) lower end 97/60 -> 47/60
eq("(42) gain over (9)", F(12, 5) - F(97, 60), F(47, 60))
pos("(42) BT range (1-v)12/5 - (1/2+3v/4)  [per v]", lambda v: (1 - v) * F(12, 5) * v - (F(1, 2) + F(3, 4) * v) * v)
# (43) ratio exponent: 43/40 + 3/2*Y - 24/5 ... : X^{43v/40} Y^{3/2} / X^{24v/5}
eq("(43) ratio exponent const 3/4", F(3, 2) * Y[0], F(3, 4))
eq("(43) ratio exponent v-coeff -13/5", F(43, 40) + F(3, 2) * Y[1] - F(24, 5), F(-13, 5))
# REPORT §5 item 2: Y^{3/2}/T
eq("REPORT §5: Y^{3/2}/T v-coeff", F(3, 2) * Y[1] - T[1], F(-149, 120))
# REPORT §3.1 conditional: K Y log Y / T -> X^{-97v/60}
eq("conditional ratio exponent", Y[1] - T[1], F(-97, 60))
print(f"\nTOTAL {sum(res)}/{len(res)} PASS")
