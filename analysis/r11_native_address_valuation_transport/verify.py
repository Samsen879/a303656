from math import gcd, isqrt, prod

def crt(rows):
    x, step = 0, 1
    for r, m in rows:
        x += step*((r-x)*pow(step,-1,m)%m)
        step *= m
    return x

def norm(u, p):
    if not u:
        return 0, 0
    assert u%p
    for y in range(p):
        r = (u-y*y)%p
        x = pow(r,(p+1)//4,p)
        if x*x%p == r:
            if not x:
                x,y = y,x
            return x+p*((u-x*x-y*y)//p*pow(2*x,-1,p)%p),y
    raise AssertionError("missing unit norm")

panel = (6247,43,23,7,607,263,227,139,310547,19,7,211,31,32911,
         79,83,4259,7,331,47,307,1459,991,2683,7,23,71,479,
         19,16703,2879,7,11,4099,19571,3167)
c,d,a = 108254,202023,16393864666
M,Q,S = 9*2**32,27*2**62,9*2**31
L,U = 3**c+5**d,3**(c+1)+5**(d+1)
D,X,J = U-L,5**(2*d+2),len(panel)
assert U<X and a == -D%M and gcd(a,3)==1 and a%16==10
assert a+J*M == 186381**2+1171847**2
assert (-D%Q-a)//M == 1146080131 and Q//M == 3221225472
assert all(3**(4*cc)<=X<=3**(8*cc) and 5**(2*dd)<=X<=5**(3*dd)
           for cc,dd in ((c,d),(c+1,d+1)))

rows = {}
for i,p in enumerate(panel):
    assert p>3 and p%4==3 and all(p%k for k in range(2,isqrt(p)+1))
    assert (a+M*i)%p==0 and (a+M*i)%(p*p)!=0
    rows.setdefault(p,[]).append(i)

xr,yr,br = [],[],[]
for p,indices in rows.items():
    pp = p*p
    root = -Q*indices[0]%p
    forbidden = {-Q*i%pp for i in indices}
    assert all(r%p==root for r in forbidden)
    r = (-D%pp if (D+root)%p==0 else
         next(root+p*k for k in range(p) if root+p*k not in forbidden))
    assert r not in forbidden
    x,y = norm((D+r)*pow(S*S,-1,pp)%pp,p)
    xr.append((x,pp))
    yr.append((y,pp))
    br.append(((D+(Q//M)*a)*pow(Q,-1,pp)%pp,pp))

O = prod(rows)**2
assert J==36 and len(rows)==30 and S*S==3*Q
x = isqrt(X-L)//S+1
x += (crt(xr)-x)%O
good = L+S*S*(x*x+crt(yr)**2)
bad = X+1+(L+Q*crt(br)-X-1)%(Q*O)
for n in (good,bad):
    assert (n-L)%Q==0 and X<n and n+(J-1)*Q<2*X
    for i,p in enumerate(panel):
        w = n+Q*i-U
        assert w>0 and w%p==0 and w%(p*p)!=0
        if n==bad:
            assert (w-(Q//M)*(a+M*i))%(p*p)==0
assert (good-L)%121==0 and (bad-L)%121==44 and (bad-L)%5041==781

c,d,h = 164182,336793,9
M,Q = 9*2**h,27*2**(2*h-2)
Dmod = lambda m: (2*pow(3,c,m)+4*pow(5,d,m))%m
assert -Dmod(M)%M == 826 == 2*7*59
assert 826+M == 2*11*13*19
assert all(Dmod(p*p)==Q%(p*p) for p in (11,19))
assert (-(2*3**4+4*5**3))%(9*2**6) == 490 == 7**2+21**2
print("PASS: 36/30, index offset 1146080131, scalar and flexible obstructions")
