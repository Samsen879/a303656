"""Here: python3 -I -B -S code/mixcheck.py"""
from fractions import Fraction as F
import random
rng=random.Random(235)
def up(x,y):return [a+b for a,b in zip(x,y)]
def inner(x,y):return sum(a*b for a,b in zip(x,y))
def sq(x):return inner(x,x)
def normdiff(a,b,c):
    # sqrt(a) >= sqrt(b) + c, with rational inputs
    t=a-b-c*c
    return t>=0 and t*t>=4*b*c*c
def test():
    N=0;K=0
    for it in range(1024):
        def vec():
            return [rng.randint(0,200) for _ in range(11)]
        actual=vec()
        v=up(actual,vec() if it%2 else [0]*11)
        B=vec() if it%3 else [0]*11
        u=vec() if it%5 else [0]*11
        R=up(B,u);z=up(v,B)
        y2=sq(actual);h2=sq(v);b2=sq(B);c=inner(v,B)
        # right side for squared norm after weighting the residual
        lhs=sq(up(actual,R))
        one=lhs-y2-b2-2*c-sq(u)
        assert one<=0 or one**2<=4*sq(u)*(h2+2*c+b2)
        assert sq(z)==h2+2*c+b2
        # For the scalar monotonicity make the large square a perfect square.
        H=rng.randint(0,100);E=F(rng.randint(0,100),10)
        offset=F(it%11,10)*H*H  # h^2-y^2
        start=H*H-offset
        x=F(0)
        for j in range(11):
            d=E*j/10
            assert normdiff(start+2*H*d+d*d,start+2*H*x+x*x,d-x)
            x=d;K+=1
        N+=1
    print(N,'nonnegative vectors and',K,'rational comparisons PASS')
if __name__=='__main__':test()
