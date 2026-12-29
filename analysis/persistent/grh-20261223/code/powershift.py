"""Here: python3 -I -B -S code/powershift.py | cmp - code/receipts/powershift.txt"""
from math import gcd,lcm
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from empirical import samples
from primeindex import divisors
def exponents():
    a,b,c,t=map(F,('.455','.545','.091','.4'))
    assert a+b==1 and b+c-1+2*a*t==0
    assert t*200+200+2-1000==-718
    assert F(4)**2<2**5
    assert b-F('.5')==F('.045') and c-F('.5')==F('-.409')
    assert F('.5')-3*a==F('-.865') and 2*a-1+2*b-a==b
    assert b-F('.544')>F(1,10000) and 1998+5<10**10
    print('critical weight',t,'powers',2*a*t,2*a-1+2*b-a,'PASS')
def test():
    total=zero=single=both=0
    for a,q,A,B in [(11,23,3,1),(13,23,1,3),(11,29,9,3),(13,29,3,3)]:
        for p,l,*_ in samples(a,q,A,B):
            assert gcd(l,A*B)==1 and p%4==3
            total+=1
            n=0
            for u in divisors(A*l):
                for v in divisors(B*l):
                    m=lcm(u,v)
                    assert (p-1)%m==0
                    true=pow(9,(p-1)//u,p)==pow(25,(p-1)//v,p)==1
                    changed=pow(9,l*((p-1)//u),p)==pow(25,l*((p-1)//v),p)==1
                    assert changed and true==(m%l!=0)
                    if true:zero+=1
                    else:
                        assert m%(l)==0 and l*lcm(A,B)%m==0
                        n+=1
                        if u%l or v%l:single+=1
                        else:both+=1
            assert n==3*len(divisors(A))*len(divisors(B))<=4*A*B
    print('positions, unchanged, one, both',total,zero,single,both,'PASS')
if __name__=='__main__':exponents();test()
