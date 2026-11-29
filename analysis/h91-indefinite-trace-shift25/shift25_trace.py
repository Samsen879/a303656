from math import isqrt, prod

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
k = 1316534
m = R+M*k
assert m == 260160328759215107190773061746803674268964700044176567161363853950042864186809678246564809640852486281250

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w = a
    u,v = b
    return (y*u+5*w*v)%q,(y*v+w*u)%q

def power(n,q):
    a,b = (1,0),(9,4)
    while n:
        if n&1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        n //= 2
    return a

def t(z):
    return 500*z**4+180*z*z

def tm(q):
    return t(power(m,q)[1]*pow(5,-1,q)%q)%q

# The original negatives and two extra controls at this literal exponent.
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = {24,27,28,30,31,38,39,43,44}
odd = [(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(odd)==len(set(odd))==len(ps)==40
assert R%4==2 and M%4==0 and 9**2-5*4**2==1
assert power(R,100)==power(M,100)==power(m,100)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert power(m//2,25)==(24,0)
assert all((o//(o&-o))%4==3 and 4*(o&-o)<=64 for o in dyadic)
for (c,o),p in zip(odd,ps):
    q = p*p
    assert prime(p) and p%4==3 and power(M,q)==(1,0)
    v = (c*tm(q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

bad = dyadic|{o for c,o in odd if c==1}|{7,14,19,23,35}
assert tm(64)==0 and all(o%4==3 for o in (7,19,23,35))
assert 14%8==6
for p,L in [(3,[3,6,12,15,21,33]),(7,[13,20]),(11,[11,22])]:
    q = p*p
    assert power(M,q)==(1,0)
    for o in L:
        v = (tm(q)+o)%q
        assert v and v%p==0
        bad.add(o)
assert set(range(45))-bad-{0,4,5,16,17,18,26,29}=={2,9,10,25}

assert 0<=k<823*2131 and (k%823,k%2131)==(557,1707)
for o,p,u in [(2,823,293),(10,2131,655)]:
    assert (tm(p**3)+o)%p**3==u*p*p and 0<u<p
for o,p,u in [(2,523,174),(2,181603,168806),(9,3079,2038),(10,4583,2851)]:
    assert prime(p) and p%4==3 and 0<u<p
    assert (tm(p*p)+o)%(p*p)==u*p
    print("valuation-one veto",o,p,u)

# Short targeted prime set, from exact small-exponent packets.
packets = [
    (1,[(3,1),(5,2),(23,1)]),
    (2,[(37,1),(2910329,1)]),
    (3,[(3,1),(23,1),(2707,1),(59672611,1)]),
    (4,[(5,1),(54877,1),(23059,1),(182647039,1)]),
]
P = set()
for r,fs in packets:
    y,w = 1,0
    for _ in range(r):
        y,w = 9*y+20*w,4*y+9*w
    assert all(prime(p) for p,e in fs)
    assert prod(p**e for p,e in fs)==(2*w*w+9)**2+44
    P.update(p for p,e in fs if p%4==3)
P.update((11,859,983))
for p in sorted(P):
    assert prime(p) and p%4==3 and (tm(p)+25)%p
print("+25 targeted inert primes with no collision:",sorted(P))

def norm(a):
    return a[0]**2+a[1]**2

def divg(a,b):
    x,y = a
    u,v = b
    n = norm(b)
    r = (2*(x*u+y*v)+n)//(2*n)
    s = (2*(y*u-x*v)+n)//(2*n)
    return (r,s),(x-r*u+s*v,y-r*v-s*u)

def recover(z,s,J):
    X = 50*z*z+9
    assert s>0 and s*(11*s-X)==J*J+1
    g,r = (s,0),(J,1)
    while r!=(0,0):
        g,r = r,divg(g,r)[1]
    assert norm(g)==s
    (a,b),rem = divg((J,1),g)
    assert rem==(0,0)
    c,d = g[0],-g[1]
    assert abs(a*d-b*c)==1
    A,B,C = 11*c*c-a*a,2*(11*c*d-a*b),11*d*d-b*b
    assert A+C==X and B*B-4*A*C==44
    G = (A-C,B)
    assert norm(G)==X*X+44==5*(t(z)+25)
    for pi in ((2,1),(2,-1)):
        ab,rem = divg(G,pi)
        if rem==(0,0):
            assert norm(ab)==t(z)+25
            return ab
    raise AssertionError("no Gaussian prime above 5")

def solve(z):
    assert z!=0 and z%2==0
    X=50*z*z+9
    for s in range(X//11+1,X//2+1):
        if s%8 not in (1,2) or (z%5==0 and s%5!=2):
            continue
        j2=s*(11*s-X)-1
        if j2<0:
            continue
        J=isqrt(j2)
        if J*J==j2:
            return s,J,recover(z,s,J)
    return None

s,J,xy=solve(60)
assert (s,J)==(16442,3745) and norm(xy)==t(60)+25==6480648025
assert 670**2<1+125*60**2<671**2
assert solve(24) is None and (t(24)+25)%121==33
w=power(5,10**7)[1]
assert w==416020 and (t(w//5)+25)%23**2==299
print("small positive +25:",s,J,xy)
print("literal e73:",(2*tm(4259**2)+73)%4259**2)
