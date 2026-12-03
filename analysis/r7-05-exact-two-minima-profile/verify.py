from math import isqrt

def labels(n):
    a,c=1,0
    while a+1<=n:
        b,d=1,0
        while a+b<=n:
            yield c,d,a+b
            b,d=b*5,d+1
        a,c=a*3,c+1

def s2(n):
    assert n>=0
    p=2
    if n==0:return True
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if p%4==3 and e%2:return False
        p=3 if p==2 else p+2
    return n%4!=3

def scan(n):
    allrows=list(labels(n))
    good=[(c,d,s) for c,d,s in allrows if s2(n-s)]
    return min(s for c,d,s in good),min(max(c,d) for c,d,s in good),len(allrows),len(good)

assert scan(1682)==(82,3,35,9)
assert scan(31971741203)==(82,4,363,46)
assert 1682==40**2+3**4+1==21**2+33**2+3**3+5**3
assert 31971741203==75564**2+162055**2+3**4+1
assert {(c,d) for c,d,s in labels(1682) if s==28}=={(1,2),(3,0)}
assert not s2(1682-28)
print("PASS: exact full label domains, both shift-28 labels, profiles (82,3) and (82,4).")
