"""Here: python3 -I -B -S code/cyclicgap.py | cmp - code/receipts/cyclicgap.txt"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,divisors

def test(l):
    m=l-1
    stats=[0]*3
    for d in divisors(m):
        if d%2==0:continue
        H={i for i in range(1,l)if pow(i,d,l)==1}
        assert len(H)==d
        # H fixes the origin. Each conjugate complement fixes some other point.
        for a in (0,1,l-1):
            for w in range(1,l):
                hits=[]
                for x in range(l):
                    hits.append(sum((x+(w-1)*v-s*(1-w)*a)%l==0 and w in H
                                    for v in range(l)for s in range(1,l)))
                for x,y in product(range(l),repeat=2):
                    # Averaging over two translations and one nonzero scalar.
                    fixed=hits[x]*hits[y]//m
                    assert hits[x]%m==0 and hits[y]%m==0
                    exp=m*l*l*int(x==y==0 and w==1)+m*(int(w in H)-int(w==1))
                    assert fixed==exp
                    stats[0]+=1
                    if fixed:stats[1]+=1
                stats[2]+=1
    return stats

def direct(l):
    n=0
    for d in divisors(l-1):
        if d%2==0:continue
        for w in range(1,l):
            a,b=2%l,1%l
            for x,y in product(range(l),repeat=2):
                count=0
                for s in range(1,l):
                    for c,e in product(range(l),repeat=2):
                        xx=(x+(w-1)*c)*pow(s,-1,l)%l
                        yy=(y+(w-1)*e)*pow(s,-1,l)%l
                        if pow(w,d,l)==1 and (xx+(w-1)*a)%l==0 and (yy+(w-1)*b)%l==0:count+=1
                assert count==(l-1)*(l*l*int(w==1 and (x,y)==(0,0))+int(pow(w,d,l)==1)-int(w==1))
                n+=1
    return n

def exponents():
    assert F('.89')-F('1.445')+F('1.11')==F('.555')
    assert F('.445')+F('.109')<F('.555')-F('.00001')
    assert F('.055')*2**64>3+1000*64**2
    assert F('.555')-F('.5549')>F('.00001')
    for m in range(16,81):
        for s in (F(1,m),F(2,m)):
            g=F(1,2)-(F(3,4)+F(4,m))*s
            b=1-s-(1+g)*(2-s)/3
            assert 1-F('.445')*s-(1+g)*(2-s)/3==F('.555')*s+b
            assert b>=F(2,m*m)
    print('exponent endpoints',130)
if __name__=='__main__':
    exponents()
    print('direct conjugacies',sum(direct(l)for l in (3,5,7,11)))
    tab=[test(l)for l in fk.primes_upto(31) if l>2]
    print('factorized conjugacies, nonzero, multipliers',*map(sum,zip(*tab)))
    print('PASS')
