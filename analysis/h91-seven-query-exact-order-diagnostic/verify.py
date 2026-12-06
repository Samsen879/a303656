from itertools import product
from math import gcd, prod

data = (
    (8566145281, (29,37,9), (2284,3307),
     (32600480173929426011,7534910832492505460,16693521849346077111),
     ((3,1,169,29,(1,3)),(3,1,58,29,(1,3)),(1,1,2401,1,(1,)))),
    (67763063787851521, (29,137,293,1187,9), (6815261554,2489825329),
     (3631649510045549017179160270682369,1411896129411405555447206829291890,
      1516326113719969158795029889328149),
     ((1,1,3702644308,1,(3,)),(1,1,11421517762,1,(3,)),
      (1,1,9665807472,1,(428826303,90773451)),
      (1,1,7487244648,1,(428826303,90773451)))),
)
signs = ((1,1),(1,-1),(-1,1),(-1,-1))
totals = [[],[]]

for p,Q,(a,b),(H,x,y),menu in data:
    M,N = p*p,prod(Q)
    assert (pow(H,a,p),pow(H,b,p)) == (x%p,y%p)
    divs = sorted(prod(t) for t in product(
        *[(1,3,9) if q==9 else (1,q) for q in Q]))
    primes = tuple(3 if q==9 else q for q in Q)
    for u,v,c,h,Rs in menu:
        L = [h*(e*u*a+f*v*b-c) for e,f in signs]
        W = [pow(pow(H,-c,M)*pow(x,e*u,M)*pow(y,f*v,M)%M,h,M)
             for e,f in signs]
        order = [next(r for r in divs if pow(w,r,p)==1) for w in W]
        pairs = set(product(Rs,range(4)))
        truth = {(r,i) for r,i in pairs if r==order[i]}
        power = {(r,i) for r,i in pairs if gcd(M,pow(W[i],r,M)-1)>1}
        keys = {tuple(gcd(q,r) for q in Q):r for r in Rs}
        prefixes = [{t[:j+1] for t in keys} for j in range(len(Q))]
        reads = [tuple(q//gcd(q,z) for q in Q) for z in L]
        trie = {(keys[t],i) for i,t in enumerate(reads)
                if all(t[:j+1] in P for j,P in enumerate(prefixes))}
        rows = [{(r,i) for r,i in pairs if reads[i][j]==gcd(q,r)}
                for j,q in enumerate(Q)]
        assert trie == truth == set.intersection(*rows)

        for k,U in enumerate((pairs,rows[-1])):
            E = [row & U for row in rows]
            A = set.intersection(*({r for r,_ in row} for row in E))
            S = set.intersection(*({i for _,i in row} for row in E))
            margin, P = set(product(A,S)) & U, power & U
            totals[k].append((len(U),bool(truth),len(truth),
                              bool(P) and not truth,bool(margin) and not truth,
                              len(P-truth),len(margin-truth),len((P&margin)-truth)))

        def guard(r,B):
            D = N//r
            rad = prod(q for q in primes if r%q==0)
            assert D%B==0
            return all(D%gcd(D*rad,z)==0 for z in L if z%B==0)

        if c in (58,169):
            assert guard(3,1) == (c==58)
        if c in (9665807472,7487244648):
            assert all(guard(r,N//r)==(c==7487244648) for r in Rs)

# Pair count, true queries, true pairs, false queries by each shortcut,
# false pairs by each shortcut, and shared false pairs.
assert [tuple(map(sum,zip(*t))) for t in totals] == [
    (44,4,5,1,1,3,7,3), (15,4,5,1,1,2,6,2)]

