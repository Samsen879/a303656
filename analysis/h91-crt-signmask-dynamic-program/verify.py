from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
p = 67763063787851521
M = p*p
Q = (29,137,293,1187,9)
N = prod(Q)
r = N//9
ps = (2,3,5,11,43,*Q[:-1])
assert rem == d%r == 0 and p-1 == 256*81*5*11*43*r
assert all(all(q%i for i in range(2,isqrt(q)+1)) for q in ps)
assert pow(14,p-1,p) == 1
assert all(gcd(p,pow(14,(p-1)//q,p)-1) == 1 for q in ps)

def lift(z,f,df):
    assert f(z)%p == 0
    z = (z-p*(f(z)//p)*pow(df(z),-1,p))%M
    assert f(z)%M == 0
    return z

def tr(z):
    return (z+pow(z,-1,M))%M

L = pow(3+lift(3660932877745962,lambda z:z*z-10,lambda z:2*z),2,M)
F = lambda z: (((z+356)*z+49286)*z+356)*z+1
DF = lambda z: ((4*z+1068)*z+98572)*z+356
U,V = [lift(z,F,DF) for z in (25041164466548384,51647144227538272)]
assert (tr(U)+tr(V)+356)%M == (tr(U)*tr(V)-49284)%M == 0
assert (tr(U)-tr(V))%p and gcd(M,tr(pow(L,15*g*d,M))-1) == p
H = -pow(L,576*55,M)%M
omega = pow(L,30*E*r,p)
assert omega != 1 and pow(omega,3,p) == 1
x,y = [z if pow(z,3*r,p)==omega else pow(z,-1,M)
       for z in (pow(U,2365,M),pow(V,473,M))]
assert all(pow(z,3*r,p)==omega and pow(z,N,p)==1
           and all(pow(z,N//q,p)!=1 for q in (3,*Q[:-1]))
           for z in (H,x,y))
a,b = 6815261554,2489825329
assert (pow(H,a,p),pow(H,b,p)) == (x%p,y%p)
assert (a%9,b%9) == (7,7)
signs = ((1,1),(1,-1),(-1,1),(-1,-1))

for c, expected, final in ((3702644308,(1,8,8,8,8),0),
                            (11421517762,(8,8,8,8,8),8)):
    words = [pow(H,-c,M)*pow(x,e,M)*pow(y,f,M)%M for e,f in signs]
    mask = 15
    for q, want in zip(Q,expected):
        R = 3 if q==9 else 1
        vals = [pow(z,N//q,M) for z in words]
        digit = sum(1<<i for i,(e,f) in enumerate(signs)
                    if q//gcd(q,e*a+f*b-c)==R)
        assert digit == want
        assert [gcd(M,z*z+z+1 if R==3 else z-1) for z in vals] == [
            p if digit&(1<<i) else 1 for i in range(4)]
        mask &= digit
    assert mask == final
    assert [gcd(M,z*z+z+1) for z in words] == [
        p if final&(1<<i) else 1 for i in range(4)]
assert (11421517762-3702644308)%(N//29) == 0
print("PASS two native sign controls and all five exact projected gcds")
