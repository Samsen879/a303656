from math import isqrt

def check(ok):
    if not ok: raise ArithmeticError("certificate failed")

seeds=tuple((x,z) for x in range(14,56) for z in range(14)
            if x*x-15*z*z==196)
check(seeds==((14,0),(16,2),(34,8)))
def exact_power(n,b):
    while n>=b and n%b==0:
        n//=b
    return n==1
limit=10**10000
hits,counts=[],[]
for x,z in seeds:
    p=q=1
    count=0
    while x+18<=limit:
        s=x+18
        if s>32:
            while 3*p<s: p*=3
            while 5*q<s: q*=5
            if exact_power(s-p,5) or exact_power(s-q,3):
                hits.append(s)
            count+=1
        x,z=4*x+15*z,x+4*z
    counts.append(count)
check(counts==[11158]*3 and sorted(hits)==[34,52,754])
print("split shifts through 10^10000:",sum(counts))
print("original labels in that range:",*sorted(hits))
