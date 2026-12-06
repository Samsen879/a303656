def v(n,p):
    assert n
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

def classes(p, rows):
    m = p**(1+max(e for _,e in rows))
    return {r for r in range(m)
            if all((r-s)%p**e == 0 and (r-s)%p**(e+1) != 0
                   for s,e in rows)}

s = tuple(3**(4+i)+5**(7+i) for i in range(3))
Q,X = 27*2**6,5**18
n,bad = 3814724065406,s[1]+2128707**2+49**2
assert s == (78206,390868,1953854)
assert (s[1]-s[0])%49 == 42
assert len(classes(7,((s[0],1),(s[1],3)))) == 6
assert len(classes(11,((s[2],1),))) == 10
assert not classes(7,((s[0],3),(s[1],3)))
assert not classes(7,tuple((a,1) for a in s))
assert bad == 4531393885118 and (bad-n)%(Q*7**3*11**2) == 0
for N,want in ((n,(1,3,1)),(bad,(1,4,1))):
    assert X<N<2*X and max(s)<N and (N-s[0])%Q==0
    assert tuple(v(N-a,p) for a,p in zip(s,(7,7,11)))==want
assert all(3**(4*c)<=X<=3**(8*c) and 5**(2*d)<=X<=5**(3*d)
           for c,d in zip(range(4,7),range(7,10)))
print("PASS")
