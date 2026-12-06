from math import gcd, prod

p = 67763063787851521
M = p*p
H = 3631649510045549017179160270682369
x = 1411896129411405555447206829291890
y = 1516326113719969158795029889328149
Q = (29,137,293,1187,9)
A,B = (1,137,293,1187,9), (29,1,293,1187,9)
a,b = 6815261554,2489825329
assert (pow(H,a,p),pow(H,b,p)) == (x%p,y%p)
signs = ((1,1),(1,-1),(-1,1),(-1,-1))
marginals = []

for c,want in ((9665807472,set()),(7487244648,{(A,0),(B,3)})):
    pairs = [{(T,i) for T in (A,B) for i,(e,f) in enumerate(signs)
              if q//gcd(q,e*a+f*b-c)==T[j]} for j,q in enumerate(Q)]
    marginals.append([({T for T,_ in P},{i for _,i in P}) for P in pairs])
    assert set.intersection(*pairs) == want
    for T in (A,B):
        n = prod(T)
        for i,(e,f) in enumerate(signs):
            w = pow(H,-c,M)*pow(x,e,M)*pow(y,f,M)%M
            v = gcd(M,pow(w,n,M)-1)
            if any(n%q==0 and pow(w,n//q,p)==1 for q in (3,*Q[:-1])):
                v = 1
            assert v == (p if (T,i) in want else 1)
assert marginals[0] == marginals[1]
print("PASS exact linked sign/order masks with equal marginals and different outcomes")
