from math import gcd, isqrt

def reduce_form(a,b,c):
    while True:
        q = (a-b)//(2*a)
        b,c = b+2*a*q,c+b*q+a*q*q
        if a<c or (a==c and b>=0):
            return a,b,c
        a,b,c = c,-b,a

D,R = 65*61,2011
assert R%7==2 and (R*R+D)%7**4==0
assert reduce_form(7**4,2*R,(R*R+D)//7**4)==(61,0,65)

assert 145==5*29==6**2+109==12**2+1
assert all(p%j for p in (5,29,61,109)
           for j in range(2,isqrt(p)+1))
assert 145*6**2+109==73**2 and gcd(73,2*145*109)==1
assert 2**2%5==29%5 and 11**2%29==5
assert 73%4==1 and pow(73,2,5)==4
print("original order: 65 fourth, 145 square but not fourth")
