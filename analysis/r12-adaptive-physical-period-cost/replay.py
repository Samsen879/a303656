from math import gcd, isqrt, prod

c,d = 47882,95773
q = 625552508473588471
fs = (2,3,5,31,67,391337,25654001)
assert all(all(p%a for a in range(2,isqrt(p)+1)) for p in fs)
assert prod(fs) == q-1 and pow(3,q-1,q) == 1
# Lucas certificate for q and ord_q(3)=q-1.
assert all(gcd(pow(3,(q-1)//p,q)-1,q)==1 for p in fs)

def h(G,x,y,m):
    assert 0 <= G*x <= c and 0 <= G*y <= d
    return (pow(3,c-G*x,m)+pow(5,d-G*y,m)) % m

box = [(x,y) for x in (1,2) for y in (1,2)]
assert all(pow(g,6,7)==1 and pow(g,6,49)!=1 for g in (3,5))
assert [(h(0,0,0,49)-h(6,x,y,49))%49 for x,y in box] == [0,14,35,0]
assert (q-1)//gcd(q-1,42) > 2 and q-1 > min(c-2,d)

a = (h(42,1,1,q*q)+q) % (q*q)
assert (a-h(0,0,0,q)) % q != 0
assert all(h(42,x,y,m)==h(0,0,0,m)
           for x,y in box for m in (8,9,49))
z = [(a-h(42,x,y,q*q))%(q*q) for x,y in box]
assert z[0] == q and all(t%q for t in z[1:])
print("6 -> 42; joint survivors:", box[1:])

