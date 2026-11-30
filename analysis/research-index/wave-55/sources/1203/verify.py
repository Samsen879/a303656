from math import gcd, isqrt, prod
from runpy import run_path

s = run_path("verify_nine.py")
R, M, power = s["R"], s["M"], s["power"]
W, V = R+20487*M, 27532*M

P = (7,11,13,17,19,23,29,31,43,47,53,61,67,71,83,107,113,
     131,137,151,163,173,179,211,227,233,239,263,281,283,293,
     307,331,347,359,431,443,463,467,479,487,563,587,643,751,
     787,1051,2143,2467,4259,6883)
assert len(set(P)) == 51
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in P)
assert V == 2**7*3**4*5**2*prod(P)

old = {p for _,_,p,*_ in s["ROWS"]} | {3,7,11,19,23,31}
assert all(0 < abs(10*c-d) < p for c,d,p,*_ in s["ROWS"])
inert = {3} | {p for p in P if p%4==3}
assert len(inert) == 41 and len(inert & old) == 30
rest = inert-old
disc = {p for p in rest if pow(31,(p-1)//2,p)==p-1}
assert disc == {47,67,71,107,131,6883}
assert rest-disc == {43,83,179,239,263}

def raw(j,q):
    y,w = power(W+V*j,q)
    z = 2*y*w % q
    return (500*z**4+180*z*z+10) % q

for p,r in ((43,10),(179,10),(239,212),(263,10)):
    assert power(4*V,p)==(1,0) and raw(0,p)==r

def tau(n,S,p):
    a,b = 2,S
    for bit in bin(n)[2:]:
        c,d,e = (a*a-2)%p,(a*b-S)%p,(b*b-2)%p
        a,b = (d,e) if bit=="1" else (c,d)
    return a

p=83
assert power(4*V,p)!=(1,0) and power(4*V*41,p)==(1,0)
assert 2*power(4*W*41,p)[0]%p == 2
assert all((z*z+356*z+19284)%p==0 for z in (26,33))
assert [tau(41,z,p) for z in (26,33)] == [26,50]

p,h,a = 55171,1061,351
assert gcd(p,V)==1
assert power(4*V*h,p*p)==(1,p*19018)
assert power(4*V*h*p,p**3)==(1,p*p*19018)
assert raw(a,p*p)==p*54646
b = a+h*17834
assert raw(b,p**3)==p*p*39440
c = b+h*p*1160
assert raw(c,p**4)==p**3*36474
assert (2*raw(c,4259**2)+53)%4259**2==4259*4017
print("54 factors; 41 inert safe; Taylor controls 1, 2, 3")
