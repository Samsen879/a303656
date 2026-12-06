from math import gcd, isqrt, lcm
from collections import Counter
from fractions import Fraction as Q

w = 145136801226917022041956472894336429954
gamma, beta = (7969,504), (39480499,2496966)
N0 = 35_100_037
p_big = 9_438_893_953

def mul(x,y,m,D=250):
    a,b = x
    c,d = y
    return (a*c+D*b*d)%m, (a*d+b*c)%m

def power(x,n,m,D=250):
    y = (1,0)
    while n:
        if n&1:
            y = mul(y,x,m,D)
        x = mul(x,x,m,D)
        n //= 2
    return y

def orbit(n,m):
    return mul(power(gamma,100,m),power(beta,n,m),m)

def F(a,b):
    d = a*a-250*b*b
    u = a*b+w*d
    return 11*u*u+(200*b*b+36*d)*u-16*d*d

def value(n,m):
    return F(*orbit(n,m))%m

def jac(a,q):
    a %= q
    sign = 1
    while a:
        while a%2==0:
            a //= 2
            if q%8 in (3,5):
                sign = -sign
        a,q = q,a
        if a%4==q%4==3:
            sign = -sign
        a %= q
    return sign if q==1 else 0

assert all(p_big%d for d in range(2,isqrt(p_big)+1))
L = lcm(600000*41**2,43-jac(250,43),p_big-jac(250,p_big))
assert L == 4_760_034_221_002_200_000
for m in (128,3,3125,7,13,59,103,41**3,43,p_big):
    assert power(beta,L,m)==(1,0)
assert power(beta,L,19)[1] == 0
# At 31 the norm of gamma is zero and its reduction is on a fixed directed line.
assert power(beta,L,31)==(1,0)
assert orbit(N0,4)[1]==2
assert value(N0,128)==16
assert value(N0,3125)==3100
assert value(N0,41**3)==41**2*31 and jac(31,41)==1
assert all(jac(value(N0,p),p)==1 for p in (3,7,13,19,31,43,59,103,p_big))

C1 = (11*w*w+36*w-16)//4
C2 = F(5,1)
assert (11*w*w+36*w-16)==4*C1
assert (C1%4,C2%4,gcd(C1,C2),gcd(C1,5)) == (1,3,1,1)
assert F(0,1) != 0
mod = C1*C2
assert mod.bit_length()<=529
assert power((3,1),10,10*mod,10)==(beta[0],5*beta[1])
assert gamma[0]**2-250*gamma[1]**2 == 31**2
assert beta[0]**2-250*beta[1]**2 == 1


A,B = C1,C2

def primitive_word(t):
    n = N0+L*t
    x,y = mul(power((gamma[0],5*gamma[1]),10,mod,10),
              power((3,1),n,mod,10),mod,10)
    S4 = x**4+100*x*x*y*y+500*y**4
    T4 = x**4+20*x*x*y*y+20*y**4
    a,b5 = power((x,y),10,mod,10)
    return tuple(jac(z,A) for z in (x,S4,y,T4))+(jac(a-b5,B),)
K = F(0,1)//(16*5**5*41)

def index(t):
    return N0+L*t

def half_coords(t,m):
    return mul(power((gamma[0],5*gamma[1]),10,m,10),
               power((3,1),index(t),m,10),m,10)

def decic(t,m):
    x,y = half_coords(t,m)
    P,Q0 = x*x+10*y*y,2*x*y
    return P**4+100*P*P*Q0*Q0+500*Q0**4

assert F(0,1)==16*5**5*41*K and K.bit_length()==252
assert K%4==3 and gcd(K,5*41)==1 and jac(41,K)==1
assert power((3,1),L,41**2,10)==(1,0)
assert decic(18,41**2)%41**2==41*35 and jac(35,41)==-1
assert jac(decic(18,K),K)==1
C=F(0,1)//16
padded=4*41*C
residue=decic(18,padded)%padded
d,r=divmod(residue,41)
assert r==0 and d%4==1 and gcd(d,C)==1
assert jac(d,C)==-1 and jac(d,K)==1
assert value(index(18),41**3)==31*41**2 and jac(31,41)==1
assert primitive_word(18)==(1,)*5

orders = {79:(13,(13,)),677:(169,(13,)),5303:(221,(13,17)),
          6301:(3151,(23,137)),15552907:(2592151,(19,136429))}
for p,(o,qs) in orders.items():
    assert all(p%d for d in range(2,isqrt(p)+1))
    step=power(beta,L,p)
    assert power(step,o,p)[1]==0
    for q in qs:
        assert all(q%d for d in range(2,isqrt(q)+1))
        assert o%q==0 and power(step,o//q,p)[1]!=0
    reduced=o
    for q in qs:
        while reduced%q==0:
            reduced//=q
    assert reduced==1
assert A%79==0 and B%(677*5303*6301)==0 and K%15552907==0

def word(p,o):
    pair,step = orbit(N0,p),power(beta,L,p)
    for _ in range(o):
        symbol=pow(F(*pair)%p,(p-1)//2,p)
        yield -1 if symbol==p-1 else symbol
        pair=mul(pair,step,p)

words={p:list(word(p,orders[p][0])) for p in orders if p!=15552907}
assert [Counter(words[p]) for p in (79,677,5303,6301)] == [
    {1:9,-1:3,0:1},{1:86,-1:83},{1:107,-1:114},{1:1495,-1:1655,0:1}]
assert [i for i,c in enumerate(words[79]) if c==0]==[2]
assert [i for i,c in enumerate(words[6301]) if c==0]==[992]
counts=Counter()
bad19,bad136429=[0]*19,[0]*136429
for i,c in enumerate(word(15552907,2592151)):
    counts[c]+=1
    if c==-1:
        bad19[i%19]+=1
        bad136429[i%136429]+=1
assert counts=={1:1296801,-1:1295350}
assert (min(bad19),max(bad19),bad19[6])==(67837,68505,67837)
assert (min(bad136429),max(bad136429),bad136429[251])==(1,19,1)
assert bad136429.count(1)==12 and bad136429.count(19)==3

W=Counter(words[79][t%13] for t in range(2873)
          if words[677][t%169]==words[5303][t%221]==1)
assert W=={1:502,-1:147,0:56}
assert lcm(13,169,221)==2873
assert gcd(2873,3151)==gcd(2873*3151,2592151)==1
C0 = 2873*3151*2592151
assert C0==23466284192273 and gcd(C0,79*6301)==1

assert orbit(index(2),79)[1]==0 and (22*w+36)%79==74
a,b=orbit(index(992),6301)
assert (a-5*b)%6301==0
assert sum(i*c*5**(i-1) for i,c in enumerate(
    (687500*w*w+2200000*w-1000000,-5500*w-8800,
     8011-17800*w-5500*w*w,22*w+36,11*w*w+36*w-16)) if i)%6301==4782
zeros=[(79,2,13,43,33,1588,561,62,29),
       (6301,992,3151,431,3087,21213524,1359073,5601,2514)]
for p,r,o,k,slope,t_plus,t_minus,q_plus,q_minus in zeros:
    a,b=power(beta,L*o,p*p)
    assert a%p==1 and b%p==0 and b%(p*p)!=0
    assert ((value(index(r+o),p*p)-value(index(r),p*p))//p)%p==slope
    assert value(index(r+o*k),p*p)==0
    assert t_plus==r+o*(k+p) and t_minus==r+o*k
    assert value(index(t_plus),p**3)==p*p*q_plus and jac(q_plus,p)==1
    assert value(index(t_minus),p**3)==p*p*q_minus and jac(q_minus,p)==-1

def combine(a,b):
    return (502+56*a)/2873 * (1495+b)/3151 * Q(1296801,2592151)
finite=combine(Q(80,2*79**2),Q(6302,2*6301**2))
true=combine(Q(1,160),Q(1,12604))
assert finite==Q(10492379098111688932044,252807312448956215788591)
assert true==Q(14441437592834571,347963583481657520)
assert C0*79**2*6301**2==5814568186325992963137593

def five(t):
    return tuple(jac(value(index(t),p),p) for p in orders)

assert five(18)[-2:]==(-1,-1)
for t in (44,125,253):
    assert primitive_word(t)==(1,)*5
    assert value(index(t),41**3)==31*41**2
assert (jac(decic(44,K),K),five(44))==(-1,(1,1,-1,-1,-1))
assert (jac(decic(125,K),K),five(125))==(1,(1,)*5)
assert (jac(decic(253,K),K),five(253))==(-1,(1,)*5)
print('PASS t=18 increment; five prime clocks, true simple-root lifts, exact densities and intersection controls')

# The companion denominator P uses the same K clock, with no new period.
assert gcd(K,31)==1 and jac(32,41)==1
assert power((3,1),L,41**2,10)==(1,0)
x,y = half_coords(18,41**2)
assert (x*x+10*y*y)%41==32

def pair(t):
    x,y = half_coords(t,K)
    P,Q0 = x*x+10*y*y,2*x*y
    norm=31**40
    assert (P*P-10*Q0*Q0-norm)%K==0
    z=P*pow(31,-20,K)%K
    polynomial=16*z**4-20*z*z+5
    assert (decic(t,K)-31**80*polynomial)%K==0
    return jac(z,K),jac(polynomial,K)

assert pair(18)==(-1,1)
assert pair(44)==(-1,-1)
assert pair(125)==(1,1)
assert pair(253)==(1,-1)
C = F(0,1)//16
x,y = half_coords(253,4*C)
P=(x*x+10*y*y)%(4*C)
assert P%4==C%4==3 and gcd(P,C)==1
assert jac(P,C)==1  # reciprocity gives Jacobi(C,P) = -1
assert A%79==0 and B%(677*5303*6301)==0 and K%15552907==0
print('PASS companion P veto at t=253 on existing K clock; scalar compression')
