from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json,sys
rows={
 29:(2448,59169210673435570385052646538025977293878885306664070310107713),
 30:(2736,651169),31:(5168,149873),32:(7344,59270259636365145166787341537),
 33:(8208,34226703361),35:(46512,3650447809)
}
def primes(n):
    return [p for p in (2,3,17,19) if n%p==0]
def phi(n):
    ps=primes(n)
    top=bottom=1
    for k in range(len(ps)+1):
        for s in combinations(ps,k):
            v=3**(n//prod(s))-1
            if k%2: bottom*=v
            else: top*=v
    assert top%bottom==0
    return top//bottom
data=Path(sys.argv[1]).read_bytes()
assert sha256(data).hexdigest()=="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
stocks={i:int(v,16) for i,v in json.loads(data)}
assert set(stocks)==set(rows)
floor=296728550909
for b,(n,k) in rows.items():
    m=stocks[b]
    top=phi(n)
    assert (n//16)%2 and top==k*m and gcd(k,m)==1
    R=prod(3**(n//(2*p))+1 for p in primes(n//16))
    h=3**(n//2)+1
    assert h%top==0 and gcd(top,R)==1
    for u in [m,k,top,*stocks.values(),*range(1,25)]:
        expected=m%u==0
        assert expected==(h%u==0 and gcd(u,k*R)==1)
        assert expected==(h%(k*u)==0 and gcd(k*u,R)==1)
    print("native owner, order, exact cofactor:",b,n,k)
assert {b for b,(_,k) in rows.items() if k<floor}=={30,31,33,35}
for b,p in [(29,689735055169),(32,1069228162081)]:
    n,k=rows[b]
    assert p>floor and k%p==0 and stocks[b]%p!=0
    assert all(p%d for d in range(3,isqrt(p)+1,2))
    assert pow(3,n,p)==1 and all(pow(3,n//q,p)!=1 for q in primes(n))
assert (3**(7344//2)+1)%stocks[29]==0 and gcd(stocks[29],stocks[32])==1
print("PASS: all six owner bytes, both exact predicates and genuine wrong-owner controls")
