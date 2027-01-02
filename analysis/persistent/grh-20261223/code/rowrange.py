"""Here: python3 -I -B -S code/rowrange.py | cmp - code/receipts/rowrange.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowmix import fk
def ceiling(x,y):
    a,b=0,2**40
    assert x<F(b,10**9) and y>0 and (F(b,10**9)-x)**3>=y
    while b-a>1:
        t=(a+b)//2
        if (F(t,10**9)-x)**3>=y:b=t
        else:a=t
    assert (F(b-1,10**9)-x)**3<y
    return b
def ranges():
    print('q does not divide k, lower exponent of Q, k, Omega(r), price x1e9 up')
    for s,k,z in [(15,31,3),(17,47,4),(18,47,5),(19,125,4),(20,125,5),(20,64,6),(20,31,7),(21,125,6),(22,47,8),(23,31,9)]:
        x=F(1,2)+F(2**z,2**s)
        y=F(k,2**s)*(F(52,25)*F(4,3)**z)**3
        u=ceiling(x,y)
        print(s,k,z,u)
        assert u<10**9
def compare():
    count=0
    for p in fk.primes_upto(257)[1:]:
        v=F(1,p)
        for a in range(1,15):
            for b in range(a+1):
                c=[F(p-int(0<i<a),p+1) for i in range(a+1)]
                assert sum(x*v**i for i,x in enumerate(c))==1
                # t^3 is replaced by v. Multiplication by 1-t+t^2
                # gives 1+t+t^2-t^(1+b)-t^(1+a-b).
                terms=[F()]*3
                for i,x in enumerate(c):
                    for j,y in enumerate((1,-1,1)):
                        k=j+abs(i-b);terms[k%3]+=x*y*v**(k//3)
                for j in [1+b,1+a-b]:terms[j%3]+=v**(j//3)
                assert terms==[1]*3
                count+=1
    print('local identities',count)
if __name__=='__main__':compare();ranges()
