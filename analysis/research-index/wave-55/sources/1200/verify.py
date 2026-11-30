from math import gcd, isqrt
from runpy import run_path

s = run_path("verify_nine.py")
R, M = s["R"], s["M"]
W, V = R+20487*M, 27532*M
old = {row[2] for row in s["ROWS"]} | {3,7,11,19,23,31}

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def pell(e,N):
    def mul(x,y):
        a,b=x
        c,d=y
        return (a*c+10*b*d)%N, (a*d+b*c)%N
    r=(1,0)
    for bit in bin(e)[2:]:
        r=mul(r,r)
        if bit=="1":
            r=mul(r,(3,1))
    return r

def tau(n,S,p):
    a,b=2,S
    for bit in bin(n)[2:]:
        c,d,e=(a*a-2)%p,(a*b-S)%p,(b*b-2)%p
        a,b=(d,e) if bit=="1" else (c,d)
    return a

def raw(j,N):
    S=2*pell(40*(W+V*j),N)[0]%N
    return (S*S+356*S+19284)*pow(2000,-1,N)%N

assert pell(10,10**10)==(39480499,5*2496966)
seen=[]
for q in range(7,1062):
    p=52*q-1
    if not prime(q) or V%q==0 or not prime(p) or p in old:
        continue
    if pow(10,(p-1)//2,p)!=p-1 or pow(31,(p-1)//2,p)!=1:
        continue
    seen.append(p)
    L=13*q
    assert pell(40*L,p)==(1,0)
    assert pell(40*q,p)!=(1,0) and pell(40*13,p)!=(1,0)
    assert gcd(L,V)==13 and W%13
    b=pow(31,(p+1)//4,p)
    assert b*b%p==31
    roots=sorted(((-178+20*b)%p,(-178-20*b)%p))
    tag=2*pell(40*W*q,p)[0]%p
    hits=[z for z in roots if tau(q,z,p)==tag]
    if hits:
        assert (q,p,roots,tag,hits)==(
            1061,55171,[5475,49340],27468,[49340])
        break
assert seen==[2131,9931,33331,36451,53611,55171]

p,h,j=55171,1061,351
assert pell(40*(W+V*j),p)==(24670,26321)
assert raw(0,p)==53402
assert raw(j,p*p)==p*54646
assert pell(40*V*h,p*p)==(1,p*39919)
assert (raw(j+h,p*p)-raw(j,p*p))//p%p==55137
assert (54646+55137*17834)%p==0
assert raw(j+h*17834,p**3)==p*p*39440
assert 20487+27532*j==9684219
assert (2*raw(j,4259**2)+53)%4259**2==4259*4017
print("lock",p,"index",9684219,"slope",55137,"e73",4259*4017)
