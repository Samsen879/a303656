from hashlib import sha256
from math import gcd
from time import perf_counter

def evaluator(n):
    def prod(a,b):
        if not a or not b:
            return []
        w = (2*n.bit_length()+min(len(a),len(b)).bit_length()+7)//8
        aa = int.from_bytes(b''.join(x.to_bytes(w,'little') for x in a),
                            'little')
        bb = int.from_bytes(b''.join(x.to_bytes(w,'little') for x in b),
                            'little')
        data = (aa*bb).to_bytes(w*(len(a)+len(b)-1),'little')
        return [int.from_bytes(data[j:j+w],'little')%n
                for j in range(0,len(data),w)]

    def rem(a,b):
        assert b[-1] == 1
        k = len(a)-len(b)+1
        if k <= 0:
            return a
        if len(b)<=17 or k<=8:
            a = a[:]
            for h in range(k-1,-1,-1):
                z = a[h+len(b)-1]
                if z:
                    for j,y in enumerate(b[:-1]):
                        a[h+j] = (a[h+j]-z*y)%n
            return a[:len(b)-1]
        # Invert the reversed monic divisor as a truncated series.
        r,br = [1],b[::-1]
        while len(r)<k:
            h = min(k,2*len(r))
            z = (prod(r,br[:h])+[0]*h)[:h]
            z = [(-v)%n for v in z]
            z[0] = (z[0]+2)%n
            r = prod(r,z)[:h]
        q = prod(a[::-1][:k],r)[:k][::-1]
        z = prod(q,b)
        return [(a[j]-z[j])%n for j in range(len(b)-1)]

    def tree(points):
        assert points and len(points)&(len(points)-1) == 0
        levels = [[[-x%n,1] for x in points]]
        while len(levels[-1])>1:
            row = levels[-1]
            levels.append([prod(row[j],row[j+1])
                           for j in range(0,len(row),2)])
        return levels

    def prepare(baby):
        P = tree(baby)[-1][0]
        def test(giant):
            levels = tree(giant)
            rr = [rem(P,levels[-1][0])]
            for row in reversed(levels[:-1]):
                rr = [rem(rr[j//2],p) for j,p in enumerate(row)]
            g = 1
            for z in rr:
                g = g*(z[0] if z else 0)%n
            return gcd(n,g)
        return test
    return prepare

def mul(z,w,d,n):
    a,b = z
    c,e = w
    return (a*c+d*b*e)%n,(a*e+b*c)%n

def power(w,k,d,n):
    if k<0:
        w,k = (w[0],-w[1]%n),-k
    z = (1,0)
    while k:
        if k&1:
            z = mul(z,w,d,n)
        w = mul(w,w,d,n)
        k //= 2
    return z

def traces(z,step,B,d,n):
    out = []
    for _ in range(B):
        out.append(z[0])
        z = mul(z,step,d,n)
    return out

S = 5**35
def panel(n,B):
    d = (1-S*S)%n
    assert gcd(n,2*S*d) == 1
    s = pow(S,-1,n)
    rows = []
    for D,w in [(d,(s,s)),(-d,(S%n,1))]:
        test = evaluator(n)(traces((1,0),w,B,D,n))
        steps = [power(w,j*B,D,n) for j in (-1,1)]
        rows.append([
            [test(traces(power(w,m,D,n),step,B,D,n))
             for step in steps]
            for m in (n-1,n+1)
        ])
    return rows

for n in (65,161,323):
    a,b = list(range(32)),list(range(33,65))
    v = 1
    for x in a:
        for y in b:
            v = v*(y-x)%n
    assert evaluator(n)(a)(b) == gcd(n,v)

assert panel(47*59,4) == [
    [[47,2773],[47,2773]], [[59,2773],[59,2773]]
]

A,T = 3**540-3**113+7986363,5**10
C,rem = divmod(T**27-T**20+A,441*39929)
assert rem == 0 and C.bit_length() == 832 and C%4 == 1
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
start = perf_counter()
got = panel(C,1024)
assert got == [[[1,1],[1,1]],[[1,1],[1,1]]]
print(got, round(perf_counter()-start,3))
