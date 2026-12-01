from math import gcd,isqrt,prod

ps=(7,11,19,31)
base=(3,5,9,15)
nu=(1,2,1,1)
P0=prod(ps)
assert P0==45353

def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n),m*n
def order(x,p):
    y=x%p
    n=1
    while y!=1:
        y=y*x%p
        n+=1
    return n
for p,m,f in zip(ps,base,nu):
    assert order(3**8,p)==m
    assert pow(3,8*m,p**f)==1 and pow(3,8*m,p**(f+1))!=1
assert order(5,121)==55 and gcd(55,216)==1
for p in (7,19,31):
    assert pow(5,216,p)==1 and pow(5,8,p)==pow(5,80,p)
patterns={tuple((pow(3,8*i,p)+pow(5,8,p))%p for p in ps) for i in range(45)}
assert len(patterns)==45

def strips(n):
    for p in ps:
        while n%p==0:
            n//=p
    return n
for e in (13,43,43*71,89*113):
    n=order(pow(3,360,e),e)
    for stride in (7**3*11**2*19**3*31**3,7**4*11**3*19**2*31**4):
        actual=order(pow(3,360*stride,e),e)
        assert actual==n//gcd(n,stride) and actual%strips(n)==0
# Prescribed independent high digits on top of two shared i0 constraints.
for i0,depths in ((17,(2,1,2,1)),(41,(1,3,2,2))):
    mods=[p**(2*k+2) for p,k in zip(ps,depths)]
    sr=[(pow(3,8*i0,q)+pow(5,8,q)+((p-1)*p))%q for p,q in zip(ps,mods)]
    d11=[i for i in range(55) if pow(5,i,121)==(sr[1]-pow(3,8*i0,121))%121]
    assert len(d11)==1
    for phase in (8,80):
        d,m0=crt(phase,216,d11[0],55)
        a,m=0,1
        for p,q,f,S0 in zip(ps,mods,nu,sr):
            goal=(S0-pow(5,d,q))%q
            j,period=0,1
            for k in range(f+1, len_power:=next(k+1 for k in range(1,20) if p**k==q)):
                m1=p**k
                choices=[j+l*period for l in range(p)
                         if pow(3,8*i0+360*(j+l*period),m1)==goal%m1]
                assert len(choices)==1
                j=choices[0]
                period*=p
            a,m=crt(a,m,j,period)
        i=i0+45*a
        assert all((pow(3,8*i,q)+pow(5,d,q))%q==S0 for q,S0 in zip(mods,sr))
        assert m==prod(q//p**f for p,q,f in zip(ps,mods,nu))
        print('independent shared lift',i0,phase,'c/8',i,'period',45*m)
print('all 45 base patterns and stripped composite orders checked')

s,t=3**8+5**8,3**16+5**8
x,Y=50_000_005,60_000_000
M=216
b=bytearray([1])*(isqrt(x+Y)+1)
b[:2]=b'\0\0'
for q in range(2,isqrt(len(b)-1)+1):
    if b[q]: b[q*q::q]=bytes((len(b)-1-q*q)//q+1)
inert=[q for q in range(3,len(b),4) if b[q]]

def ok(n,w):
    part=1
    v=n
    for p in ps:
        while v%p==0:
            v//=p
            part*=p
    if part!=w: return False
    if n%w or any(w%p==0 and w%(p*p)!=0 for p in ps):
        return False
    for p in inert:
        if p*p>v: break
        e=0
        while v%p==0:
            v//=p
            e+=1
        if e%2:return False
    return v%4!=3

expect={(71,49,121):(47,19,52078319),(71,49,49):(0,0,0),
        (71,49,361):(16,3,67753223),(179,49,121):(47,16,52718651),
        (179,49,49):(0,0,0),(179,49,361):(16,7,50559515)}
for (r,w,v),wanted in expect.items():
    g=gcd(w,v)
    if (t-s)%g:
        got=(0,0,0)
    else:
        a,m=crt((s-r)*pow(M,-1,w)%w,w,(t-r)*pow(M,-1,v)%v,v)
        lo,hi=(x-r)//M,(x+Y-r)//M
        inds=range(a+m*((lo-a)//m+1),hi+1,m)
        ns=[r+M*j for j in inds if ok(r+M*j-s,w) and ok(r+M*j-t,v)]
        got=(len(inds),len(ns),ns[0] if ns else 0)
    assert got==wanted
    print('tail window',r,w,v,*got)
