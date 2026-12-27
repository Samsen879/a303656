"""Separate fixed-row phase and zero-event prefix controls for frozen N2a."""
from itertools import permutations, product
from math import gcd,lcm
import json
import sys

FULL=(1<<27)-1
DIGITS={sum(1<<i for i in range(r,27,3)) for r in range(3)}


def mask(period,residue):
    return sum(1<<i for i in range(residue,27,period)) if residue>=0 else 0


def shape(first):
    lower=[[(r,mask(period,r)) for r in range(-1,period)] for period in (9,9,27,27)]
    singleton=[1<<n for n in range(27)]+[0]
    nine_count=0
    min_nine=27
    ten_count=bad=0
    for (_,a),(_,b),(_,c),(_,d) in product(*lower):
        left=FULL^(mask(3,first)|a|b|c|d)
        nine_count+=1
        min_nine=min(min_nine,left.bit_count())
        for selected in singleton:
            ten_count+=1
            after=left&~selected
            assert after.bit_count()>=9
            bad+=after in DIGITS
    assert min_nine>=10
    expected=0
    if first!=-1:
        for second in set(range(3))-{first}:
            for x,y,z in permutations(range(second,9,3)):
                for u,v,w in permutations(range(z,27,9)):
                    occupied=mask(3,first)|mask(9,x)|mask(9,y)|(1<<u)|(1<<v)|(1<<w)
                    assert FULL^occupied in DIGITS
                    expected+=1
    assert bad==expected
    print(json.dumps(dict(first=first,nine=nine_count,ten=ten_count,minimum=min_nine,confined=bad)))


def phase():
    cases=((7,3,0),(19,9,1),(5167,9,4),(163,27,7),(271,27,16),(487,27,25))
    tables=[]
    for p,period,shift in cases:
        z=(1+pow(25,shift,p))%p
        left=[1]
        while (x:=left[-1]*9%p)!=1:
            left.append(x)
        right=[pow(25,i,p) for i in range(27)]
        assert right[:period]*(27//period)==right
        tables.append([sum(1<<i for i,y in enumerate(right) if (x+y)%p==z) for x in left])
    period=lcm(*(len(table) for table in tables))
    assert period==49815 and gcd(23181795,period)==405
    confined=[]
    for a in range(period):
        forbidden=0
        for table in tables:
            forbidden|=table[a%len(table)]
        if FULL^forbidden in DIGITS:
            confined.append(a)
    assert confined==[0]
    assert sum((a+23181795*j)%period==0 for a,j in product(range(405),range(123)))==1
    print("B0 49815 pure phases, confined=[0], 405 offset classes")


if __name__=="__main__":
    if sys.argv[1]=="phase":
        phase()
    else:
        shape(int(sys.argv[2]))
