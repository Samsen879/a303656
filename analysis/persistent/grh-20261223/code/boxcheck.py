"""Here: python3 -I -B -S code/boxcheck.py | cmp - code/receipts/boxcheck.txt"""
from fractions import Fraction as F
from itertools import product
from math import prod,isqrt,gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from boxheight import fk,params,steps,costs,sp,lp
root=Path(__file__).parent/'receipts'
def nu():
    # Use only cubic comparisons for every individual bound, independently of the stopping k.
    assert len(sp)==10 and lp[0]==37
    U=[(s,costs(s)[0]) for s in range(12,128)]
    last=F(177,4**127)
    assert F('3.08')**3<=last**3*prod(lp[:90])**2
    n=0
    for i,k in product(range(11),range(91)):
        I=F(4,3)**i*2**k
        J=min(I,max(F(4,3)**10,I/2))
        d=prod(sp[:i]+lp[:k])
        for s,Q in U:
            b=Q/(5*J)
            if b<F(59*(3+s//34),4**s):
                assert b*d>1 and (b*d-1)**3>=F('2.08')**3*d
            n+=1
    print('prices by integer comparison',n)
    tbl={}
    for row in (root/'boxheight.txt').read_text().splitlines():
        if row.startswith('from '):
            t=row.split();tbl[int(t[1])]=int(t[-1])
    assert len(tbl)==11
    for a in range(12,23):
        v=sum(isqrt(8**(s-a))*q for s,q in U if s>=a)
        rem=F(tbl[a],10**8)-v
        assert rem>0 and (rem*F('.08')/125000)**50*2**(7*128+75*a)>=1
    assert F('3.08')*735*32<72448 and 5*147*32==23520
    assert (5*72448)**75<226**178
    assert 2**2<3**2 and F(1,2)<F('2.08')
    print('sum checks',len(tbl))
def actual():
    panels=targets=0
    for p in fk.inert_primes(7,1031):
        h,g=fk.periods(p);n=gcd(h,g);D=h*g//n
        j=p.bit_length()-1;u,v=params(j)
        assert u<=h and v<=g and D>=u*v
        for parity in product((0,1),repeat=2):
            a=fk.fibre_counts(p,parity)
            assert sum(a)==h*g and a[0]<=n and a[0]*u*v<=h*g
            E=max(a[1:])
            assert E*u*v<=steps(u,v)*h*g
            assert E<=1+4*F(h*g,p) or (E-1)**3<=F('2.08')**3*h*g
            assert (E-n)**3<=F('2.08')**3*D*n**3
            panels+=1;targets+=p
    print('all targets',targets,'panels',panels)
def applications():
    sets={}
    for k in range(3):
        for line in (root/f'matchnew{k}_check.txt').read_text().splitlines():
            t=line.split()
            if t[0]=='best' and t[2]=='3072':
                j=int(t[1])
                for c,n in enumerate(t[3::2]):
                    if n!='NA':
                        assert (j,c) not in sets
                        sets[j,c]=int(n)
    for j,back,pay in [(226,629674,612881),(236,291138,339881)]:
        loss=ceil(F(10**8,32*(j-1)))
        a=[sets[j,i]+back-pay for i in range(4)]
        print('J',j,'normal',*a,'cap',loss,'after cap and drop 18',*(v-loss-5211 for v in a))
if __name__=='__main__':nu();actual();applications()
