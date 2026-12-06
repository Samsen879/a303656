#!/usr/bin/env python3
"""Selective #769/#773 audit at two active primes. No label histogram."""
import argparse
import json
from fractions import Fraction as F
from hashlib import sha1
from itertools import accumulate
from math import lcm
from pathlib import Path

P = 7**2 * 11**2
Q = 7**4 * 11**4
A, STEP = 220, 432
S, T = 3**3 + 5**19, 3**17 + 5**21


def val(n, p):
    assert n
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e


def exact(n, p, e):
    return n % p**e == 0 and n % p**(e+1) != 0


def checked_order(a, modulus, order):
    assert pow(a, order, modulus) == 1
    assert all(order%p or pow(a, order//p, modulus) != 1 for p in (3,5,7,11))
    return order


def label_clock():
    assert (val(9**3-1,7),val(9**5-1,11)) == (1,2)
    assert (val(25**3-1,7),val(25**5-1,11)) == (1,1)
    old9 = lcm(checked_order(9,49,21),checked_order(9,121,5))
    old25 = lcm(checked_order(25,49,21),checked_order(25,121,55))
    new9 = lcm(checked_order(9,2401,1029),checked_order(9,14641,605))
    new25 = lcm(checked_order(25,2401,1029),checked_order(25,14641,6655))
    assert (old9,old25,new9,new25) == (105,1155,622545,6847995)
    assert Q == P**2 and new9//old9 == new25//old25 == Q//P
    assert S%P == T%P == 2720
    # Actual labels with d fixed and c advanced by 420, retaining
    # both old exponent reads, both parities, and the same mod-16 support.
    for s,c,d in ((S,3,19),(T,17,21)):
        assert c%2 == d%2 == 1 and c >= 3
        assert pow(3,420,16) == 1
        lifts = {(pow(3,c+420*j,Q)+pow(5,d,Q))%Q for j in range(Q//P)}
        assert lifts == set(range(s%P,Q,P))
        assert sum(exact(S-z,7,3) for z in lifts) == 6*121
        assert sum(exact(S-z,11,3) for z in lifts) == 10*49
        assert sum(exact(S-z,7,3) and exact(S-z,11,3) for z in lifts) == 6*10
    print(f"joint orders {(old9,old25)} -> {(new9,new25)}; uniform over {Q//P} higher lifts")


def local_profile(p, t):
    hits = sum((t-z)%p**2==0 for z in (S,T))
    if hits < 2:
        return F(1) - hits*F(p-1,p**2)
    diff = val(T-S,p)
    removed = (2*(p-1) if diff==2 else p if diff==3 else p-1)
    return 1-F(removed,p**2)


def periodic_prefix(weights):
    prefix = list(accumulate(weights, initial=0))

    def at(z):
        turns, end = divmod(z,len(weights))
        return turns*prefix[-1]+prefix[end]

    return at


def endpoints(x):
    return (x-A)//STEP+1, (2*x-A)//STEP+1


def fixed_pair():
    assert (val(T-S,7),val(T-S,11)) == (3,2)
    assert S%16 == T%16 == 8 and A%216 == 4 and A%16 == (T+4)%16
    assert S%3 == T%3 == 2
    target = S % P
    assert (local_profile(7,target),local_profile(11,target)) == (F(6,7),F(101,121))
    for p in (7,11):
        actual = sum(not any(exact(target+p*p*j-z,p,3) for z in (S,T)) for j in range(p*p))
        assert F(actual,p*p) == local_profile(p,target)
    # Exact CRT joining of the actual high target digits.
    good = sum(not any(exact(target+P*j-z,p,3) for p in (7,11) for z in (S,T))
               for j in range(Q//P))
    assert good == 42*101
    true_pass = F(good,Q//P)
    wrong_pass = F(6,7)*F(111,121)**2
    assert true_pass == F(606,847) < wrong_pass
    print(f"fixed pair ({S},{T}), common-low pass {true_pass}, independent-11 proxy {wrong_pass}")

    # The actual row-7 and row-11 v=1 masks share one root each.
    assert S%49 == T%49 and S%121 == T%121
    r7,r11 = F(6,49),F(10,121)
    g = 1+r7/(1-r7)+r11/(1-r11)
    c7,c11 = 1/(g*(1-r7)),1/(g*(1-r11))
    assert (g,c7,c11) == (F(5869,4773),F(5439,5869),F(5203,5869))
    rows = [[],[]]
    for k in range(P):
        n = A+STEP*k
        w = 1-c7*exact(n-S,7,1)-c11*exact(n-S,11,1)
        w7 = w*w*local_profile(7,n)
        rows[0].append(w7*local_profile(11,n))
        fake = (1-F(10,121)*((n-S)%121==0))**2
        rows[1].append(w7*fake)

    endings = (
        (276,439,(276,552),F(-33478726314322,172978879554943),F(-3907472898098062,20930444426148103)),
        (276,441,(276,553),F(-505978286259,172978879554943),F(81195481887561,20930444426148103)),
        (406,879,(406,813),F(2895121901407,15725352686813),F(364031524881447,1902767675104373)),
        (406,881,(407,813),F(-160915301798,24711268507849),F(2239770530042,2990063489449729)),
    )
    functions = [periodic_prefix(row) for row in rows]
    means = [at(P)/P for at in functions]
    base = Q*(T//(STEP*Q)+1)
    for r, numerator, bracket, actual, proxy in endings:
        x = STEP*(base+r)+F(numerator,4)
        lo,hi = endpoints(x)
        assert x>T and (lo-base,hi-2*base) == bracket
        values = [at(hi)-at(lo)-(hi-lo)*mean for at,mean in zip(functions,means)]
        assert values == [actual,proxy]
        if numerator in (441,881):
            assert values[0]<0<values[1]
        print(f"Z mod P={r}, xi={F(numerator,4)}, bracket={bracket}: actual={values[0]}, proxy={values[1]}")
    print("PASS conditional products and both physical endpoint atoms")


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
    label_clock()
    fixed_pair()
