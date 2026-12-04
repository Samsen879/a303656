from fractions import Fraction as F
from itertools import product
from math import gcd

M = 216 * 13**2

def rational_phase_check(c, q, d, bs, h):
    k = 24 // d
    Q = c*c + q*q
    r = (-k*pow(c, -1, q) - bs) * pow(M, -1, q) % q
    b0 = bs + M*r
    lhs = (-F(k*c, Q) - b0) / (M*q)
    rhs = F(k*q, M*c*Q) - F((k+c*bs)*pow(q, -1, M*c), M*c)
    assert (h*(lhs-rhs)).denominator == 1
    cterm = -h*(k+c*bs)*pow(q, -1, M*c)*pow(M, -1, c)
    assert (cterm + h*k*pow(M, -1, c)*pow(q, -1, c)) % c == 0
    return b0

n = M
X, H, q = 27*n**150, 9*n**100, n**60+1
ctypes = (n**54+1,(n**27+1)**2)
for (alpha, bs), c, sign in product(((73,199),(181,37)), ctypes, (-1,1)):
    assert gcd(c, q)==gcd(c*q,M)==1
    assert c**25<=X**9 and q**5<X**2<(4*q)**5
    b0 = rational_phase_check(c,q,1,bs,1)
    base = sign*8*n**75
    b = base+(b0-base)%(M*q)
    A = (24+b*c)//q
    assert A*q-b*c==24 and b%M==bs
    f=(A-q)**2+(b+c)**2
    assert f%4 == 0 and f%13==0 and f%169!=0 and (f+96)%13!=0
    m=f//4
    assert m%216==alpha and X<=3*(m-H) and m<=X
    Q=c*c+q*q
    y=b*Q+24*c
    def square(level):
        return q*q*(Q*(4*level+48-Q)-24**2)
    assert sign*y>0 and y*y==square(m)
    assert square(m-H)<y*y<square(m+H)

N=0
for d, bs, j, h in product((1,2,3,4,6,8,12,24),(199,37),range(1,290),(1,17,289)):
    q=1+M*j
    if gcd(q,289)==1:
        rational_phase_check(289,q,d,bs,h)
        N+=1

T = F(83,600)+F(1,2)-F(2,5)
terms=(F(2,5)+(F(9,25)-T)/2, 3*F(9,25)/2+T/2)
assert max(terms)==F(791,1200) and F(2,3)-max(terms)==F(3,400)
assert F(2,5)+F(9,25)-F(83,600)==F(373,600)
assert F(83,600)+F(1,6)-F(2,5)==-F(19,200)
print("Eight native endpoint controls passed.")
print(f"{N} full 17-squared rational-phase controls and the exact exponent budget passed.")

