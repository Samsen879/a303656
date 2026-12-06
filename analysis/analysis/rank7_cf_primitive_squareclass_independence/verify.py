from collections import Counter, defaultdict
from math import gcd, isqrt, prod

def normalized(C,k,s,count):
    D=k*s*s*C
    a0=isqrt(D)
    assert a0*a0<D
    a,u,Q=a0,0,1
    old,p,prev,q=0,1,1,0
    for i in range(count):
        old,p=p,a*p+old
        prev,q=q,a*q+prev
        u=a*Q-u
        Q,rem=divmod(D-u*u,Q)
        assert rem==0 and Q>0
        sign=1 if i%2 else -1
        e=gcd(p,s*q)
        assert s%e==Q%(e*e)==0
        x,y=p//e,s*q//e
        L=Q//(e*e)
        assert x*x-k*C*y*y==sign*L and gcd(L,C)==1
        yield (k,x,y),(sign,L)
        a=(a0+u)//Q

def other_gcd(values):
    tree=[list(values)]
    while len(tree[-1])>1:
        row=tree[-1]
        tree.append([row[i]*(row[i+1] if i+1<len(row) else 1)
                     for i in range(0,len(row),2)])
    rem=tree[-1]
    for row in reversed(tree[:-1]):
        rem=[rem[i//2]%(v*v) for i,v in enumerate(row)]
    for v,r in zip(values,rem):
        assert r%v==0
        yield gcd(v,r//v)

def private_parts(values):
    for v,g in zip(values,other_gcd(values)):
        shared=gcd(v,pow(g,v.bit_length(),v))
        private=v//shared
        assert gcd(private,shared)==1
        yield private

def peel(values):
    active=list(range(len(values)))
    log=[]
    while active:
        rest=[i for i,v in zip(active,private_parts([values[j] for j in active]))
              if isqrt(v)**2==v]
        log.append((len(active),len(rest)))
        if len(active)==len(rest):
            break
        active=rest
    return log,active

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and gcd(C,21*39929)==1
groups=defaultdict(list)
for k in (1,39929):
    for s in (1,21):
        for key,row in normalized(C,k,s,1024):
            groups[key].append(row)
assert Counter(map(len,groups.values()))=={1:3074,2:511}
assert all(all(row==rows[0] for row in rows) for rows in groups.values())
assert Counter(k for k,x,y in groups if len(groups[k,x,y])==2)=={1:265,39929:246}
values=[g[0][1] for g in groups.values()]

B=100000
sieve=bytearray(b"\1")*(B+1)
sieve[:2]=b"\0\0"
for p in range(2,isqrt(B)+1):
    if sieve[p]:
        sieve[p*p::p]=b"\0"*((B-p*p)//p+1)
assert sum(sieve)==9592
small=prod(p for p in range(2,B+1) if sieve[p])
rough_bits=[]
for private in private_parts(values):
    shared=gcd(private,small)
    rough=private//gcd(private,pow(shared,private.bit_length(),private))
    assert isqrt(rough)**2!=rough
    rough_bits.append(rough.bit_length())
assert len(rough_bits)==3585
assert (min(rough_bits),max(rough_bits))==(348,429)
print("literal: 4096 rows, 3585 independent classes modulo smooth support")

rs=list(normalized(77,2,1,4))
chosen=[rs[i] for i in (0,2,3)]
assert [(key[1],key[2],data) for key,data in chosen]==[
    (12,1,(-1,10)),(62,5,(-1,6)),(211,17,(1,15))]
L=[data[1] for key,data in chosen]
assert all(isqrt(v)**2!=v for v in L+[60,90,150])
assert peel(L)==([(3,3)],[0,1,2])
a=prod(key[1] for key,data in chosen)%77
b=isqrt(prod(L))
assert b*b==prod(L) and prod(data[0] for key,data in chosen)==1
assert (a*a-b*b)%77==0 and (gcd(a-b,77),gcd(a+b,77))==(7,11)
assert peel([6,10,21])==([(3,1),(1,0)],[])
assert peel([4,2])==([(2,2)],[0,1])
print("three-way control: 77 = 7 * 11")
