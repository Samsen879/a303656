from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod

X,Z,T,J,M = 2**60,2**36,2**64,432,343

def crt(x,m,b,d):
    return x + m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7 != 0 or z%49 == 0 and z%343 != 0

def factors(x):
    out = set()
    for d in range(2,isqrt(x)+1):
        if d*d>x:
            break
        if x%d==0:
            out.add(d)
            while x%d==0:
                x//=d
    if x>1:
        out.add(x)
    return out

def replay(B,s,t,H,cases):
    h = (t-s)//4
    def w(n):
        return (F(8,7)-F(H[n%7],9))**-2
    def roots(ps):
        records = []
        for read in product((s,t),repeat=len(ps)):
            j,d = B,J
            for p,b in zip(ps,read):
                j = crt(j,d,b,p)
                d *= p
            for n in range(j+d*((X-j)//d+1),2*X+1,d):
                if local(n-s) and local(n-t):
                    records.append((n,read))
        return sorted(records)

    P = 0
    for b in range(M):
        if local(b-s) and local(b-t):
            j = crt(B,J,b,M)
            P += w(b)*((2*X-j)//(J*M)-(X-j)//(J*M))

    signatures = []
    for cancel,ps,n_expected in cases:
        K = prod(ps)
        assert Z**5==X**3 and T**15==X**16
        assert prod(ps[1:])<=T<K and K*ps[0]>Z*Z
        assert all(p%4==3 and p**5>X and h%p and factors(p)=={p}
                   for p in ps)
        assert h%11
        assert all(11<=Z//(p*q)<19 for p,q in combinations(ps,2))

        (n,read), = roots(ps)
        assert n==n_expected and read.count(s)==2
        za,zb = (n-s)//4,(n-t)//4
        a,b = [prod(p for p,d in zip(ps,read) if d==side)
               for side in (s,t)]
        assert za%a==zb%b==0
        free = factors(za//a)|factors(zb//b)
        assert not {p for p in free if p>4096 and p%4==3 and h%p}-set(ps)
        signatures.append((read,n%M))

        aux = roots((*ps,11))
        assert len(aux)==cancel
        if aux:
            assert aux[0][0]==n

        # 原硬权去掉共同分母 V_h(Z)^2。
        # 三种筛分割中 alpha_1=11/9，alpha_11=-11/9。
        A,V = prod(F(p,p-2) for p in ps),F(11,9)
        W1 = 6*A*V**2
        W11 = -W1
        hit = w(n)*(W1+cancel*W11)
        ground = P*(16*W1+F(32,11)*W11)/K
        assert ground==96*P*A*V/K
        assert (hit-ground>0)==(not cancel)
        print(B,n,n%M,cancel,
              *[v*10**6//1 for v in (hit,ground,hit-ground)])
    assert signatures[0]==signatures[1]

replay(220,152,177272,[0,2,2,1,2,1,1],[
    (0,(65543,66931,67187,67391),1784247134595732940),
    (1,(65539,65951,66523,66923),1260317323395299596)])
replay(4,176,16976,[0,9,0,0,0,0,0],[
    (0,(65647,65843,66107,66271),2252611851187942804),
    (1,(65543,66103,66643,67139),1889990390385321700)])

upper = 0
for i in range(1400,1800):
    l,r = F(i,3000),F(i+1,3000)
    x = (r-F(2,5))/r
    log_upper = 2*(x+x**3/3+x**5/(5*(1-x*x)))
    D = F(44,5) if i<1600 else F(48,5) if i<1700 else F(154,15)
    upper += D*(F(3,5)-l)*log_upper/l/3000
upper /= F(3,5)**2
assert upper<F(191,1000)
print(-(-upper*10**9//1))
