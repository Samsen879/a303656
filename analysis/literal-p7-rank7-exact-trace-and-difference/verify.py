from math import isqrt
from sympy import Poly, symbols
x=symbols('x')
t=5**10
G=x**27-x**20+3**540-3**113+7986363
cs=[1262378016842056331057095518900,11537212789122740103355209,
   96681450538372321944,73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,
   3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
J=sum(c*x**i for i,c in enumerate(cs))
K=73357241204652568100409148
g=Poly(G.subs(x,x+t),x)
j=Poly(J,x)
p=7
h=-Poly(x,x)*g*j
red=lambda f: Poly(f,x,modulus=p)
hr=red(h); gr=red(g); jr=red(j)
assert tuple(q.degree() for q in (gr,jr,hr))==(27,6,34)
assert hr.gcd(hr.diff()).degree()==5
quot,rem=hr.div(red(x**6))
assert not rem and quot.degree()==28 and quot.TC()%7==3
assert quot.gcd(quot.diff()).degree()==0
def vp(n):
    a=0
    while n%7==0:
        a+=1; n//=7
    return a,n%7
def scale(q,d,a):
    ans=0
    for k in range(q.degree()+1):
        b=int(q.nth(k))
        if b==0:
            continue
        v,w=vp(b)
        assert 3*v+d*k>=a
        if 3*v+d*k==a:
            ans+=w*x**k
    return red(ans)
gates=[(g,6,6,2+5*x),(j,8,32,2*x+5*x**4),(j,24,48,4+2*x),
       (h,6,36,4*x**5+3*x**6),(h,8,46,3*x*x+4*x**5),(h,24,78,6*x+3*x*x)]
assert all(scale(q,d,a)==red(v) for q,d,a,v in gates)
assert sum((2+5*k**3)%7==0 for k in range(7))==3
assert pow(3,3,7)==6 and pow(-25,3,7)==pow(-4,3,7)==6
assert gr.eval(1)==0 and gr.diff().eval(1)!=0 and jr.eval(1)!=0
# Component specialization from the graph's two midpoint cycles.
T=(6,16)
tau=((2*0+3*6+6-6*6)%12,(0+3*0+16-6*16)%32)
assert tau==(0,16)
assert (T[0],(T[1]+tau[1])%32)==(6,0)
print("literal p=7 semistable charts and branch specializations checked")
