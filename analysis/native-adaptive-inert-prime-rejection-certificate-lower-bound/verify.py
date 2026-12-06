from math import isqrt

Y = 4096
def even_powers(b):
    z = 1
    while z <= Y:
        yield z
        z *= b*b

S = tuple(a+b for a in even_powers(3) for b in even_powers(5)
          if Y < a*a and 2*a <= Y and 4*b*b <= Y)
assert len(S) == len(set(S)) == 4
a = 1
while a <= Y:
    a *= 9
s = a+1

def prime(p):
    return all(p%d for d in range(2,isqrt(p)+1))

small = [p for p in range(7,Y+1,4) if prime(p)]
pins = [p for p in range(16*Y+3,32*Y+1,4) if prime(p)][:len(S)]
mods = [216]+small+pins

def norm(m,p):
    for a in range(1,p):
        b = pow((m-a*a)%p,(p+1)//4,p)
        if (a*a+b*b-m)%p == 0:
            return a,b
    raise AssertionError

rows = ([(1,5)] + [norm(-s,p) for p in small]
        + [norm(t-s,p) for t,p in zip(S,pins)])

def crt(residues):
    a,B = 0,1
    for r,p in zip(residues,mods):
        a += B*((r-a)*pow(B,-1,p)%p)
        B *= p
    return a,B

x,B = crt(a for a,b in rows)
y,_ = crt(b for a,b in rows)
X,O = 1024*B*B,s+y*y
lo = (isqrt(X-O)-x)//B+1
hi = (isqrt(2*X-O)-x)//B
for j in range(lo,hi+1):
    u = x+B*j
    n = O+u*u
    if all((n-t)%(p*p) != 0 for t,p in zip(S,pins)):
        break
else:
    raise AssertionError("no certificate")

assert X<n<=2*X and n%216==108 and n==s+y*y+u*u
assert all(n%p==0 for p in small)
assert all((n-t)%8==2 and (n-t)%3!=0 for t in S)
assert all((n-t)%p!=0 for p in small for t in S)
assert all((n-t)%p==0 and (n-t)%(p*p)!=0 for t,p in zip(S,pins))
print(S,s,len(small),pins,B.bit_length(),lo,hi,j,n%10**12)
