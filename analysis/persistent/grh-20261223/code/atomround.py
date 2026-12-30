"""Here: python3 -I -B -S code/atomround.py | cmp - code/receipts/atomround.txt"""
from fractions import Fraction as F
from math import floor,ceil
from collections import Counter

def main():
    # K=(3*T_{3B}-T_B)/2. The bound for the derivative uses pi>3.
    assert F(1,9)+F(2,3)*(1+2)<4
    assert F(3*3+1,2)*4/2==10
    cases=count=big=at_half=probes=0
    high=F(0)
    for units in range(12,31):
        for k in range(0,7*(units-10)):
            a=F(k,7)
            d=units-a
            assert d>10
            # On (0,1) the odd primitive is d*x+a/2.
            # Left and right limits matter at both ends.
            right0=floor((a+1)/2)
            left0=-right0
            c=Counter()
            if right0:c[F(0)]=2*right0
            for j in range(units):
                x=(F(2*j+1,2)-a/2)/d
                if 0<x<1:c[x]+=1
            assert c[F(0)]==right0-left0
            assert sum(c.values())==units
            assert all(c[x]==c[(-x)%1] for x in c)
            if c[F(0)]>1:big+=1
            if (a+1)%2==0:at_half+=1
            cases+=1;count+=units
            # Every interval error is a difference of two cumulative errors.
            # Check both limits at all break points and extra rational nodes.
            val=0
            e=[]
            for x in sorted(set(c)|{F(j,17) for j in range(18)}):
                left=d*x+(a/2 if x>0 else -a/2)
                right=d*x+(3*a/2 if x==1 else a/2)
                assert val-right0==ceil(left-F(1,2))
                e.append(val-right0-left)
                val+=c[x%1]
                assert val-right0==floor(right+F(1,2))
                e.append(val-right0-right)
                probes+=2
            assert max(e)-min(e)<=1
            high=max(high,max(e)-min(e))
    print('cases, integer mass, repeated atom at 0, half-endpoint, one-sided probes, worst discrepancy')
    print(cases,count,big,at_half,probes,high)
    assert big*2>cases and at_half>50 and high==1
if __name__=='__main__':main()
