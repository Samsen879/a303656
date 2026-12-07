"""Rebuild the labelled cubic grid from the order census and a generator -9."""
import json
from math import isqrt
from pathlib import Path
import sys


def grid(p):
    candidates=[]
    for t in range(1,isqrt(p//3)+1,2):
        remaining=p-3*t*t
        k=isqrt(remaining//4)
        if 4*k*k==remaining:
            candidates.append((k if k%3==1 else -k,t))
    assert len(candidates)==1
    k,t=candidates[0]
    beta=(-1-2*k*pow(t,-1,p))*pow(2,-1,p)%p
    assert beta!=1 and (beta*beta+beta+1)%p==0
    powers=(1,beta,beta*beta%p)
    c4=powers.index(pow(4,(p-1)//3,p))
    direction=powers.index(pow(-9,(p-1)//3,p))
    assert direction in (1,2)
    table=bytearray(p)
    x=1
    order=(-9)%p
    labels=[3*(i%2)+direction*i%3 for i in range(6)]
    for _ in range((p-1)//6):
        for label in labels:
            table[x]=label
            x=x*order%p
    assert x==1
    counts=[0]*36
    for a in range(2,p):
        counts[table[a]*6+table[p+1-a]]+=1
    sectors=[]
    for u in (0,1):
        for v in (0,1):
            matrix=[counts[(3*u+i)*6+3*v:(3*u+i)*6+3*v+3] for i in range(3)]
            total=sum(map(sum,matrix))
            assert 9*sum(a*a for line in matrix for a in line)-total*total==(2*p if u==v==1 else p+1)
            sectors.append(matrix)
    assert sum(sum(map(sum,matrix)) for matrix in sectors)==p-2
    return [p,[k,t,beta,c4],sectors]


if __name__=="__main__":
    primes=list(map(int,Path("code/cubic_primes.txt").read_text().split()))
    for p in primes[int(sys.argv[1]):int(sys.argv[2])]:
        print(json.dumps(grid(p),separators=(",",":")))
