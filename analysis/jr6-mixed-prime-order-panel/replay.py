from math import isqrt,prod
from pathlib import Path
from sys import argv

def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
I,T=(1,0,0,1),(4,3,5,4)
def pw(j,m):
    def mul(x,y):
        return tuple(sum(x[2*i+t]*y[2*t+k] for t in range(2))%m
                     for i in range(2) for k in range(2))
    a,b=T,I
    while j:
        if j&1: b=mul(b,a)
        a,j=mul(a,a),j//2
    return b
def sign(p,s): return (s%p,0,0,s%p)
def signed(a,p): return a in (I,sign(p,-1))
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def val(s,j,p):
    a,b,_,_=pw(j,p*p)
    return (70*(a+b)**2+4-s)%(p*p)

D=Path(__file__).parent
P=Path(argv[1])
def rows(path):
    return [tuple(map(int,l.split())) for l in path.read_text().splitlines()]
ss=(2,6,10)
h=[{r[1] for r in rows(P/f"shift{s}.txt")} for s in ss]
check([len(x) for x in h]==[145,89,92] and min(set.union(*h))>=50000)
l=[]
for s,n in zip(ss,(74,48,48)):
    R=rows(D/f"low{s}.txt")
    J={r[1] for r in R}
    check(len(R)==len(J)==n)
    for p,q,a,d in R:
        check(0<p<50000 and 0<q<50000 and p!=q and p%4==3 and
              prime(p) and prime(q) and 0<a<q and 0<d<p)
        j=a+q*((-a)*pow(q,-1,p)%p)
        check(j%q==a and j%p==0 and val(s,j,p)==p*d and signed(pw(p*q,p*p),p*p))
    l.append(J)
g=[{29,53,239}]+[{int(t.split("/")[1]) for t in x.split()}
                 for x in (P/"table.txt").read_text().splitlines()]
check(len(g)==40 and all(len(x)==3 for x in g) and len(set.union(*g))==120 and max(set.union(*g))<50000)
weights=[]
for a,b,cost,bits,extra in zip(h,l,(223,138,142),(3284,2049,2097),
                               ((29,2129,887,8969),(331,),(29,6841))):
    missing=tuple(min(x) for x in g if not x&b)
    W=prod(a)*prod(b)*prod(missing)
    check(missing==extra and len(a)+len(b)+len(missing)==cost and W.bit_length()==bits)
    weights.append(W)
for mask in (3,5,6,7):
    a=[x for i,x in enumerate(h) if mask&(1<<i)]
    u=sorted(set.union(*a))
    n=len(u)-len(a)+1
    W=prod(u[:n])
    check(n>=151 and W.bit_length()>=2440)
    weights.append(W)
check(min(weights)==331*prod(h[1])*prod(l[1]))

F,G=rows(D/"native-low.txt"),rows(D/"native-high.txt")
check(len(F)==40 and all(q in J for (_,q,_),J in zip(F,g)))
check(len(G)==89 and {q for _,q,_ in G}==h[1])
check(len({p for p,_,_ in F+G})==len({q for _,q,_ in F+G})==129)
M=prod(p for p,_,_ in F+G)
k=2*prod(q for _,q,_ in F+G)
for p,q,s in F+G:
    check(prime(p) and prime(q) and s in (-1,1) and pw(q,p)==sign(p,s))
    check(pw(1 if s==1 else 2,p)!=I)
check(any(s==-1 for _,_,s in F+G))
v={x.split(" = ")[0]:int(x.split(" = ")[1]) for x in (D/"native-values.txt").read_text().splitlines()
   if " = " in x and x.split(" = ")[1].isdigit()}
j,d=v["j"],v["step"]
check(M==v["M"] and M.bit_length()==2070 and k==v["k"] and j%k==d%k==0)
check(pw(j,M)==pw(d,M)==I)
for s,(p,q,a,e) in zip(ss,((301747,50291,46032,97456),(14159,7079,535,2504),
                         (635483,52957,45632,448500))):
    check(j%p==0 and j%q==a and d%(p*q)==0 and signed(pw(d,p*p),p*p) and val(s,j,p)==p*e)
print("170 exact low rows; Hall obstruction counts 223, 138, 142; native 2070-bit control PASS")
