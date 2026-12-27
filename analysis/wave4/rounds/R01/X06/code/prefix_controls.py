"""Count direct Haar survivors after each prefix with one fixed label per prime."""
from itertools import product
import json
import sys

PRIMES=(7,31,43,71)
PERIOD=105
AREA=PERIOD**2


def masks(p,c):
    left=[3**c[0]*pow(9,a,p)%p for a in range(PERIOD)]
    right=[5**c[1]*pow(25,b,p)%p for b in range(PERIOD)]
    storage=[bytearray((AREA+7)//8) for _ in range(p)]
    for i,(x,y) in enumerate(product(left,right)):
        storage[(x+y)%p][i//8]|=1<<(i%8)
    return tuple(int.from_bytes(bits,"little") for bits in storage)


def main(label):
    parity=divmod(label,2)
    a,b,c,d=[masks(p,parity) for p in PRIMES]
    extrema=[max(x.bit_count() for x in a),0,0]
    second=[x|y for x,y in product(a,b)]
    extrema[1]=max(x.bit_count() for x in second)
    third=[x|y for x,y in product(c,d)]
    extrema[2]=max((x|y).bit_count() for x,y in product(second,third))
    counts=[AREA-cap for cap in extrema]
    assert counts[2]==[7429,6350,6350,7417][label]
    print(json.dumps(dict(parity=parity,points=AREA,assignments=len(second)*len(third),
                          min_survivors_by_prefix=counts)))


if __name__=="__main__":
    main(int(sys.argv[1]))
