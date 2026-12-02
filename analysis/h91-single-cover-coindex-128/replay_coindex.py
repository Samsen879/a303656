J,N = 136817663614266234600099,14859089425478202632110960
M = 398053948983179311191600000
B = (39480499,12484830)

def mul(a,b,r):
    x,y = a
    z,t = b
    return (x*z+10*y*t)%r,(x*t+y*z)%r

def power(a,n,r):
    z = (1,0)
    while n:
        if n&1:
            z = mul(z,a,r)
        a = mul(a,a,r)
        n //= 2
    return z

D = {1}
for p,e in [(2,7),(3,2),(5,5),(7,1),(11,1),(37,1),(41,2),(199,1),
            (3797,1),(4799,1),(6367,1)]:
    D = {d*p**a for d in D for a in range(e+1)}
K = M//128
D = {m for m in D if m%2 or (m%8==4 and (4*K//11)%m==0)
                       or (m%8==0 and (M//(11*5**5))%m==0)}
prot = {3,7,11,23,31,199,4799,6367}
small = (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
X=Y=L=R=0
for m in D:
    chi = 1 if m%2 else -1
    for k in range(2 if chi==1 else 1,129,2):
        r = k*m+chi
        if m%5==0 and k%5: continue
        if r%4!=3 or r in prot or r%11 not in (1,3,4,5,9): continue
        if r%5==0 or any(r!=a and r%a==0 for a in small): continue
        c = 1 if (r%8 in (1,7))==(r%5 in (1,4)) else -1
        if c!=chi: continue
        X+=1
        if power(B,m,r)!=(1,0): continue
        Y+=1
        L+=power(B,m,r*r)==(1,0)
        _,y = mul(power((7969,2520),J,r),power(B,N%m,r),r)
        d = pow(31,2*J,r)
        z = y*y%r
        R+=(4*z*z+36*d*z+125*d*d)%r==0
assert (X,Y,L,R)==(40177,1559,0,0)

print("PASS exact bounded coindex enumeration",X,Y,L,R)
