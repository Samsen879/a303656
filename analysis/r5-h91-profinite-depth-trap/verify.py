from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
p,q,d,L = 10079,161263,5039,811*1621

def mul(a,b,m):
    x,z=a
    y,w=b
    return (x*y+250*z*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g,m)
        g=mul(g,g,m)
        n//=2
    return a

def W(t,m):
    z=pell(E+S*t,m)[1]
    return (100*z**4+36*z*z+5)%m

def crt(rows):
    t,M=0,1
    for a,m in rows:
        assert gcd(M,m)==1
        t+=M*((a-t)*pow(M,-1,m)%m)
        M*=m
    return t,M

x,z=pell(E+S*3013,q)
a,b=pell(S*p,q*q)
assert a==1 and b%q==0 and b!=0
s=(b//q)*(400*z**3+72*z)*x%q
assert s==143514 and W(3013,q*q)==99101*q
assert pell(S*d,p)==(1,0)

u=3013
digits=[]
for k in range(1,7):
    Q=q**k
    c,e=divmod(W(u,Q*q),Q)
    assert e==0
    step=p*q**(k-1)
    digit=-c*pow(s,-1,q)%q
    digits.append(digit)
    if k%2==0:
        hit=u+step*((1-c)*pow(s,-1,q)%q)
        t,M=crt([(43494,L),(0,d),(hit,p*Q)])
        assert pell(S*M,Q*q)==(1,0)
        assert W(t,p)!=0 and W(t,Q*q)==Q
        assert W(t,1621**2)==1224*1621
        print(k,t)
    u+=step*digit
    assert W(u,Q*q)==0
assert digits==[130268,112304,30385,61106,34230,16480]

r=4259
z=pell(E,r*r)[1]
assert pell(S,r*r)==(1,0)
assert (2*(500*z**4+180*z*z)+73)%(r*r)==4017*r

# Squarefreeness over the residue field (all roots, not just residue-field roots).
def remainder(f,g):
    while len(f)>=len(g):
        a=f[-1]*pow(g[-1],-1,q)%q
        offset=len(f)-len(g)
        for i,x in enumerate(g):
            f[i+offset]=(f[i+offset]-a*x)%q
        while f and not f[-1]: f.pop()
    return f
f,g=[1,356,49286,356,1],[356,98572,1068,4]
while g: f,g=g,remainder(f[:],g)
assert len(f)==1 and 10000%q
print("PASS fixed-prime simple-root hypothesis")
