w = 145136801226917022041956472894336429954
G, B = (7969, 504), (39480499, 2496966)

def mul(x, y, p):
    a, b = x
    c, d = y
    return (a*c + 250*b*d) % p, (a*d + b*c) % p

def power(x, n, p):
    y = (1, 0)
    while n:
        if n & 1:
            y = mul(y, x, p)
        x = mul(x, x, p)
        n //= 2
    return y

for p, ga, point, want in ((19, 11, (5, 7), 2), (41, 1, (2, 17), 19)):
    assert power(G, 162500, p) == (ga, 0)
    assert power(B, 50000, p) == (1, 0)
    a, b = mul(power(G, 7, p), power(B, 44, p), p)
    assert (a, b) == point
    d = a*a - 250*b*b
    u = a*b + w*d
    assert (11*u*u + (200*b*b+36*d)*u - 16*d*d) % p == want
    assert pow(want, (p-1)//2, p) == p-1

def Fval(j,n,p):
    a,b=mul(power(G,j,p),power(B,n,p),p)
    d=a*a-250*b*b
    u=a*b+w*d
    return (11*u*u+(200*b*b+36*d)*u-16*d*d)%p
for j in range(20):
    for n in range(20):
        s19=pow(Fval(j,n,19),9,19)
        assert (s19==1)==(j%5==0 or (j%5==4 and n%2==0))
        want=(1,40,40,1,40,0,40,40,1,1)[(j+5*n)%10]
        assert pow(Fval(j,n,41),20,41)==want
for k,u in ((234,31),(70,38)):
    assert Fval(100,37+150000*k,41**3)==41**2*u
assert power(B,2,41**2)==((-1)%41**2,1435)
assert sum(1 for j in range(10) for n in range(10)
           if (j%5==0 or (j%5==4 and n%2==0))
           and (j+5*n)%10 in (0,3,8,9))==15
print("both literal whole-grid vetoes and both actual 41-adic lifts verified")
