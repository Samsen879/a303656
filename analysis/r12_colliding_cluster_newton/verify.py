q = 243
N = lambda u: u*(u-9)
Q = lambda u: N(u)*(u-18)
H = lambda u: 27+9*N(u)
A = (36,2,-81,55,-108,-69,-9,1,0,2)
w = (8,64,143,242,141,174,8,120,6,0,242,1)

roots = [u for u in range(q) if Q(u)%q == 0]
assert roots == list(range(0,q,9))
assert all(H(u)%q == 27 for u in roots)
assert all((sum(c*u**j for j,c in enumerate(A))*Q(u)+H(u)-27)%q == 0
           for u in range(q))
assert all(sum(v*u**j*f(u) for u,v in enumerate(w))%q == 0
           for f in (Q,H) for j in range(9))
assert 27*sum(w)%q == 162

def D(a,b):
    return (a+b)**2-(a-b)**2

for i in (0,1):
    counts = [
        sum(D(x*(x-27),x-54)%m == D(3,243+9*i*x*(x-27))%m == 0
            for x in range(0,m,3))
        for m in (3**6,3**7,3**8)
    ]
    assert counts == [81,0,0]

def multiply_by_v(cc,delta):
    return [(di*c+(cc[i-1] if i else 0))%243 for i,(di,c) in enumerate(zip(delta,cc))]
def hhom(d,s):
    out=[1]+[0]*s
    for a in d:
        for j in range(1,s+1): out[j]=(out[j]+a*out[j-1])%243
    return out[s]
for delta in ((0,0,0),(0,9,18),(0,3,27,117)):
    m=len(delta)
    for j in range(m):
        cc=[int(i==j) for i in range(m)]
        for n in range(12):
            for i in range(m):
                want=hhom(delta[j:i+1],n-i+j) if i>=j and n>=i-j else 0
                assert cc[i]==want
            cc=multiply_by_v(cc,delta)
print("weighted Newton matrix, both original systems and degree-nine dual passed")
