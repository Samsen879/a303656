from fractions import Fraction as F
from math import gcd
def main():
    M = 216*13**2
    for alpha,b,t,B,T,Q in ((73,199,223,2,4,1),(181,37,61,1,0,2)):
        assert gcd(b,5*M)==1
        c=(t-24)*pow(b,-1,M)%M
        D=((t-1)**2+(b+c)**2)% (4*M)
        assert c==1 and D%4==0 and D//4%216==alpha
        assert (D//4)%13==0 and (D//4)%169!=0
        c5=(T*Q-24)*pow(B,-1,5)%5
        assert ((T-Q)**2+(B+c5)**2)%5!=0 and ((T+Q)**2+(B-c5)**2)%5!=0
    assert F(1,15)<F(67,1000) and F(9,100)*128>F(9073,1000)
    assert F(1,2)+F(1,15)<F(2,3)<F(1,2)+F(2,5)
    print("Confirmed both asymptotic charts, level and packet-spacing inequalities.")
if __name__=="__main__":
    main()
