from math import gcd,prod
d,g=map(int,input().split())
p1,p2=8566145281,67763063787851521
M=p1*p2
Q=(13,17,29,37,137,293,1187)
H=prod(Q)
assert g==600836544 and d%H==0

def D(k,t,mod):
    def mul(u,v):
        a,b=u
        c,e=v
        return ((a*c-49284*b*e)%mod,(a*e+b*c-356*b*e)%mod)
    def sub(u,v):
        return tuple((a-b)%mod for a,b in zip(u,v))
    u,v=(2,0),t
    for bit in bin(k)[2:]:
        w=sub(mul(u,v),t)
        if bit=="1": u,v=w,sub(mul(v,v),(2,0))
        else: u,v=sub(mul(u,u),(2,0)),w
    return u

def idem(c):
    z=M//c
    assert z*c==M and gcd(z,c)==1
    return z*pow(z,-1,c)%M

assert gcd(M*M,D(15*g*d,(38,0),M*M)[0]-1)==M
X=Y=(0,0)
for p,a,b,m,n in ((p1,4706502153,1680348962,8064,63360),
                  (p2,25041164466548384,51647144227538272,2365,473)):
    t,s=((z+pow(z,-1,p))%p for z in (a,b))
    assert (t+s+356)%p==(t*s-49284)%p==0
    z,w=D(m*H,(0,1),p),D(n*H,(-356,-1),p)
    assert ((z[0]-w[0])+(z[1]-w[1])*t)%p==0
    assert ((z[0]-w[0])+(z[1]-w[1])*s)%p!=0
    X=tuple((x+idem(p)*y)%M for x,y in zip(X,D(m,(0,1),p)))
    Y=tuple((x+idem(p)*y)%M for x,y in zip(Y,D(n,(-356,-1),p)))

e={}
for q in Q:
    a,b=(x-y for x,y in zip(D(H//q,X,M),D(H//q,Y,M)))
    e[q]=idem(gcd(M,a*a-356*a*b+49284*b*b))
r=prod(q+(1-q)*e[q] for q in Q)%M
f=prod(q-1+(2-q)*e[q] for q in Q)%M
assert (r%p1,r%p2)==(1073,1381773643)
assert (f%p1,f%p2)==(1008,1318756096)
assert gcd(M,sum(1-z for z in e.values())-2)==p1
assert gcd(M,sum(1-z for z in e.values())-4)==p2
print("PASS native signed caps and exact order/Euler split")
