from math import gcd, isqrt

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert r==0 and M%24==5 and M%25==19
assert gcd(M,2*u)==1 and isqrt(C)+u<M
sq = lambda q: {j*j%q for j in range(q)}

for c,s,expected in (
    (1,-1,[0,3,5,7,10,15,20]), (1,1,[0,5,10,15,18,20,22]),
    (2,-1,[0,5,6,10,14,15,20]), (2,1,[0,5,10,11,15,19,20]),
):
    f = lambda n: M*n*n+s*2*c*u*n-c*c
    gate2 = lambda n: n%4==1 if c==2 else n%8==(1 if s==1 else 5)
    assert [n for n in range(16) if n%4==1 and f(n)%16 in sq(16)] == [
        n for n in range(16) if gate2(n)]
    assert [n for n in range(3) if f(n)%3 in sq(3)] == [1,2]
    assert [n for n in range(25) if f(n)%25 in sq(25)] == expected
    q = 300 if c==2 else 600
    assert sum(gate2(n) and n%3!=0 and n%25 in expected
               for n in range(q)) == 14

# 匹配的奇、偶支控制。独立用双同余恢复到 m^3。
def root3(p,t):
    x = next(x for x in range(p) if (x*x-t)%p==0)
    q = p
    for _ in range(2):
        x += q*(-((x*x-t)//q)*pow(2*x,-1,p)%p)
        q *= p
    assert (x*x-t)%q==0
    return x

for m,c,x,y,B in ((941,2,-4,31,31),(53,1,-5,8,8)):
    d,q = m+12*c,m**3
    assert x*x+y*y==m+36 and B*B+c*c==d
    i = root3(m,-1)
    pp,pm = (x+i*y)%q,(x-i*y)%q
    wp,wm = (c+i*B)%q,(c-i*B)%q
    hp = root3(m,(6*d+m*wp)*pow(pm,-1,q)%q)
    hm = d*pow(hp,-1,q)%q
    gp,gm = wp*pow(hp,-1,q)%q,wm*pow(hm,-1,q)%q
    assert (gp*gm-1)%q==0
    assert (pp*hm-6*hp-m*gm)%q==0
    assert (pm*hp-6*hm-m*gp)%q==0

print("literal: 14/600 twice; 14/300 twice; depth-three controls pass")

