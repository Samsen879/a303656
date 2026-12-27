"""Exhaust fixed targets by actual native incidence masks, four parity classes."""
from itertools import product
import json
import sys

PERIOD=315
AREA=PERIOD**2


def label_masks(p,parity):
    rows=[pow(9,a,p)*3**parity[0]%p for a in range(PERIOD)]
    cols=[pow(25,b,p)*5**parity[1]%p for b in range(PERIOD)]
    result=[bytearray((AREA+7)//8) for _ in range(p)]
    for i,(x,y) in enumerate(product(rows,cols)):
        result[(x+y)%p][i//8]|=1<<(i%8)
    return [int.from_bytes(bits,"little") for bits in result]


def main(label,z7):
    parity=divmod(label,2)
    seven=label_masks(7,parity)[z7]
    eleven,nineteen,thirtyone,fortythree=[label_masks(p,parity) for p in (11,19,31,43)]
    scores=[0,0,0]
    ties=[0,0,0]
    candidates=0
    witness=None
    for z19,z43 in product(range(19),range(43)):
        triple=seven|nineteen[z19]|fortythree[z43]
        raw=triple.bit_count()
        assert raw%25==0
        score=raw//25
        if score>=scores[0]:
            ties[0]=ties[0]+1 if score==scores[0] else 1
            scores[0]=score
        for z11,m11 in enumerate(eleven):
            fourth=triple|m11
            score=fourth.bit_count()
            if score>=scores[1]:
                ties[1]=ties[1]+1 if score==scores[1] else 1
                scores[1]=score
            for z31,m31 in enumerate(thirtyone):
                score=(fourth|m31).bit_count()
                candidates+=1
                if score>=scores[2]:
                    ties[2]=ties[2]+1 if score==scores[2] else 1
                    scores[2]=score
                    witness=[z7,z11,z19,z31,z43]
    print(json.dumps(dict(parity=label,z7=z7,scores=scores,ties=ties,
                          assignments=candidates,five_witness=witness)))


if __name__=="__main__":
    main(*map(int,sys.argv[1:]))
