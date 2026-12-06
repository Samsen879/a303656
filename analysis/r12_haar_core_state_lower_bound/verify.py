from math import isqrt, lcm

Y = 10**8
x = isqrt((Y-1)//2)
seed = {7,19,31,11,71}

def factors(n):
    out, d = [], 2
    while d*d <= n:
        if n % d == 0:
            w = 1
            while n % d == 0:
                n //= d
                w *= d
            out.append((d,w))
        d += 1
    return out + ([(n,n)] if n > 1 else [])

def order(a,p):
    n = p-1
    for q,_ in factors(n):
        while n % q == 0 and pow(a,n//q,p) == 1:
            n //= q
    return n

A = B = 1
count = last = 0
for p in range(7,x+1,4):
    if p in seed or any(p%d == 0 for d in range(2,isqrt(p)+1)):
        continue
    a,b = order(9,p), order(pow(5,18,p),p)
    last = max([last,p]+[q*w for q,w in factors(a)+factors(b)])
    A = lcm(A,order(pow(3,630,p),p))
    B = lcm(B,order(pow(5,90,p),p))
    count += 1

assert (x,count,last) == (7071,455,12187081)
assert (A.bit_length(),B.bit_length(),(A*B).bit_length()) == (1631,1637,3268)
print(x,count,last)
print(A.bit_length(),B.bit_length(),(A*B).bit_length())
print(*(n % (10**9+7) for n in (A,B,A*B)))
