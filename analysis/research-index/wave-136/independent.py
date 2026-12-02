"""Independent modular Newton lift, finite-field square classes and native counts."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction
from hashlib import sha256
from itertools import product
from json import dumps
from math import isqrt
from pathlib import Path

def data(pr, names):
    return {target.id:literal_eval(node.value)
            for node in parse(Path(f'sources/{pr}/check.py').read_text()).body
            if isinstance(node,Assign)
            for target in node.targets if isinstance(target,Name) and target.id in names}

def mul(a,b):
    return [sum(a[i]*b[n-i] for i in range(max(0,n-len(b)+1),min(n+1,len(a))))
            for n in range(len(a)+len(b)-1)]

def linear(*terms):
    return [sum(s*f[i] for s,f in terms if i<len(f))
            for i in range(max(len(f) for _,f in terms))]

def shift(f,t):
    answer=[f[-1]]
    for c in f[-2::-1]:
        answer=linear((1,mul(answer,[t,1])),(1,[c]))
    return answer

def ord2(n):
    return (n&-n).bit_length()-1 if n else 10000

# Solve over a power of two using smallest-valuation pivots and independent
# row and column operations. Keep the column transform for actual coordinates.
def diagonalize(rows,bits,rhs=None):
    m=1<<bits
    a=[[x%m for x in row] for row in rows]
    n=len(a)
    v=[[int(i==j) for j in range(n)] for i in range(n)]
    b=None if rhs is None else [x%m for x in rhs]
    orders=[]
    for k in range(n):
        e,i,j=min((ord2(a[i][j]),i,j) for i in range(k,n) for j in range(k,n))
        if e>=bits:
            return orders+[bits]*(n-k),None
        orders.append(e)
        a[k],a[i]=a[i],a[k]
        if b is not None:
            b[k],b[i]=b[i],b[k]
        for table in (a,v):
            for row in table:
                row[k],row[j]=row[j],row[k]
        pivot=a[k][k]
        unit_inverse=pow(pivot>>e,-1,m)
        for i in range(k+1,n):
            factor=(a[i][k]>>e)*unit_inverse%m
            a[i]=[(x-factor*y)%m for x,y in zip(a[i],a[k])]
            if b is not None:
                b[i]=(b[i]-factor*b[k])%m
        for j in range(k+1,n):
            factor=(a[k][j]>>e)*unit_inverse%m
            a[k][j]=(a[k][j]-factor*pivot)%m
            for row in v:
                row[j]=(row[j]-factor*row[k])%m
    if b is None:
        return orders,None
    z=[]
    for i,e in enumerate(orders):
        assert b[i]%(1<<e)==0
        z.append(((b[i]>>e)*pow(a[i][i]>>e,-1,m))%(m>>e))
    solution=[sum(t*x for t,x in zip(row,z))%m for row in v]
    assert all((sum(x*y for x,y in zip(row,solution))-r)%m==0 for row,r in zip(rows,rhs))
    return orders,solution

fixture=data(1655,{'J','K','P','Q','D'})
assert fixture['J']==data(1658,{'J'})['J']
Fdata=data(1651,set('UVWZ'))
J=linear((1,mul(Fdata['U'],Fdata['U'])),(1,mul(Fdata['V'],Fdata['V'])),
         (1,[0]+mul(Fdata['W'],Fdata['W'])),(1,[0]+mul(Fdata['Z'],Fdata['Z'])))
assert J==fixture['J']
K,P,Q,D=(fixture[k] for k in ('K','P','Q','D'))
t=5**10
G=[3**540-3**113+7986363]+[0]*19+[-1]+[0]*6+[1]
F=mul(shift(J,-t),G)
Fd=mul(J,shift(G,t))
d=[-t,1]
assert D[-1]%128==K%128!=(-K)%128 and J[-1]==K*K
assert (P[-1]**2+Q[-1]**2)%2==1
assert Fd[0]!=0
def columns_matrix(columns):
    n=len(columns)
    return [[col[j] if j<len(col) else 0 for col in columns] for j in range(n)]
def sylvester(a,b):
    return columns_matrix([[0]*i+f for f,n in ((a,len(b)-1),(b,len(a)-1)) for i in range(n)])
def jacobian():
    return columns_matrix([[0]*i+[2*x for x in f]
                           for f,n in ((P,16),(Q,17)) for i in range(n)]
                          +[[0]*16+[2*x for x in mul(d,D)]])

for at_end in (False,True):
    for a,b in ((P,Q),(linear((1,mul(P,P)),(1,mul(Q,Q))),D)):
        orders,_=diagonalize(sylvester(a,b),8)
        assert sum(orders)==2
    if at_end:
        break
    bits=56
    m=1<<bits
    history=[]
    slots=[(P,i) for i in range(16)]+[(Q,i) for i in range(17)]+[(D,16)]
    for _ in range(10):
        r=linear((1,mul(P,P)),(1,mul(Q,Q)),(1,mul(d,mul(D,D))),(-1,F))
        depth=min(bits,min(map(ord2,r)))
        history.append(depth)
        if depth>=44:
            break
        orders,step=diagonalize(jacobian(),bits,[-x for x in r])
        assert orders==[1]*32+[2,4]
        assert min(map(ord2,step))>=depth-4
        for (a,i),z in zip(slots,step):
            a[i]=(a[i]+z)%m
    assert history[:3]==[11,16,26] and history[-1]>=44
print('1655 actual Jacobian exponents 1x32,2,4; Newton depths:',history)

# Gaussian arithmetic encoded as pairs. Reduce via Horner in the quotient.
m=1<<32
def cm(u,v):
    a,b=u
    c,d=v
    return ((a*c-b*d)%m,(a*d+b*c)%m)
def plus(u,v):
    return tuple((x+y)%m for x,y in zip(u,v))
ap=(P[-1],Q[-1])
inv=pow(ap[0]**2+ap[1]**2,-1,m)
monic=[cm((x,y),(ap[0]*inv,-ap[1]*inv)) for x,y in zip(P,Q)]
assert monic[-1]==(1,0) and D[-1]%m==K%m
def rem_horner(vals):
    r=[(0,0)]*16
    for c in reversed(vals):
        lead=r[-1]
        r=[c]+r[:-1]
        r=[plus(x,cm(lead,(-u,-v))) for x,(u,v) in zip(r,monic)]
    return r
mumford_v=rem_horner([(0,x%m) for x in mul(d,D)])
sq=[(0,0)]*31
for i,a in enumerate(mumford_v):
    for j,b in enumerate(mumford_v):
        sq[i+j]=plus(sq[i+j],cm(a,b))
def gadd_polys(a,b):
    return [plus(a[i] if i<len(a) else (0,0),b[i] if i<len(b) else (0,0))
            for i in range(max(len(a),len(b)))]
assert rem_horner(gadd_polys(sq,[(x%m,0) for x in mul(d,F)]))==[(0,0)]*16
digest=sha256(','.join(str(x) for f in (monic,mumford_v) for pair in f for x in pair).encode()).hexdigest()
assert digest=='df31943933baf56a0f51de8cf52db6a3374756047a717e697e45de112cd63b3b'
assert [a%8 for a in (-3,3)]==[5,3]
print('1655 independent mod-2^32 divisor checksum:',digest)
print('dyadic-data '+dumps({'modulus':m,'P':[x%m for x in P],'Q':[x%m for x in Q],
                           'D':[x%m for x in D],'mumford_u':monic,'mumford_v':mumford_v},
                          separators=(',',':')))

def trim(f,p):
    a=[x%p for x in f]
    while a and not a[-1]:
        a.pop()
    return a

def divrem(a,b,p):
    a=trim(a,p)
    b=trim(b,p)
    out=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b)
        x=a[-1]*pow(b[-1],-1,p)%p
        out[k]=x
        a[k:]=[(u-x*v)%p for u,v in zip(a[k:],b)]
        a=trim(a,p)
    return out,a

def pgcd(a,b,p):
    while b:
        a,b=b,divrem(a,b,p)[1]
    return a

def ppower(a,k,f,p):
    out=[1]
    for bit in bin(k)[2:]:
        out=divrem(mul(out,out),f,p)[1]
        if bit=='1':
            out=divrem(mul(out,a),f,p)[1]
    return out

def degrees(f,p):
    rem=trim(f,p)
    der=[i*x%p for i,x in enumerate(rem) if i]
    assert len(pgcd(rem,trim(der,p),p))==1
    out=[]
    for d in range(1,len(f)):
        if len(rem)-1<2*d:
            if len(rem)>1:
                out.append(len(rem)-1)
            return out
        h=ppower([0,1],p**d,rem,p)
        block=pgcd(rem,trim(linear((1,h),(-1,[0,1])),p),p)
        assert (len(block)-1)%d==0
        out.extend([d]*((len(block)-1)//d))
        rem,remainder=divrem(rem,block,p)
        assert not remainder
    return out

assert degrees(G,2)==[8,19] and degrees(G,5)==[10,17] and degrees(J,73)==[6]
assert len(pgcd(trim([0]+Fd,11),trim([i*x for i,x in enumerate([0]+Fd) if i],11),11))==1
assert Fd[0]%11 and Fd[-1]%11
for f,wanted in (([8,1],(False,False)),([2,2,0,1],(True,False))):
    p=11
    n=len(f)-1
    assert not divrem(shift(G,t),f,p)[1]
    if n==3:
        assert all(sum(a*x**i for i,a in enumerate(f))%p for x in range(p))
    # Independent exhaustive square test in fields of sizes 11 and 11^3.
    squares={tuple(divrem(mul(z,z),f,p)[1]) for z in product(range(p),repeat=n)}
    values=[divrem([a*pow(J[0],-1,p) for a in J],f,p)[1],divrem([0,-Fd[0]],f,p)[1]]
    assert all(values)
    assert tuple(tuple(x) in squares for x in values)==wanted
    print('1658 mod-11 factor and square flags',f,wanted)

# Independent true Boolean native check by an odd-valuation sieve on integers.
Y=65537
def primes_to(n):
    sieve=bytearray(b'\x01')*(n+1)
    sieve[:2]=b'\x00\x00'
    for i in range(2,isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i]=b'\x00'*((n-i*i)//i+1)
    return [p for p in range(2,n+1) if sieve[p]]
def odd_v(m,p):
    result=False
    while m%p==0:
        m//=p
        result=not result
    return result
actual=bytearray(b'\x01')*(Y+1)
for p in primes_to(Y):
    if p%4==3:
        for m in range(p,Y+1,p):
            if odd_v(m,p):
                actual[m]=0
tags=[3**c+5**d for c in range(11) for d in range(8) if 3**c+5**d<=Y]
assert len(tags)==76
old_d=[d for d in range(18) if (17-pow(5,d,27))%9 not in (3,6)]
assert len(old_d)==12 and [d for d in old_d if pow(5,d,27)==17]==[3]
assert all(any((r-pow(3,c,8)-pow(5,d,8))%8==a for a in (1,5))==(c%2==0)
           for r,c,d in product((71,179),range(2),range(2)))
assert next(j for j in range(1,7) if pow(3,j,7)==1)==6
assert next(j for j in range(1,23) if pow(3,j,23)==1)==11
Q={n*n%11 for n in range(1,11)}
assert Q=={pow(3,2*k,11) for k in range(5)}=={pow(5,18*k,11) for k in range(5)}
pairs=[sum((x+y)%11==t for x,y in product(Q,repeat=2)) for t in range(11)]
assert pairs==[0,2,3,2,2,2,3,3,3,2,3]
W=Fraction(1,3)*Fraction(7,8)*Fraction(23,24)
T=(11*Fraction(4,3)+Fraction(1,3))/18
assert (W,T,T/W,T/Fraction(19,99))==(Fraction(161,576),Fraction(5,6),Fraction(480,161),Fraction(165,38))
bad={3,6,12,15,21,24}
for r in (71,179):
    assert r%27==17 and r%8 in (3,7)
    stats=[[0,0,0] for _ in range(11)]
    for m in range(1,Y):
        for s in tags:
            n=m+s
            if 2*n<=Y or n>Y or n%216!=r:
                continue
            if m%8 in (1,5) and m%27 not in bad and not (odd_v(m,7) or odd_v(m,23)):
                w=min(Y,2*(Y-s))
                z=stats[n%11]
                z[0]+=w
                z[1]+=w*actual[m]
                z[2]+=w*odd_v(m,11)
            else:
                assert not actual[m]
    want={71:[[18606590,13469252,0],[18881664,12761271,1441814],[18701486,11899775,2123132]],
          179:[[18660849,13470500,0],[17389746,11413153,1376277],[18555227,11622442,2188669]]}
    assert stats[:3]==want[r]
    print('1657 all eleven subcells',r,stats)
