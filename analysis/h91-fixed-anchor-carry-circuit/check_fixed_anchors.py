from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
assert (g, rem, d.bit_length()) == (600836544, 0, 755)
assert d % 29 == 0 and gcd(d, 330) == 1 and 221**4 > 2**31

def D(n, x, two, mul, sub):
    a, b = two, x
    for bit in bin(n)[2:]:
        c = sub(mul(a,b), x)
        if bit == "1":
            a, b = c, sub(mul(b,b), two)
        else:
            a, b = sub(mul(a,a), two), c
    return a

def sc(n, M):
    return D(n,38,2,lambda x,y:x*y%M,lambda x,y:(x-y)%M)

def mul(u, v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e

def sub(u, v):
    return u[0]-v[0], u[1]-v[1]

def nm(u):
    a,b = u
    return a*a-356*a*b+49284*b*b

def ev(f, x):
    u = (0,0)
    for c in reversed(f):
        u = sub(mul(u,x), (-c,0))
    return u

P = (1,4,-4,-1,1)
Q = (1,-12,12,43,-43,-34,34,10,-10,-1,1)

def factors(h):
    x = D(3*h,(0,1),(2,0),mul,sub)
    return (nm(ev(P,x)), nm(ev(P,D(5,x,(2,0),mul,sub))), nm(ev(Q,x)))


def add(u,v): return (u[0]+v[0],u[1]+v[1])
def signed(n,u): return D(n,u,(2,0),mul,sub)
c = D(1152,38,2,int.__mul__,int.__sub__)
rows=[]
for a in (1,2):
    Y,Z=signed(5**a,(0,1)),signed(11,(-356,-1))
    for C in [sub(mul(Y,Z),(c,0)),sub(add(mul(Y,Y),mul(Z,Z)),(4+c,0))]:
        M=nm(C)
        assert M.bit_length()==12089 and 257**1510<=M+1<257**1511
        z=sc(15*g*d,M)
        assert gcd(z-1,M)==1
        y=D(257**1510,z,2,lambda x,y:x*y%M,lambda x,y:(x-y)%M)
        assert gcd(y-1,M)==1
        rows.append((a,M.bit_length(),gcd(z-1,M),gcd(y-1,M)))
print(rows)

def carry_certificate(n,M,t=1000000007):
    nodes=[]
    def emit(op,*args):
        nodes.append((op,*args)); return len(nodes)-1
    def val(x):
        q,r=divmod(x,M)
        return emit("const",q),r
    def plus(a,b,sign):
        A,r=a; B,s=b
        k,r0=divmod(r+sign*s,M)
        return emit("add",A,B,sign,k),r0
    def prod(a,b):
        A,r=a; B,s=b
        k,r0=divmod(r*s,M)
        return emit("mul",A,B,r,s,k),r0
    value=D(n,val(38),val(2),prod,lambda x,y:plus(x,y,-1))
    node,rr = plus(value,val(1),-1)
    d0=pow(rr,-1,M)
    w0=(1-d0*rr)//M
    vals=[]
    for op,*a in nodes:
        if op=="const": q=a[0]
        elif op=="add": i,j,sg,k=a; q=vals[i]+sg*vals[j]+k
        else: i,j,r,s,k=a; q=M*vals[i]*vals[j]+s*vals[i]+r*vals[j]+k
        vals.append(q%t)
    raw=(sc(n,M*t)-1)%(M*t)
    assert (M*vals[node]+rr)%(M*t)==raw
    assert (d0*raw+(w0-d0*vals[node])*M)%(M*t)==1
    return len(nodes)

for a in (1,2):
    y,z=signed(5**a,(0,1)),signed(11,(-356,-1))
    for C in [sub(mul(y,z),(c,0)),sub(add(mul(y,y),mul(z,z)),(4+c,0))]:
        print("carry circuit nodes",a,carry_certificate(15*g*d,nm(C)),flush=True)
