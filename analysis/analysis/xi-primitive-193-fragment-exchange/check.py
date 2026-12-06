from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
L = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)

def divisors(d):
    return sorted({r for s in range(1,isqrt(d)+1) if d%s==0
                   for r in (s,d//s)})

@cache
def phi(g,d):
    a = 3**(g*d)-1
    for j in divisors(d)[:-1]:
        a,r = divmod(a,phi(g,j))
        assert r==0
    return a

def odd(n):
    return n//(n&-n)

def blocks(g,ds):
    return prod(odd(phi(g,d)) for d in ds)

aa,r = divmod(
    2*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)),7)
bb0 = 97*blocks(1,(432,816,912,2448,5168,139536))
assert r==0 and A%aa==S%bb0==0 and aa%3 and bb0%3

words_A = [phi(1,d) for d in divisors(69768)]
words_S = [phi(1,d) for d in divisors(139536) if 69768%d]
assert prod(words_A)==2*A//C
assert prod(words_S)==2*S//C

q = gcd(phi(1,16),S//bb0)
r = gcd(phi(1,272),S//bb0)
assert q==3281 and gcd(q,r)==17 and q//17==193
assert all(193%d for d in range(2,isqrt(193)+1))
assert pow(3,8,193)==192 and (S//bb0)%193==0
assert (S//bb0)%193**2
print("isolated primitive prime",193)

def refine(cuts):
    cuts=set(cuts)-{1}
    while True:
        ar=sorted(cuts)
        hit=next(((x,y,q) for i,x in enumerate(ar) for y in ar[:i]
                  if (q:=gcd(x,y))>1),None)
        if hit is None:
            return ar
        x,y,q=hit
        cuts.difference_update((x,y))
        cuts.update({q,x//q,y//q}-{1})

def shelf(P,s,words,expected):
    q=P//s
    inside={gcd(w,s) for w in words}
    outside={gcd(w,q) for w in words}
    atoms=refine(inside|outside)
    for a in atoms:
        for reservoir,pool in ((s,inside),(q,outside)):
            t=a
            while reservoir%t==0:
                pool.add(t)
                t*=a
    inside.add(1)
    outside.add(1)
    values={s//i*o for i in inside for o in outside}
    assert all(P%v==0 and v%3 for v in values)
    got=(len(inside),len(outside),len(atoms),len(values))
    assert got==expected
    print("pools",got)
    return values

left0=shelf(A,aa,words_A,(34,40,64,1355))
right0=shelf(S,bb0,words_S,(8,15,18,120))

def ceil(a,b):
    return -(-a//b)

high=isqrt(2*V//13)
def height_box(pool,whole):
    low=ceil(whole,isqrt(26*V))
    out=set()
    for value in pool:
        # Seed only. The following integer comparisons certify the range.
        j=min(22610,max(0,(low.bit_length()-value.bit_length())*63093//100000))
        z=value*3**j
        while j and z//3>=low:
            j-=1
            z//=3
        while j<22610 and z<low:
            j+=1
            z*=3
        while j<=22610 and low<=z<=high:
            out.add(z)
            j+=1
            z*=3
    assert all(whole%z==0 for z in out)
    return sorted(out)

left,right=height_box(left0,A),height_box(right0,S)
assert (len(left),len(right))==(1377,137)
print("height term boxes",len(left),len(right))

def mark(U,j,p):
    return all((r%p==0)==bool((i&j).bit_count()%2) and r!=0
               for i,e in enumerate(L,1)
               for r in [(U*U-pow(3,e,p*p))%(p*p)])

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]**2+z[1]**2

def merge(rs,m,ss,n):
    k=pow(m,-1,n)
    return [a+m*((b-a)*k%n) for a in rs for b in ss],m*n

targets,M=merge([26*27],26*64,[26*2%3],3)
for j,p in enumerate(F[:5],1):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(L,1))
    targets,M=merge(targets,M,[26%p,-26%p],p)
assert len(set(targets))==32

def term(a,s):
    return (169*(a%M)**2+(s%M)**2)%M

lookup={}
for a in left:
    s=A//a
    lookup.setdefault(term(a,s),[]).append((a,s))

counts=[0]*6
controls=[]
for d in right:
    t=S//d
    key=term(d,t)
    for residue in targets:
        for a,s in lookup.get((residue-key)%M,[]):
            counts[0]+=1
            U,rem=divmod(169*(a*a+d*d)+s*s+t*t,26)
            assert rem==0 and U%3==2 and U%64==27
            if not B*B<U*U<=2*B*B+25:
                continue
            counts[1]+=1
            if not all(mark(U,j,p) for j,p in enumerate(F[:5],1)):
                continue
            counts[2]+=1
            if any((U*U-pow(3,e,p))%p==0 for p in I for e in L):
                continue
            counts[3]+=1
            rows=tuple(p for j,p in enumerate(F,1) if mark(U,j,p))

            # The two conjugacy classes of Gaussian directions of norm 13.
            for r,j in ((3,-2),(3,2)):
                x=r*s-j*t-13*(r*a-j*d)
                y=j*s+r*t-13*(j*a+r*d)
                if x%26 or y%26:
                    continue
                counts[4]+=1
                x//=26
                y//=26
                assert U==B+2*(x*x+y*y)
                pairs=((4,((x,y),(x+r*a-j*d,y+j*a+r*d))),
                       (2,((x+r*a,y+j*a),(x-j*d,y+r*d))))
                for label,pair in pairs:
                    assert norm(mul((2,0),mul(*pair)))==U*U-3**L[label-1]

                g=gcd(a,d)
                m,n=d//g,a//g
                assert S%m==A%n==0
                p,q=(S//m)*n,(A//n)*m
                assert p*q==A*S
                w=isqrt(U*U-B*B-(p-q)**2)
                assert w*w+(p-q)**2==U*U-B*B
                assert w*w+(p+q)**2==U*U-C*C
                print("shared coordinate bits",w.bit_length(),
                      abs(p-q).bit_length(),(p+q).bit_length())
                counts[5]+=int(len(rows)>=6)
                controls.append((a==aa,d==bb0*3**951,j,U%2**32,rows))

assert counts==[1,1,1,1,1,0]
assert controls==[(True,True,-2,174009051,F[:5])]
print("CRT-to-coordinates stages",counts)
print("verified five-or-more",controls)
