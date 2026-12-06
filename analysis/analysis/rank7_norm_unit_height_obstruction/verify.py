from math import gcd, isqrt, prod

def unit_prefix(C,Pmax):
    s = isqrt(C)
    assert s*s<C
    u,Q,a = 0,1,s
    p0,p1,q0,q1 = 0,1,1,0
    count = 0
    while True:
        p0,p1 = p1,a*p1+p0
        q0,q1 = q1,a*q1+q0
        if p1>Pmax:
            return count,p1,None
        count += 1
        u = a*Q-u
        Q,r = divmod(C-u*u,Q)
        assert r==0 and Q>0
        norm = p1*p1-C*q1*q1
        assert norm==(Q if count%2==0 else -Q)
        if norm==1:
            return count,p1,(p1,q1)
        a = (s+u)//Q

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and C%8==1
B,H = 2**212,2**1024
Pmax = 2*C*(H//B)**2-1
assert B*(H//B)==H and Pmax.bit_length()==2457
count,next_p,unit = unit_prefix(C,Pmax)
assert count==1198 and next_p.bit_length()==2459 and unit is None

assert 32**2-41*5**2==-1 and 2049**2-41*320**2==1
assert (2049,320)==(32**2+41*5**2,2*32*5)
assert 2049+1==2*41*5**2
assert all(isqrt(41*z*z-1)**2!=41*z*z-1 for z in range(1,5))
assert unit_prefix(41,2049)[2]==(2049,320)

c = 2370
m = 7**10
M = 89*m*m
N = M-c*c
factors = {2:2,17:1,31:1,59:1,27031:1,11941:1,176899:1}
assert N==7101511700481851189 and gcd(M,c)==1
assert prod(p**e for p,e in factors.items())==N-1
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in factors)
assert pow(2,N-1,N)==1
assert all(gcd(pow(2,(N-1)//p,N)-1,N)==1 for p in factors)
assert M==(5*m)**2+(8*m)**2 and M%8==1 and N%8==5
assert m**4>4096**4*M

m = 7**147
M = 73*m*m
assert M.bit_length()==832 and M%8==1 and gcd(M,c)==1
assert M==(3*m)**2+(8*m)**2 and m>2**412>B
assert pow(6,3,7)==6
print("literal unit range exhausted; sharp and large-denominator controls passed")
