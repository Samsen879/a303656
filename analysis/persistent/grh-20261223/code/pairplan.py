"""Heuristic policy screen. Here: python3 -I -B -S code/pairplan.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallevels import fk
def screen():
    m=32
    a=[0.]*m
    for k in range(1,36):
        a[k.bit_length()-1]+=(4/3)*2/3**(k+1)
    for p in fk.primes_upto(31)[2:]:
        v=[x*(1-4/(3*p))for x in a]
        for k in range(1,36):
            s=(k+1).bit_length()-1
            for i in range(m-s):v[i+s]+=a[i]*4*(p-1)/(3*p**(k+1))
        a=v
    print([round(x,9)for x in a[:12]])
    ps=[q for q in fk.primes_upto(1<<16)if q>31]
    for x,y in [(4,9),(4,11),(5,5),(5,6),(5,7),(5,8),(5,9),(6,3),(6,4),(6,5),(6,6),(6,7),(6,8),(7,3),(7,4),(7,5),(7,6),(8,4),(8,5)]:
        v=a[:];c=0;hi=[0]*17
        for p in ps:
            b=p.bit_length()
            t=x+(b-6)*y//12
            c+=sum(v[t:])/4
            for i in range(m-2,-1,-1):
                h=v[i]*(1+(i>=t))/p
                v[i+1]+=h;v[i]-=h
            hi[b]=c
        print(x,y,*(round(hi[j],6)for j in [7,9,11,13,14,15,16]))
if __name__=='__main__':screen()
