from itertools import combinations
from math import gcd, isqrt, lcm


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prime(p):
    return p > 1 and all(p%i for i in range(2,isqrt(p)+1))


def vp(n,p):
    check(n != 0,"finite valuation required")
    d = 0
    while n%p==0:
        n //= p
        d += 1
    return d


def mul(a,b,m):
    x,y = a
    u,v = b
    c,d = x*u+15*y*v,x*v+y*u
    return (c,d) if m is None else (c%m,d%m)


def lam(n,m=None):
    b,a = (1,0),(4,1)
    while n:
        if n&1:
            b = mul(b,a,m)
        a = mul(a,a,m)
        n >>= 1
    return b


def res(s,j,m):
    x,y = lam(j,m)
    return (70*(x+3*y)**2+4-s)%m


def order(m,n,qs,scalar=False):
    step = 2 if scalar else 1
    check(lam(step*n,m)==(1,0),"order exponent")
    left = n
    for q in qs:
        check(prime(q) and left%q==0 and lam(step*(n//q),m)!=(1,0),"exact order")
        while left%q==0:
            left //= q
    check(left==1,"all order factors")


def crt(rows):
    x,H = 0,1
    for a,h in rows:
        g = gcd(H,h)
        check((a-x)%g==0,"CRT compatibility")
        q = h//g
        t = (a-x)//g*pow(H//g,-1,q)%q if q!=1 else 0
        x,H = x+H*t,H*q
    return x,H


def edge_set(rows,ell=None):
    es = []
    for i,c in combinations(range(len(rows)),2):
        b,m = rows[i]
        a,n = rows[c]
        g = gcd(m,n)
        if ell is not None:
            g = ell**vp(g,ell)
        allowed = [t for t in (1,-1) if (b-t*a)%g==0]
        if not allowed:
            return None
        if len(allowed)==1:
            es.append((i,c,allowed[0]))
    return es


def orient(count,edges):
    if edges is None:
        return None
    graph = [[] for _ in range(count)]
    for i,c,t in edges:
        graph[i].append((c,t))
        graph[c].append((i,t))
    labels = {}
    for root in range(count):
        if root in labels:
            continue
        labels[root] = 1
        todo = [root]
        while todo:
            i = todo.pop()
            for c,t in graph[i]:
                want = labels[i]*t
                if c in labels:
                    if labels[c]!=want:
                        return None
                else:
                    labels[c] = want
                    todo.append(c)
    return [labels[i] for i in range(count)]


def carrier_test(s,p,h,a,period,carrier_b):
    w = 1
    while lam(2*h,p**(w+1))[1]==0:
        w += 1
    depth = w+vp(period,p)
    results = []
    for sign in (1,-1):
        x,_ = crt([(2*a+1,2*h),(sign*carrier_b,period)])
        value = res(s,(x-1)//2,p**depth)
        good = value==0 or vp(value,p)%2==1
        results.append((good,value))
    return depth,results


def negative_triangle():
    p,q = 97843,1187
    for z in (p,q):
        check(prime(z) and z%4==3,"native inert prime")
    order(p,48921,(3,23,709),scalar=True)
    order(q,297,(3,11),scalar=True)
    for shift,z,a in ((6,p,48645),(10,q,21)):
        check(res(shift,a,z)==0,"root in actual orbit")
    Y11,Y23 = lam(11)[1],lam(23)[1]
    M = lcm(Y11,Y23)
    check((Y11,Y23,M)==(929944511,52738652440012742783,
                        49044020354126606921105714113),"literal modulus")
    order(Y11,22,(2,11))
    order(Y23,46,(2,23))
    order(M,506,(2,11,23))
    rows = [(1,1012),(97291,97842),(43,594)]
    E = edge_set(rows)
    check(E==[(0,1,1),(0,2,-1),(1,2,1)] and orient(3,E) is None,
          "native negative triangle")
    for ell in (2,3,11,23,709):
        check(orient(3,edge_set(rows,ell)) is not None,"one prime feasible")
    for ij in combinations(rows,2):
        check(orient(2,edge_set(ij)) is not None,"whole pair feasible")
    J1,_ = crt([(0,506),(48645,48921),(0,p)])
    J2,_ = crt([(0,506),(275,297),(-1,q)])
    J3,_ = crt([(48645,48921),(21,297),(0,p),(0,q)])
    check((J1,J2,J3)==(66985078974,2845238,436061960986035),
          "three original pair representatives")
    check(lam(J1,M)==lam(J2,M)==(1,0),"both actual single-witness returns")
    check(res(6,J1,p*p)==res(6,J3,p*p)==47538*p and
          res(10,J2,q*q)==res(10,J3,q*q)==236*q,"pairwise original depth ones")
    print("native edge labels: 23:+, 11:-, 3:+; every pair has actual depth one")


def lifts():
    M = lam(23)[1]
    order(M,46,(2,23))
    order(23,12,(2,3),scalar=True)
    order(59,29,(29,),scalar=True)
    check(res(6,4,23)==res(10,17,59)==0,"genuine positive addresses")
    d,table = carrier_test(6,23,12,4,23,1)
    check((d,table)==(2,[(True,6*23),(True,21*23)]),"actual frozen carrier digits")
    J,_ = crt([(0,46),(4,12),(17,29),(0,59)])
    check(J==396244 and lam(J,M)==(1,0) and res(6,J,23**2)==6*23 and
          res(10,J,59**2)==50*59,"original common full return with lifted edge")
    check(prime(971) and res(10,26,971)==0,"old 971 root")
    order(971,97,(97,),scalar=True)
    d,table = carrier_test(10,971,97,26,971**2,1937)
    check((d,table[0])==(3,(False,772*971**2)) and
          table[1][0] and table[1][1]%(971**2)==463*971,
          "only reflected orientation allowed on imposed index progression")
    print("actual carrier full return: units 6,50; imposed 971 index test rejects even depth")


def abstract_control():
    rows = [(1,30),(1,42),(41,70)]
    for ab in combinations(rows,2):
        check(orient(2,edge_set(ab)) is not None,"abstract pair")
    check(edge_set(rows)==[(0,1,1),(0,2,1),(1,2,-1)] and
          orient(3,edge_set(rows)) is None,"abstract negative triangle")
    print("abstract anchor-free triangle and graph consistency checks passed")


if __name__ == "__main__":
    negative_triangle()
    lifts()
    abstract_control()
