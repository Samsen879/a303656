from math import gcd,isqrt
from hashlib import sha256
B=100_000
f=bytearray(b'\1')*(B+1);f[:2]=b'\0\0'
for p in range(2,isqrt(B)+1):
    if f[p]:f[p*p::p]=b'\0'*len(f[p*p::p])
A0=3**5*5**7
records=[];extra=[]
for p in range(7,B+1,4):
    if not f[p]:continue
    m=p-1;s=0
    while m%3==0:m//=3;s+=1
    r=0
    while r<s and pow(3,(p-1)//3**(r+1),p)==pow(5,(p-1)//3**(r+1),p)==1:r+=1
    k=min(s,r+2)
    quad=(pow(3,(p-1)//2,p)==pow(5,(p-1)//2,p)==1)
    predicted=quad or pow(A0,(p-1)//3**k,p)!=1
    old=quad or pow(A0,(p-1)//gcd(9,p-1),p)!=1
    # Independent full orbit support; no discrete logs or algebraic classifier.
    X=set();x=pow(3,5,p);step=pow(3,18,p)
    while x not in X:X.add(x);x=x*step%p
    y0=y=pow(5,200,p);step=pow(5,9,p);actual=True
    while True:
        if (-y)%p in X:actual=False;break
        y=y*step%p
        if y==y0:break
    assert predicted==actual,(p,s,r,k,predicted,actual)
    records.append((p,int(actual)))
    if predicted and not old:extra.append(p)
text=' '.join(f'{p}:{yes}' for p,yes in records)
signature=sha256(text.encode()).hexdigest()
assert (len(records),sum(z for _,z in records))==(4807,2985)
assert extra==[6211,15391,35803,38287,53731,55351,77167,78571,79111,81163,91099]
assert signature=='bd23621d834f8c60f014518cc464f3137a9510e1bc22feb26c82f70c845b1955'
print('PASS: 4807 primes, 2985 zero-avoiding, eleven beyond ninth-power test, '+signature)
