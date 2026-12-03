#!/usr/bin/env python3
"""Frozen native depth control and a pointwise norm of the same cofactor function."""
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

T0 = 64631324164245514393583497656027420890866667
STEP = 280022543739129545452861894442299335787885807
C = 10079 * 1439 * 90227
Q = 1621 * C * C


def norm(x, y, d):
    return x*x - d*y*y


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p)+1))


def main():
    fixture = Path(__file__).with_name('h91_first_joint_odd_veto.py')
    assert sha256(fixture.read_bytes()).hexdigest() == 'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'
    src = run_path(str(fixture))
    src['frozen_controls']()
    E, S, pell, W = (src[k] for k in ('E', 'S', 'pell', 'W'))

    # Exact denominator depths, unchanged under the entire native locked step.
    n0 = E + S*T0
    for p, depth, unit in ((10079,2,6247),(1439,2,1006),(90227,2,79139),(1621,1,1224)):
        m = p**(depth+1)
        assert pell(S*STEP,m) == (1,0)
        assert W(pell(n0,m)[1]) % m == p**depth*unit
    assert pell(S*STEP,88) == (1,0)
    assert W(pell(n0,88)[1])*pow(Q,-1,88) % 88 == 9

    # True frozen input, with neither a new lock nor an altered denominator.
    p = 10531
    n = E + S*(T0 + STEP*1191)
    assert prime(p) and gcd(p,Q) == 1
    assert pow(10,(p-1)//2,p) == pow(11,(p-1)//2,p) == p-1
    assert W(pell(n,p*p)[1])*pow(Q,-1,p*p) % (p*p) == p*2608
    assert norm(321,29,110) == p
    print('native u=1191: cofactor/p mod p = 2608; p is a K-norm but not a Q(sqrt(11))-norm')

    # Same cofactor function and denominator along a genuine, off-frozen Pell power.
    z = src['GAMMA'][1]
    assert z == 2496966 and pell(1,10**8)[1] == z
    w = W(z)
    p, r, m = 11047, 23131, 15212890966905281753
    assert w == p*r*m == 3887321991415254639909819221
    assert norm(295,17,110) == 5*p and norm(179,9,110) == r
    assert norm(4464583862,655023809,11) == m
    assert norm(4,1,11) == 5 and norm(64,15,11) == 1621
    assert prime(p) and pow(11,(p-1)//2,p) == p-1
    assert gcd(Q,p) == 1 and w % (p*p) != 0
    assert w % 1621 == 1250 and E > 1
    print('Pell index 1: exact norm of the same function, outside the native frozen integer domain')


if __name__ == '__main__':
    main()
