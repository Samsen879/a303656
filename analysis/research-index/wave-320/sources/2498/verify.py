from array import array
from fractions import Fraction as F
from math import isqrt, lcm

Z, H, B = 2**33, 10**6, 2*10**6
p0 = 12927091321
spf = array("I", [0])*(B+1)
for p in range(2, isqrt(B)+1):
    if not spf[p]:
        for j in range(p*p, B+1, p):
            if not spf[j]:
                spf[j] = p

def factors(n):
    while n > 1:
        p = spf[n] or n
        yield p
        while n%p == 0:
            n //= p

def depth(a, p, fs):
    if a%p == 0:
        return 0
    k = p-1
    for q in fs:
        while k%q == 0 and pow(a,k//q,p) == 1:
            k //= q
    if k > H:
        return 0
    modulus,e = p,1
    while True:
        modulus *= p
        if pow(a,k,modulus) != 1:
            k *= p
        if k > H:
            return e
        e += 1

def logbox(x, N=36):
    t = (x-1)/(x+1)
    lo = 2*sum(t**(2*j+1)/(2*j+1) for j in range(N))
    return lo,lo+2*t**(2*N+1)/((2*N+1)*(1-t*t))

l2,u2 = logbox(F(2))
W,G = 256,10**9
grid = [int(G*logbox(F(W+j,W),12)[0]) for j in range(W)]
l2_fixed = int(G*logbox(F(2),12)[0])
paid,count = [0,0,0],[0,0,0]
for p in range(2,B+1):
    if spf[p]:
        continue
    fs = list(factors(p-1))
    a,b = depth(3,p,fs),depth(5,p,fs)
    d,n = 0,1
    while n*p <= Z:
        n *= p
        d += 1
    h = p.bit_length()-1
    lp = h*l2_fixed+grid[p*W//(1<<h)-W]
    for i,w in enumerate((min(a,d),min(b,d),max(0,min(a,b)-d))):
        paid[i] += w*lp
        count[i] += int(w>0)
assert paid == [1627629090585491,1606771779141290,0]
assert count == [122680,121200,0]

assert p0>Z and all(p0%p for p in range(2,isqrt(p0)+1) if not spf[p])
for a,k in ((3,558020),(5,725426)):
    assert k<=H and pow(a,k,p0)==1
    assert all(pow(a,k//q,p0)!=1 for q in factors(k))
    assert pow(a,k,p0*p0)!=1
assert lcm(558020,725426)==7254260
e = p0.bit_length()-1
p_lo,p_hi = logbox(F(p0,2**e))
p_lo += e*l2
p_hi += e*u2
assert F(2328,100)<p_lo<p_hi<F(233,10)

phi = array("I",[0])*(H+1)
mu = array("b",[0])*(H+1)
M = array("i",[0])*(H+1)
phi[1] = mu[1] = M[1] = 1
for n in range(2,H+1):
    p = spf[n] or n
    m = n//p
    if m%p:
        phi[n] = phi[m]*(p-1)
        mu[n] = -mu[m]
    else:
        phi[n] = phi[m]*p
    M[n] = M[n-1]+mu[n]
S = sum(phi)
assert S==303963552392

def reservoir(a):
    e = a.bit_length()-1
    l,u = logbox(F(a,2**e))
    lo,hi = S*(e*l2+l),S*(e*u2+u)
    for d in range(1,41):
        x = F(1,a**d)
        t = sum(x**j/j for j in range(1,41))
        err = x**41/(41*(1-x))
        v,w = sorted((-M[H//d]*t,-M[H//d]*(t+err)))
        lo += v
        hi += w
    x = F(1,a**41)
    tail = H*x/((1-F(1,a))*(1-x))
    return lo-tail,hi+tail

r3,r5 = reservoir(3),reservoir(5)
lo,hi = r3[0]+r5[0],r3[1]+r5[1]
assert lo//1==823148559056 and hi//1+1==823148559057
assert hi-lo<F(1,10**10)
assert 33*l2>22 and u2<F(7,10)
assert l2+logbox(F(3,2))[1]<F(1099,1000)
assert 2*u2+logbox(F(5,4))[1]<F(161,100)
psi = F(100007,100000)*Z
assert (F(2,2000*22)+F(7,10*Z)
        +F(51,50)*(F(1,2**16)+34*F(1,2**22))) < F(7,100000)
actual = lo-2**40*u2
assert actual//1==61025174270 and (actual-psi)//1==52434638382

def mass(T,r,s):
    N = r*s
    def avg(n):
        return F((n-1)*(4*n+1),6*n)
    return F(N*T,N-T)*(F(1099,1000)*avg(r)+F(161,100)*avg(s))

m4 = mass(4*10**6,4192,2863)
assert m4//1+1==36855020123
assert (actual-psi-m4)//1==15579618260
assert (actual-psi-m4-p_hi)//1==15579618237
assert ((actual-psi-m4)/1099000)//1+1==14177
assert (actual-psi-mass(5*10**6,4688,3199))//1==926985108
gamma_hi = psi+hi+(230-2**40)*l2
gamma_lo = psi+lo+(230-2**40)*u2
assert gamma_lo//1==69615710317 and gamma_hi//1+1==69615710318
assert (gamma_hi-F(sum(paid),G)-p_lo)//1+1==69612475893
print("PASS",paid,count,p0)
print("Root standard-library replay completed.")
