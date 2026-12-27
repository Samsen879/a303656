"""Here: python3 -I -B -S code/primeweights.py gen >.work/primeweights.csv
Here: python3 -I -B -S code/primeweights.py check
"""
from pathlib import Path
from math import prod,ceil
from fractions import Fraction as F
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
Q=(7,13,31,97,251,997,9973,99991)
S=1<<44
A=1<<72
def products():
    yield 'y','r','plain','inflated'
    P=fk.primes_upto(max(Q))[1:]
    assert P[0]==3 and P[-1]==Q[-1]
    for r in range(1,32):
        x=y=A
        for p in P:
            a=int(p**((32-r)/32)*S)
            v=p**(32-r)<<1408
            while a**32>v:a-=1
            while (a+1)**32<=v:a+=1
            assert S<a and a**32<=v<(a+1)**32
            den=a-S
            x+=-(-x*S//den)
            if p<=31:y+=-(-y*4*S//(3*den))
            else:y+=-(-y*2*S//den)
            if p in Q:
                yield p,r,(x-1).bit_length()-72,(y-1).bit_length()-72
def fetch():
    path=Path('code/receipts/primeweights.csv')
    rows={}
    for z in csv.DictReader(open(path)):
        y,r,h,k=map(int,z.values())
        assert 1<=r<=31 and 0<h<=k
        rows[y,r]=(h,k)
    assert len(rows)==len(Q)*31
    return rows
def check():
    f=fetch()
    P=fk.primes_upto(100000)[1:]
    # Second method, 80 binary places, use five successive square roots.
    from math import isqrt
    M=1<<80
    cnt=0;full=0
    for r in range(1,32):
        a=b=M
        for p in P:
            num=p**(32-r)<<2560
            for _ in range(5):num=isqrt(num)
            d=num-M
            a+=-(-a*M//d)
            s,t=(4,3) if p<=31 else (2,1)
            b+=-(-s*b*M//(d*t))
            cnt+=1
            if p in Q:
                x,y=f[p,r]
                assert a<=M<<x and b<=M<<y
                full+=1
    print('products primes bands',cnt,full,'PASS')
    # Direct enumeration of smooth integers through 32767, exact raising.
    from collections import Counter
    for y,r in ((7,20),(31,12),(97,17),(251,8),(997,13)):
        V=Counter()
        for n in range(1,32768,2):
            fac=fk.factorize(n)
            if fac and max(fac)>y:continue
            I=prod((F(4,3) if p<=31 else F(2) for p in fac),start=F(1))
            z=n**(32-r)<<2560
            for _ in range(5):z=isqrt(z)
            V[0]+=-(-M**2//z);V[1]+=ceil(I*M**2/z);V[2]+=1
        assert all(V[i]<=M<<f[y,r][i] for i in (0,1))
        print(y,r,'partial',V[2],'PASS')
if __name__=='__main__':
    if sys.argv[1]=='gen':csv.writer(sys.stdout,lineterminator='\n').writerows(products())
    else:assert sys.argv[1]=='check';check()
