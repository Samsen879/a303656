#!/usr/bin/env python3
"""Reweight the old #773 label histogram, without building a deeper label law."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1
from itertools import product
from pathlib import Path

P, Q = 7**2 * 11**2, 7**4 * 11**2
SCALE = 49


def orbit(base, modulus):
    values = [1]
    value = base % modulus
    while value != 1:
        values.append(value)
        value = value * base % modulus
    return values


def v1(n, prime):
    return n % prime == 0 and n % prime**2 != 0


def pullback(counts):
    layers = [[0] * 4 for _ in range(4)]
    for i, j in product(range(3), repeat=2):
        projected = Counter()
        divisor = 7**i * 11**j
        for z, c in counts.items():
            projected[z % divisor] += c
        layers[i][j] = sum(c*c for c in projected.values())
    return {(i,j): layers[i][j]-layers[i+1][j]-layers[i][j+1]+layers[i+1][j+1]
            for i, j in product(range(3), repeat=2)}


def coefficients(i, j):
    r7 = [F(12,49),F(1,7),F(6,49)][i]
    r11 = [F(20,121),F(1,11),F(10,121)][j]
    norm = 1+r7/(1-r7)+r11/(1-r11)
    b, c = 1/(norm*(1-r7)), 1/(norm*(1-r11))
    a = 1-b-c
    return 1/norm, (a*a, 2*a*b+b*b, 2*a*c+c*c, 2*b*c)


def target_means(drop):
    means = {}
    for i, j in product(range(3), repeat=2):
        h7, h11 = (1,7,0)[i], (1,11,0)[j]
        good11 = sum(not v1(n,11) and not v1(n-h11,11) for n in range(121))
        mass7 = allowed7 = 0
        for n in range(49):
            weight = (SCALE-drop*(n == 0))*(SCALE-drop*(n == h7))
            mass7 += weight
            allowed7 += weight if not v1(n,7) and not v1(n-h7,7) else 0
        old, coeff = coefficients(i,j)
        means[i,j] = F(sum(a*b for a,b in zip(
            coeff,(mass7*121,allowed7*121,mass7*good11,allowed7*good11))),P*SCALE**2)
        if drop == 0:
            assert means[i,j] == old
    return means


def target_value(histogram, n, drop):
    masks = []
    for m in range(4):
        scaled = {
            z: c*(SCALE-drop*((n-z)%49==0))
            for z, c in histogram.items()
            if not (m&1 and v1(n-z,7) or m&2 and v1(n-z,11))
        }
        masks.append(pullback(scaled))
    return sum(masks[m][i,j]*coefficients(i,j)[1][m]
               for i,j,m in product(range(3),range(3),range(4)))


def check():
    assert [len(orbit(9, m)) for m in (7,49,121,P,Q)] == [3,21,5,105,5145]
    assert len(orbit(25,P)) == 1155
    # A genuine old common-root pair, with both odd exponent classes fixed.
    def native_lifts(c,d):
        fixed = (pow(3,c,Q)+pow(5,d,Q))%Q
        lifts = {(pow(3,c+420*i,Q)+pow(5,d,Q))%Q for i in range(49)}
        assert lifts == set(range(fixed%P,Q,P))
        return lifts

    left, right = native_lifts(3,19), native_lifts(17,21)
    assert left == right and len(left) == 49
    n0 = 220+432*38
    assert (n0-min(left))%49 == 0
    for pair in (left,right):
        assert sum((n0-z)%343 == 0 and (n0-z)%2401 != 0 for z in pair) == 6
    print("native common fibre: 43 x 43 surviving high label pairs out of 49 x 49")
    h = Counter((27*u+5*v)%P for u,v in product(orbit(9,P),orbit(25,P)))
    assert (len(h),sum(h.values())) == (4620,121275)
    mass = sum(h.values())**2
    bins = pullback(h)
    assert sum(bins.values()) == mass and min(bins.values()) >= 0
    print(f"old joint histogram: {len(h)} residues, {sum(h.values())} single-label addresses")
    results = {}
    for drop in (0,6):
        means = target_means(drop)
        mean = sum(n*means[levels] for levels,n in bins.items()) / mass
        denom = mass*SCALE**2
        results[drop,0] = mean
        print(f"drop={drop}/49, CRT mean floor at 10^12: {mean*10**12//1}")
        for r in (1,2):
            signed = F(0)
            for a in (4,220):
                lo = (432*r-a)//432+1
                hi = (864*r-a)//432+1
                assert (lo,hi) == (r,2*r)
                signed += sum(target_value(h,a+432*k,drop)/denom-mean for k in range(lo,hi))/2
            results[drop,r] = signed
            print(f"r={r}, E floor at 10^12: {signed*10**12//1}")
    assert {key:val*10**12//1 for key,val in results.items()} == {
        (0,0): 676306495835, (0,1): -98551154269, (0,2): 20372271225,
        (6,0): 672660588241, (6,1): -100307383914, (6,2): 22008308694,
    }
    for r in (1,2):
        delta = results[6,r] - results[0,r]
        guess = results[6,0]/results[0,0] * results[0,r]
        assert results[6,r] != guess
        print(f"r={r}, correction floor at 10^12: {delta*10**12//1}")
        print(f"r={r}, exact new E: {results[6,r]}")
    print("PASS shared-period lift, old comparator, and two original cuts")


def authenticate(directory):
    data = json.loads(Path(__file__).with_name("ANCHORS.json").read_bytes())
    for source in data["sources"]:
        name = source["replay_filename"]
        raw = (directory/name).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == source["git_blob"], name


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path)
    args = parser.parse_args()
    if args.source_dir is not None:
        authenticate(args.source_dir)
    check()
