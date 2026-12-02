"""Independent integer replay of the closed H91 inputs from draft PR #2605."""
from math import isqrt, lcm, prod

L = 4_760_034_221_002_200_000
D = 44_609_406_249_510_973
E = 63673178337926535237283516974548104468590971956180268895761782331831187018147270800868424261456155019789028981961461379091585847768341
M = 299110139256367368046274982189512590589393887855763753
NQ = 217284433
MM = 32184426972670035760641486354153214930790315295824673865890991727276369901
MP = 1090255856615864296297334841219514554776735953963681104360344213967343


def require(condition, label):
    if not condition:
        raise SystemExit(f"FAIL {label}")


def capped_power(p):
    power = 1
    while power * p < 2**235:
        power *= p
    return power


def multiply(v, w, modulus):
    a, b = v
    c, d = w
    return (a*c + 10*b*d) % modulus, (a*d + b*c) % modulus


def power(base, exponent, modulus):
    accum = (1, 0)
    for bit in bin(exponent)[2:]:
        accum = multiply(accum, accum, modulus)
        if bit == "1":
            accum = multiply(accum, base, modulus)
    return accum


def fixture(modulus, n):
    lifted_modulus = 5 * modulus
    x = power((7969, 2520), 100, lifted_modulus)
    y = power((3, 1), 10*n, lifted_modulus)
    a, b5 = multiply(x, y, lifted_modulus)
    require(b5 % 5 == 0, "Pell coefficient divisibility")
    return a % modulus, b5 // 5


def target(a, b):
    d = a*a - 250*b*b
    return 100*b**4 + 36*d*b*b + 5*d*d


def main():
    p = 1954987
    require(all(p % k for k in range(2, isqrt(p) + 1)), "primality")
    require(pow(11, (p-1)//2, p) == p-1, "Euler residue of 11")
    require(all((r*r-11) % p for r in range(p//2 + 1)), "11 is nonsquare modulo p")
    t0 = 4491 + 214*prod(map(capped_power, (13, 17, 23, 137, 19, 136429)))
    T = lcm(E, M, NQ, MM, MP)
    n = 35100037 + L*(t0 + D*T)
    a, b = fixture(p*p, n)
    require((a,b) == (752320022450,1193897285927), "p^2 fixture residues")
    require(target(a,b) % (p*p) == 777518*p, "exact v_p(V)=1")
    a, b = fixture(121, n)
    require((a,b) == (88,13), "121 fixture residues")
    require(target(a,b) % 121 == 55, "exact v_11(V)=1")
    print("PASS independent Pell fixture, nonsquare 11 mod 1954987, and both exact valuations")


if __name__ == "__main__":
    main()
