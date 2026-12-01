"""Independent arithmetic audit for the final energy tail and BMOR split.
Uses bit-length log bounds and a linear totient sieve, different from the
main tail verifier's atanh log-LCM and Eratosthenes totient construction.
"""
from fractions import Fraction as F
from math import lcm

log2hi=F(693148,10**6)
y=F(1,3)
v=2*sum((y**(2*j+1)/F(2*j+1) for j in range(20)),F(0))
assert v+2*y**41/(41*(1-y*y))<log2hi
for base,begin,cap in [(3,32,F(7,20)),(5,20,F(53,100))]:
    q=1; worst=(F(0),0)
    for h in range(1,100):
        q=lcm(q,base**h-1)
        if h>=begin:
            upper=q.bit_length()*log2hi/(h*h)
            assert upper<cap
            worst=max(worst,(upper,h))
    print('independent LCM',base,'finite worst bit-length bound at',worst[1])

N=40000
phi=[0]*(N+1);phi[1]=1
primes=[];composite=[False]*(N+1)
for n in range(2,N+1):
    if not composite[n]: primes.append(n);phi[n]=n-1
    for p in primes:
        if n*p>N: break
        composite[n*p]=True
        if n%p==0:
            phi[n*p]=phi[n]*p
            break
        phi[n*p]=phi[n]*(p-1)
s=1
for n in range(2,N+1):
    s+=phi[n]
    if n>=100: assert s<F(31,100)*n*n
assert F(3)/F(157,50)**2+F(25,80000)+F(1,2*40000**2)<F(61,200)
assert F(31,100)*F(11,10)+F(3,400)<F(7,20)
assert F(31,100)*F(81,50)+F(5,1600)<F(53,100)

rt2=F(707107,500000)
assert rt2*rt2>2
for D0,r3,c,u,la,cap1,cap2 in [
    ((F(5,14),F(53,98)),(F(463,1000),F(631,1000)),
     (F(28,9),F(16,7)),(F(3,2),F(4,3)),F(1000001,1000000),12,37),
    ((F(55,49),F(81,49)),(F(1091,1000),F(1459,1000)),
     (F(8,3),F(8,3)),(F(3,2),F(3,2)),F(100003,100000),28,123)]:
    for d,r,cc,uu in zip(D0,r3,c,u):
        assert r**4>d**3 and uu**3>cc
    leading=la*F(51,50)*F(22,7)*rt2*F(9,10)*sum(x*y for x,y in zip(c,r3))
    signed=la*F(51,50)*F(54,5)*sum(x*y*z for x,y,z in zip(c,D0,u))
    assert leading<cap1 and signed<cap2
assert F(1000001,1000000)*F(85,84)*F(102,50)*(F(6,5)+F(8,150))<3
assert F(100003,100000)*F(102,50)*(F(6,5)+F(8,50))<3
assert F(5,4)*112+28==168
assert F(5,4)*4800+16+3==6019
assert F(8,3)*101*13*F(28,5)+F(208,3)<20000

# BMOR Thm 1.2 gives |E_theta(t)|<t/(840 log t) for t>=8e9.
# After partial summation and doubling, x(L)=1/(420L)+1/(280L^2).
x=F(1,420*32)+F(1,280*32**2)
assert x==F(67,860160)
c5=F(197074944,327511835)
assert c5/(1-x)<F(301,500)
print('PASS: independent energy coefficients 12,168,6019,10,37 and BMOR Csp^2<.602 log Z.')
