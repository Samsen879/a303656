from math import gcd, isqrt

w = 145136801226917022041956472894336429954
a, b, c = 11000*w*w+35600*w-15989, 40000*w*w-492800, -640000
D = a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
R, rem = divmod(D, 2**12 * 3**2 * 5**6 * 43)
assert rem == 0 and gcd(R, 2*3*5*43) == 1

p = 9438893953
assert all(p % k for k in range(2, isqrt(p)+1))
assert gcd(R, pow(2, p-1, R)-1) == p
assert R % (p*p) == 5302224835*p

def separated(r, m, n):
    return all(t % n == 0 for t in
               (a+r+2*m, b-m*m-2*r*m, c+r*m*m))

rp, mp = 3951764118, 985457145
assert separated(rp, mp, p) and (rp-mp) % p != 0

H, r, m = 12000, 121372789, 102502400
assert separated(r, m, H*H)
assert (r+m) % H == 3189 and r*m % H == 5600
assert D // H**2 == 4*43*p*(R//p) and D % H**2 == 0

r2 = 7285
assert ((r2+a)*r2*r2+b*r2+c) % 32768 == 0
assert (3*r2*r2+2*a*r2+b) % 2 == 1
assert ((a+r2)**2-4*(b+r2*(a+r2))) % 32768 == 3*4096

def coefs(e):
    return 11000*e*e+35600*e-15989,40000*e*e-492800,-640000
def disc(e):
    a,b,c=coefs(e)
    return a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
def deriv(e):
    a,b,c=coefs(e)
    da,db=22000*e+35600,80000*e
    return 2*a*da*b*b+2*a*a*b*db-12*b*b*db-12*a*a*da*c+18*c*(da*b+a*db)
R1=R//p
s=64000000
assert D//s==3652851959811*R1 and D%s==deriv(w)%s==0
assert gcd(R1,deriv(w)//s)==1
j0=(-(D//s//R1)*pow(deriv(w)//s,-1,R1))%R1
for j in (0,1,j0,j0+p,j0+3*R1):
    z,rem=divmod(disc(w+R1*j),s*R1)
    assert rem==0 and gcd(z,R1)==gcd(j-j0,R1)
e=145143196559569287228686761269362984834
assert (e-w)%73228000327680==0 and (e-w)%p==0
dp=disc(e)
assert dp%(p*p)==0 and dp%(p*p*p)!=0
x=325313328335307446770916519039
aa,bb,cc=coefs(e)
f=((x+aa)*x+bb)*x+cc
u=7758163344
assert x%p==mp and f%p**3==u*p*p and pow(u,(p-1)//2,p)==1
assert (x-rp)%p!=0
print("Literal valuation-one prime, known-prime order, derivative unit, and separate local comparison passed")

assert gcd(a*a-3*b,R1)==1
