# Replay here: python3 -I -B -S code/lowexception_witness.py
# Rational intervals for the one-dimensional witness maximum.
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
V=10**28
def root(x):
    assert x>=0
    t=isqrt(V*V*x.numerator//x.denominator)
    return F(t,V),F(t+int(t*t*x.denominator<x.numerator*V*V),V)
def bound(h,lines):
    pts=[(F(0),)*2,(F(1),)*2]
    if 5*h<=2:pts.append(root(1-(5*h/2)**2))
    for a,b in lines:
        l,u=root(25*b*b+20*a)
        pts.append(((5*b+l)/2,(5*b+u)/2))
        if b or h:pts.append(root(b*b/(b*b+h*h)))
    for (a,b),(c,d) in combinations(lines,2):
        if b!=d:
            x=(c-a)/(b-d)
            pts.append((x,x))
    lo=hi=0;count=0
    for l,r in pts:
        l=max(l,F(0));r=min(r,F(1))
        if l>r:continue
        count+=1
        lo=max(lo,h*root(1-r*r)[0]+min(l*l/5,*(a+b*l for a,b in lines)))
        hi=max(hi,h*root(1-l*l)[1]+min(r*r/5,*(a+b*r for a,b in lines)))
    assert lo<=hi and hi-lo<=F(1,10**12)
    return lo,hi,count
def main():
    n=t=cases=0
    for h in (0,2,6,10,20,40,55):
        h=F(h,100)
        for lines in [[(0,0)],[(3,0)],[(0,5)],[(5,2)],[(20,3)],[(1,9),(5,1)],[(0,8),(1,4),(3,2),(5,0)]]:
            L=[(F(i,100),F(j,100)) for i,j in lines]
            lo,hi,z=bound(h,L)
            cases+=1;n+=z
            for k in range(257):
                s=F(k,256)
                x=2*s/(1+s*s);y=(1-s*s)/(1+s*s)
                assert 0<=x<=1 and x*x+y*y==1
                assert h*y+min(x*x/5,*(a+b*x for a,b in L))<=hi
                t+=1
    print("test",cases,n,t)
    x,y,_=bound(F(6,100),[(F(3,100),F(0))])
    print("demo",V,int(x*V),-((-y.numerator*V)//y.denominator))
if __name__=="__main__":
    assert __debug__
    main()
