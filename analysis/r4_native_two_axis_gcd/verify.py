from math import gcd

def factors(n):
    i=2
    while i*i<=n:
        e=0
        while n%i==0:
            n//=i; e+=1
        if e: yield i,e
        i+=1
    if n>1: yield n,1

def rows(n):
    dct={}
    c=0
    while 3**c+1<n:
        d=0
        while 3**c+5**d<n:
            dct.setdefault(n-3**c-5**d,[]).append((c,d))
            d+=1
        c+=1
    return dct

def characterize(n):
    rr=rows(n)
    norm={}
    for r in rr:
        f=list(factors(r))
        if all(p%4!=3 or e%2==0 for p,e in f):
            norm[r]=tuple(p for p,e in f if p not in (2,5) and e%2)
    return rr,norm

def strict(n, r, R, g, a, b, c, d):
    assert 1<gcd(r,R)==g<min(r,R)
    assert r==a*a+b*b==n-3**c-5**d

n=244976
rr,norm=characterize(n)
assert (sum(map(len,rr.values())),len(rr),len(norm))==(95,94,7)
assert all(len(k)==2 for k in norm.values())
assert norm[67204]==(53,317) and 107802==n-3**10-5**7
strict(n,67204,107802,106,98,240,11,4)

n=1538048
rr,norm=characterize(n)
assert (sum(map(len,rr.values())),len(rr),len(norm))==(117,116,6)
assert all(len(k)==2 for k in norm.values())
for r,ps in norm.items():
    for R,tags in rr.items():
        if r==R or not any(c==C or d==D for c,d in rr[r] for C,D in tags):
            continue
        g=gcd(r,R)
        assert not (1<g<min(r,R) and any(g%p==0 for p in ps))
assert norm[1360276]==(89,3821) and 1537920==n-3-5**3
assert (3,3) in list(factors(1537920)) and 1537920 not in norm
strict(n,1360276,1537920,356,450,1076,11,4)
print('PASS: exact whole-target failures and strict gcd recoveries')
