"""No dependencies. Actual integer controls for R6 P5 prime-threshold obstruction.
This verifies finite controls only; the density theorem is proved in the note.
"""
from math import gcd,isqrt

def prime(n):
    if n<2:return False
    if n%2==0:return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))

def orbit(a,p):
    out=[];v=1
    while not out or v!=1:
        out.append(v);v=v*a%p
    return out

def first_nonzero_collision(p,both):
    A=orbit(3,p);B=orbit(5,p)
    # Period reduction only after enforcing actual positivity of exponents.
    aa=range(1,len(A)+1) if both else range(len(A))
    bb=range(1,len(B)+1) if both else range(len(B))
    D={pow(5,d,p):d for d in bb}
    candidates=[]
    for c in aa:
        d=D.get((2-pow(3,c,p))%p)
        if d is not None and (c,d)!=(0,0):
            candidates.append((3**c+5**d,c,d))
    if not both:
        candidates += [(3**len(A)+1,len(A),0),(1+5**len(B),0,len(B))]
    return min(candidates)

def rows(n):
    c=0;a=1
    while a+1<n:
        d=0;b=1
        while a+b<n:
            yield c,d,n-a-b
            b*=5;d+=1
        a*=3;c+=1

# A p-retaining source obstruction, but G1 succeeds on the same source.
p=101;r=13*p*282**2;n=r+2
assert prime(p) and prime(13)
assert r==104415012==7896**2+6486**2 and r>p**4
assert first_nonzero_collision(p,True)==(3486785026,20,4)
rr=list(rows(n));dual=[(c,d,R) for c,d,R in rr if c and d]
assert len(dual)==176 and all(R%p for c,d,R in dual)
R=n-3-25;h=gcd(r,R)
assert R==104414986 and h==26 and 1<h<min(r,R)
assert r//h==2*p*141**2 # explicit check, not used as norm input

# Both retained split primes inaccessible on one true source row.
p,q,u=1009,1013,2**27
assert prime(p) and prime(q)
r=u*p*q;n=r+2
assert r==137186221490176==5300224**2+10444800**2
assert first_nonzero_collision(p,False)==(30903227142208754196179675006654,66,37)
assert first_nonzero_collision(q,False)==(205891132097774,30,5)
assert n<first_nonzero_collision(p,False)[0]
assert n<first_nonzero_collision(q,False)[0]
rr=list(rows(n));others=[R for c,d,R in rr if (c,d)!=(0,0)]
assert len(rr)==629
assert all(u%gcd(r,R)==0 for R in others)
assert sorted({gcd(r,R) for R in others})==[2,4,8,16,32,64,128,256,512,32768]
# Independent same-target P1 positive certificate; partner conditions are not used.
P=17148277686269
assert P%4==1 and prime(P)
assert n-1-25==8*P==10028066**2+6051786**2
print('PASS: exact collision periods, real positive residuals, proper G1 rescue, and whole-target P1 control')
print('high target labels / distinct residuals:',len(rr),len({R for c,d,R in rr}))
