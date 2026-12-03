#!/usr/bin/env python3
"""Independent #765 chart controls with literal exponents and no giant integers."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from json import loads
from math import gcd, prod
from pathlib import Path

GRAPH_SHA = "0d6c8f97427726d190386e3d3b7b665a4b2f600933c9cad33fb44606d809c027"
HEAD = "969d79bab53340ed6aaf46f2904207ccda1ddc07"
PROOF_BLOB = "ee47037c32934ae4bc4ed728281255c7cd52de90"
PRIMES=(103,127,131,151)
P=prod(PRIMES)
G=72*P*P
J=27*P
C,U,V=20186395111860173428050,696150,156026934144900
R=(P+1)//2
K=C-U*R
Q=1591
R_SHIFT=445932687443


def authenticate_graph(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==GRAPH_SHA
    j=loads(raw)
    (n,)=tuple(n for n in j["nodes"] if n["id"]=="pr765")
    (pin,)=tuple(p for p in j["source_byte_pins"] if p["node"]=="pr765" and p["role"]=="proof")
    assert n["commit"]==pin["commit"]==HEAD and pin["git_blob"]==PROOF_BLOB
    assert any((e["from"],e["to"],e["type"])==("pr765","pr736","frozen_input")
               for e in j["edges"])


def native_labels(m):
    return tuple((pow(3,a,m)+pow(5,b,m))%m
                 for a,b in ((C,C),(K+U,U),(K,U+V)))


def gap(m):
    _,first,second=native_labels(G*m)
    value,remainder=divmod((first-second)%(G*m),G)
    assert not remainder
    return value


def delta_one(m):
    H,h1,_=native_labels(G*m)
    value,remainder=divmod((H-h1)%(G*m),G)
    assert not remainder
    return value


def a_coordinate(m):
    quotient,remainder=divmod(gap(2*Q*m),Q)
    assert not remainder and (quotient-Q)%2==0
    u1=((quotient-Q)//2)%m
    return (u1*u1-delta_one(m))%m


def b_shift(m):
    return 4*R_SHIFT*pow(5,C//2,m)%m


def exact_crt(residues):
    modulus=prod(m for _,m in residues)
    direct=sum(a*(modulus//m)*pow(modulus//m,-1,m) for a,m in residues)%modulus
    reconstruct,active=0,1
    for a,m in residues:
        assert gcd(active,m)==1
        reconstruct+=active*((a-reconstruct)*pow(active,-1,m)%m)
        active*=m
    assert active==modulus and direct==reconstruct
    return direct,modulus


def vertical_control():
    # Z=Y+B. The dyadic read follows from exact divisibility before division.
    assert C%2==0 and gap(2*Q)==Q
    assert a_coordinate(64)==0 and b_shift(8)==4
    assert b_shift(64)**2%64==16
    assert {(x*x-a_coordinate(64)-b_shift(64)**2)%64 for x in range(4,64,8)}=={0}

    panel=[(4,8)]
    for m,x in [(27,1)]+[(p,0) for p in PRIMES]:
        b=b_shift(m)
        assert gcd(2*b,m)==1
        z=(x*x-a_coordinate(m)+b*b)*pow(2*b,-1,m)%m
        panel.append((z,m))
    z,period=exact_crt(panel)
    assert (z,period)==(1697015060,55891136376) and 0<2*z<period
    assert all((z-period)%m==a for a,m in panel)
    assert z-period==-54194121316

    # Reversing the vertical sign preserves the early squares and the
    # mod-8 read. The receiver at 103 detects the wrong representative.
    p=103
    good=(z-b_shift(p))%p
    bad=(-z-b_shift(p))%p
    assert good==0 and bad==27 and ((-z)%8)==z%8
    bad_read=G*bad*bad%p**3
    assert bad_read==16*p**2==169744
    assert all((u*u+bad*bad)%p for u in range(p))

    # The real extremum for the literal q has Y=-B. Its X^2 is impossible
    # modulo 64 even without imposing the designated dyadic X class.
    false_square=(a_coordinate(64)-b_shift(64)**2)%64
    assert false_square==48 and all(x*x%64!=false_square for x in range(64))
    print("Z=Y+B CRT atoms",panel)
    print("nearest signed representative, period, preceding representative",z,period,z-period)
    print("opposite sign: modulo-103 Y =",bad,"; original receiver cube read",bad_read)
    print("real endpoint Y=-B forces nonsquare X^2 mod 64 =",false_square)


def verify_height_guards():
    assert C>6000 and K>1000 and 6*K>5*C and K+U<C
    assert 2*(U+V)<K-1 and U>=2
    assert 5<3**2 and Q**2>22
    # D=h1-h2 > 3^K and 3^K/5^(C/2) > (243/125)^1000.
    coefficient=8*R_SHIFT*J*J+2*R_SHIFT+1
    ratio_guard=200*G*Q*coefficient
    assert 243**1000>ratio_guard*125**1000
    assert 3**1000>100*G*Q**2
    assert ratio_guard**2>800*G*Q**2 and ratio_guard>2
    upper_coeff=Fraction(101**2+(200*J+1)**2,40000*G)
    assert upper_coeff<11 and Fraction(99,100)**2-Fraction(1,100)>Fraction(4,5)
    assert 8*G>2
    scale=G*R_SHIFT**2
    assert scale>2*(10**41+1)
    print("literal G,J and G*r^2",G,J,scale)
    print("exact normalized upper coefficient",upper_coeff,"< 11")
    print("all B=4*r*5^(C/2), r != 0: n>2H")
    print("literal r: n-2H > 10^41*H for all factor choices")
    print("literal near-CRT endpoint: D^2/(5Gq^2) < n0-2H < 11D^2/q^2")
    print("literal n0 < 3^(2(K+U)) < 9^C < H^2")


def main():
    args=ArgumentParser(description=__doc__)
    args.add_argument("--graph",type=Path,help="Optional Wave 469 provenance graph")
    opt=args.parse_args()
    if opt.graph:
        authenticate_graph(opt.graph)
        print("Wave 469 #765 source and frozen-input edge verified")
    vertical_control()
    verify_height_guards()


if __name__=="__main__":
    main()
