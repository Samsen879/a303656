"""Leading valuations and units for the actual B Laurent equation at both primes above 5."""
def valuation(x):
    assert x!=0
    e=0
    while x%5==0:
        e+=1
        x//=5
    return e,x%5

assert (433**2+11)%3125==0 and (2692**2+11)%3125==0
def points(s):
    alpha=-178+40*s
    assert (alpha+2)%5==4 and alpha*pow(2,-1,5)%5==1
    return valuation(alpha-2)
assert tuple(map(points,(433,2692)))==((1,3),(4,2))

def terms(k,e,a,h,b,z):
    return (e+2*k,(-a*z*z)%5), (h-e-2*k,(-b*pow(4*a*z*z,-1,5))%5)

def possible_depths(d,dep):
    e,a=valuation(d)
    results=[]
    for h,b in ((1,3),(4,2)):
        allowed=set()
        for k in range(-abs(dep)-10,abs(dep)+11):
            for z in range(1,5):
                x,y=terms(k,e,a,h,b,z)
                if min(x[0],y[0])==dep and x[0]!=y[0]:
                    allowed.add(min((x,y),key=lambda a:a[0])[1])
        results.append(allowed)
    return set.intersection(*results)

def integral(d):
    e,a=valuation(d)
    out=[]
    for h,b in ((1,3),(4,2)):
        allowed=set()
        for k in range(-5,6):
            for z in range(1,5):
                x,y=terms(k,e,a,h,b,z)
                if min(x[0],y[0])>=0:
                    allowed.add((1+sum(u for v,u in (x,y) if v==0))%5)
                elif x[0]==y[0]:
                    # For these h, tied depths cannot be negative.
                    raise AssertionError((d,h,k,x,y))
        out.append(allowed)
    return out,set.intersection(*out)

assert integral(11)==([{0,2},{0,1,2,3,4}],{0,2})
assert integral(110)==([{0,2},{1}],set())
for v in range(-24,0):
    assert possible_depths(11,v)==({1,4} if v%2==0 else set())
    assert possible_depths(110,v)==({2,3} if v%2==1 else set())
print("verified embedding valuation pairs, all integral classes and pole unit controls")
