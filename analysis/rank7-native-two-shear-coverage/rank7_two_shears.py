from math import isqrt

def ceildiv(a,b): return -((-a)//b)
def ceilsqrt(a): return isqrt(a-1)+1 if a else 0
def crt(a,m,b,q): return a+m*((b-a)*pow(m,-1,q)%q)
def count(lo,hi,a,m): return (hi-a)//m-(lo-1-a)//m

def lift(n,p,e,r):
    assert r%p and (n-r*r)%p==0
    m,iv = p,pow(2*r,-1,p)
    for _ in range(1,e):
        r += m*((n-r*r)//m*iv%p)
        m *= p
    assert (n-r*r)%m==0
    return r

N = 3**540+5**270+7986363-3**113-5**200
S = 39929
C,rem = divmod(N,441*S)
assert rem==0 and C.bit_length()==832
assert S==100**2+173**2 and all(S%d for d in range(2,isqrt(S)+1))
n = S*C
assert n%3==n%7==1 and n%(S*S)

R = isqrt(n)
W = 125*3**105*(1<<24)
X = R-W+1
assert X>0
Y = ceilsqrt(n-X*X)
B = 21*125
a5 = [s for s in range(125) if (n-s*s)%125 in (25,100)]
assert a5==[1,26,99,124]
classes = [crt(0,21,s,125) for s in a5]
K = sum(count(X,R,a,B)-count(X,R,crt(a,B,0,S),B*S)
        for a in classes)
assert K == 400204033392422996199946501885547898922405497039771449373

cap = 1+isqrt(((W-1)*Y-1)//X)
rad = ceilsqrt(ceildiv(2*Y**3,n))
assert cap == 5816327734920 and rad == 11632655469839
assert ceildiv(K,cap) == 68806995002995228534897220706277769022399788
assert ceildiv(K,6*rad) == 5733916250250095293413518044861132602507731
print("rectangle",cap,ceildiv(K,cap))
print("two shears",6*rad,ceildiv(K,6*rad))

# 字面反控：21 个实参数，同一个 CRT 根和真实矩形。
d = B*S
a = classes[0]
xmax = R-(R-a)%B
if xmax%S==0:
    xmax -= B
xmin,x = xmax-20*d,xmax-10*d
A = n-x*x
assert X<=xmin<x<xmax<=R
assert x%21==0 and x%125==a5[0] and x%S
assert isqrt(A)**2!=A

y,Q = 0,1
for p,e in ((3,2),(5,4),(7,2),(S,2)):
    pp = p**e
    if p==5:
        u = next(j for j in (1,2,3,4) if (A//25-j*j)%5==0)
        r = 5*lift(A//25,5,e-2,u)
    elif p==S:
        r = lift(A,S,e,173*x*pow(100,-1,S)%S)
    else:
        r = lift(A,p,e,1)
    y = crt(y,Q,r,pp)
    Q *= pp
assert d*d%Q==0
low,high = ceilsqrt(n-xmax*xmax),isqrt(n-xmin*xmin)
assert high-low+1>=Q
y += Q*ceildiv(isqrt(A)-y,Q)
assert low<=y<=high and (y*y-A)%Q==0 and y*y!=A
assert y%5==0 and y%25
assert (100*y-173*x)%S == (100*x+173*y)%S == 0

# 同坐标与同模数据，另造真平方目标。
npos = x*x+y*y
assert npos!=n and npos%Q==n%Q and isqrt(npos)==R
print("literal escape and matched positive passed")
