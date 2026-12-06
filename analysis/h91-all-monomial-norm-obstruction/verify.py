#!/usr/bin/env python3
"""Independent exact certificate checker for the prime-power cutoff."""
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path

SHA = "5b160b8c8fbca6afd5bda69c1623f66e1175d7753bbf5fb0beb0e435fc75243a"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def exp_bounds(t):
    partial = sum(t**k / factorial(k) for k in range(25))
    return partial, partial + t**25 / factorial(25) / (1 - t / 26)


def verify_cutoff():
    require(exp_bounds(Q(136,25))[0] > 223, "height upper bound")
    for degree, left, right, loglog in (
        (8, 2079, 2080, 731), (16, 2772, 2773, 1019), (32, 3465, 3466, 1242)
    ):
        require(exp_bounds(Q(left,1000))[1] < degree < exp_bounds(Q(right,1000))[0],
                "log enclosure")
        require(exp_bounds(Q(loglog,1000))[1] < Q(left,1000), "loglog lower bound")
        require(Q(loglog,right)**3 / (4*degree) > Q(35,100000), "height lower bound")
    require(Q(34,25) / Q(35,100000) < 4000, "prime cutoff")


def sieve(n):
    table = bytearray(b"\1") * (n+1)
    table[:2] = b"\0\0"
    for k in range(2, isqrt(n)+1):
        if table[k]:
            table[k*k:n+1:k] = bytes((n-k*k)//k+1)
    return table


def g(t):
    t2 = t*t
    return ((t2+356)*t2+49286)*t2*t2+356*t2+1


def gp(t):
    return t*(8*t**6+2136*t**4+197144*t*t+712)


def unit_row(row, prime):
    ell,p,a,b,z = row
    require(2 <= ell < p < len(prime) and prime[ell] and prime[p], "prime row")
    require((p-1)%ell == 0 and 0 < a < p and 0 < b < p and 0 < z < p, "row ranges")
    for root,f,der in ((a,lambda x: x*x-10,2*a),(b,lambda x: x*x-11,2*b),(z,g,gp(z))):
        val = f(root)
        require(val%p == 0 and der%p != 0, "simple root")
        digit = (-val//p)*pow(der,-1,p)%p
        require((val+p*digit*der)%(p*p) == 0, "first Hensel lift")
        lifted = root+p*digit
        require(f(lifted) % (p*p) == 0, "exact lifted polynomial")
    require(pow(z,(p-1)//ell,p) != 1, "power residue")


def check(rows, prime):
    require([r[0] for r in rows] == [n for n in range(2,4001) if prime[n]], "exact prime coverage")
    for row in rows:
        unit_row(row,prime)


def reject(rows, prime, why):
    try:
        check(rows,prime)
    except ValueError as exc:
        require(str(exc) == why, "unexpected mutation result")
    else:
        raise ValueError("mutation accepted")


def main():
    raw = Path(__file__).with_name("witnesses.txt").read_bytes()
    require(sha256(raw).hexdigest() == SHA, "witness bytes")
    heading,*lines = raw.decode("ascii").splitlines()
    require(heading == "ell p sqrt10 sqrt11 z", "heading")
    rows = [tuple(map(int,line.split())) for line in lines]
    require(len(rows) == 550 and all(len(r)==5 for r in rows), "table shape")
    prime = sieve(max(r[1] for r in rows))
    verify_cutoff()
    check(rows,prime)
    reject(rows[1:],prime,"exact prime coverage")
    reject(rows[:-1],prime,"exact prime coverage")
    reject([rows[0]]+rows,prime,"exact prime coverage")
    reject([(2,1721,231,814,227)]+rows[1:],prime,"power residue")
    reject([rows[0],(3,157,18,47,8)]+rows[2:],prime,"power residue")
    print("Exact rational height cutoff, 550 prime witnesses and 1650 first lifts verified.")
    print("Omission, duplicate and valid-simple-root power-residue controls rejected.")


if __name__ == "__main__":
    main()
