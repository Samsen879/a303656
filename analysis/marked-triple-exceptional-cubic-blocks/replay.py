from math import prod

def vp(x,e):
    l,h = 0,e
    while l<h:
        j = (l+h+1)//2
        if x%5**j:
            h = j-1
        else:
            l = j
    return l

def lift(f,df,r,e):
    j = 1
    assert f(r)%5 == 0
    while j<e:
        j = min(2*j,e)
        m = 5**j
        r = (r-f(r)*pow(df(r),-1,m))%m
    return r

def quad(a,b,c,e):  # a is a unit
    D = b*b-4*a*c
    j = vp(D,e)
    if j==e:
        m = 5**((e+1)//2)
        return [(-b*pow(2*a,-1,m)%m,m)]
    if j%2:
        return []
    D //= 5**j
    m = 5**(e-j//2)
    return [((5**(j//2)*lift(lambda x:x*x-D,lambda x:2*x,r,e-j)-b)
             *pow(2*a,-1,m)%m,m)
            for r in range(1,5) if (r*r-D)%5==0]

def roots(A,B,C,D,e):
    v = min(vp(a,e) for a in (A,B,C,D))
    if v==e:
        return [(0,1)]
    A,B,C,D = (a//5**v for a in (A,B,C,D))
    e -= v
    m = 5**e
    f = lambda x: ((A*x+B)*x+C)*x+D
    df = lambda x: (3*A*x+2*B)*x+C
    if A%5==0:
        if B%5:
            # Reverse polynomial root. The factor 1-h*x is a unit.
            h = lift(lambda x:((D*x+C)*x+B)*x+A,
                     lambda x:(3*D*x+2*C)*x+B,0,e)
            return quad(B+h*C+h*h*D,C+h*D,D,e)
        if C%5:
            return [(lift(f,df,-D*pow(C,-1,5)%5,e),m)]
        return []
    rr = [r for r in range(5) if f(r)%5==0]
    if not rr:
        return []
    for r in rr:
        if df(r)%5:
            x = lift(f,df,r,e)
            return [(x,m)]+quad(A,B+A*x,C+B*x+A*x*x,e)
    assert len(rr)==1
    h = B*pow(3*A,-1,m)%m
    b = C*pow(A,-1,m)%m
    c = D*pow(A,-1,m)%m
    P,Q = (b-3*h*h)%m,(c-b*h+2*h**3)%m
    j = min(vp(P,e)//2,vp(Q,e)//3,e//3)
    P //= 5**(2*j)
    Q //= 5**(3*j)
    n = e-3*j
    if not n:
        ans = [(0,1)]
    elif n<=2:
        ans = []
        for z in range(5):
            t = z**3+P*z+Q
            if t%5:
                continue
            if n==1:
                ans.append((z,5))
            elif (3*z*z+P)%5:
                ans.append((lift(lambda x:x**3+P*x+Q,
                                 lambda x:3*x*x+P,z,2),25))
            elif t%25==0:
                ans.append((z,5))
    elif P%5 or Q%5:
        ans = roots(1,0,P,Q,n)
    elif P%25 and Q%25==0:
        ans = [(5*r,5*M) for r,M in roots(5,0,P//5,Q//25,n-2)]
    else:
        ans = []
    return [((5**j*r-h)%(5**j*M),5**j*M) for r,M in ans]

for A,B,C,D,e in ((1,0,0,0,7),(1,0,5,25,7),
                   (1,0,25,25,6),(1,0,625,15625,8),(5,1,2,3,6)):
    rr = roots(A,B,C,D,e)
    assert len(rr)<=3
    for x in range(5**e):
        assert any(x%m==r for r,m in rr) == (
            (((A*x+B)*x+C)*x+D)%5**e==0)

P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
jn,wn = (13*nu+39)//40,41*nu//125
assert 4*jn>=nu+1 and 2*jn<=nu and jn<wn
assert 3*(wn-jn+1)<nu-3*wn-4

j,e = 3,11
Q,m = 5**j,5**e
M = 625*G*m
H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
           for a,b in ((C,C),(K+U,U),(K,U+W))]
d,T = (H-h1)%M,(h1-h2)%M
assert d%(625*G)==T%G==0
d,T = d//(625*G),T//G

def F(s,z):
    A = 1+s*s
    return d+(T-A)*z+625*A*z*z  # D(k,s)/625 with k=625*z

def jet(s):
    A = [1+s*s,2*s,1]
    df = lambda z:T+A[0]*(1250*z-1)
    z = lift(lambda z:F(s,z),df,-3*pow(3-s*s,-1,5)%5,e)
    f = [z]+[0]*3
    for i in range(1,4):
        r = [625*sum(f[k]*f[l-k] for k in range(l+1))-f[l]
             for l in range(i+1)]
        f[i] = -pow(df(z),-1,m)*sum(
            A[k]*r[i-k] for k in range(min(i,2)+1))%m
    return f

for s,unit in ((82,2),(43,3)):
    z,a,c,h = jet(s)
    assert c%Q==0 and h%5==unit
    v = (a+Q//2)%Q-Q//2
    assert abs(v)==17 and 2*abs(v)<Q
    for mode in (0,1,2):
        y0=(a+Q*c+bool(mode)*Q*Q*h+(mode==2)*5**(e-j-1))%(m//Q)
        pts = [(t,y) for t in (1,2)
               for y in range(min(y0,y0+v),max(y0,y0+v)+1)
               if (y-a*t)%Q==0]
        assert pts==[(1,y0),(2,y0+v)]
        f = (-Q*Q*h,-Q*c,v-a,y0-v)
        high,low = roots(*f,e-j),roots(*f,e-j-1)
        hits,one_short = [],[]
        for t,y in pts:
            x = F(s+Q*t,z+Q*y)
            H0,L0 = x%m==0,x%(m//5)==0
            assert H0==any(t%M==r for r,M in high)
            assert L0==any(t%M==r for r,M in low)
            if H0:
                hits.append(t)
            if L0 and not H0:
                one_short.append(t)
        assert (1 in hits)==(mode==1)
        assert (1 in one_short)==(mode==2)
        print(s,h%5,mode,hits,one_short)
