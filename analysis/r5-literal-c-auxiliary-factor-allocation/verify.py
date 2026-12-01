from itertools import product
from math import gcd, isqrt

P,A,B,q = 39929,1327,2287,389178389
C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*P)
T = P*C
r = isqrt(T)
M = T-r*r
R, rr = divmod(M,3*A*B*q)
assert rem == rr == 0 and C.bit_length() == 832 and R.bit_length() == 372
assert gcd(M,T) == gcd(R,3*A*B*q) == gcd(P,C) == 1
assert M%8 == 1 and R%4 == 3 and M//3%3 == 2
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (A,B,P,q))

def J(a,n):
    a %= n
    s = 1
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5): s = -s
        if a%4 == n%4 == 3: s = -s
        a,n = n%a,a
    return s if n == 1 else 0

assert [J(q,p) for p in (3,A,B,P,R)] == [-1,-1,1,1,-1]
assert [J(n,q) for n in (-1,3,A,B,P,C,R,M//q)] == [1,-1,-1,1,1,1,-1,-1]
assert [J(n,R) for n in (-1,3,A,B,P,C,q)] == [-1]*7
assert [J(C,p) for p in (3,A,B,P)] == [-1]*4
assert [J(R,p) for p in (3,A,B,P,q)] == [1,1,1,-1,-1]
assert [(J(3,p),J(P,p),J(M//p,p)) for p in (A,B)] == [(-1,-1,1)]*2
assert (J(B,A),J(A,B)) == (1,-1)
assert J(-C,P) == -1 and all(J(p,P) == -1 for p in (3,A,B))

rows = set()
for sign in (-1,1):
    for e,f,w,a,b,c,j in product(range(2),repeat=7):
        U = sign*C**f*R**w
        bits = (e+j,e+a+b+j,e+a+b+c,1+e+a+b+c,j+a+b)
        if [J(U,p) for p in (3,A,B,P,q)] != [(-1)**i for i in bits]:
            continue
        rows.add((sign,e,f,w,a,b,c,j))
        D = 3**a*A**b*B**c*q**j
        G = sign*P**e*C**f
        assert J(-G*(3*A*B*q//D) if w else G*D,R) == 1

        scales = (3*G*D*R**w, 3*G*(M//(D*R**w)))
        k = 1 if j else 2
        root = r+q*((T-r*r)//q*pow(2*r,-1,q)%q)
        x = k*root+q*(pow(2*k*root,-1,q)*(scales[k-1]//q)%q)
        for i,scale in enumerate(scales,1):
            value = x*x-i*i*T
            div = q if i == k else 1
            assert value%div == scale%div == 0
            assert J((value//div)*(scale//div),q) == 1

assert rows == {((-1)**(w+1),1-f,f,w,a,a,w,w)
                for f,w,a in product(range(2),repeat=3)}
print(q,R.bit_length(),len(rows))  # 389178389 372 8
