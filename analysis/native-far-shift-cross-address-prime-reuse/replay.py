from math import gcd, isqrt, prod

X = 10**12
s, t = 3**3 + 5, 3**11 + 5**9
w = (t-s)//4
c, W, D, C, d = 17, 15120, 3146351, 2827440, 1399
e = (82231, 102427, 122623, 142819)
v = (82231, 7879, 2609, 569)
a, b = 204742197, 204816885
lo, hi, k = a-1000, b+1000, b-a
A = ((109589,172517),(118369,141829),(133633,165553),(143509,179833))
B = ((117329,179897),(152729,189389),(147229,161461),(143291,195047))
alt = ((121013,141941),(114041,148913))

def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))

def gate(n):
    return X<n<=2*X and n%216==4 and all(
        (n-l)%16==4 and gcd(n-l,35)==1 for l in (s,t))

def root(i,p):
    return -(D*e[i]+w)*pow(C*e[i],-1,p)%p

def lift(i,p,q):
    x, y = root(i,p), (root(i,q)-k)%q
    assert p*q>hi-lo
    z = x+p*((y-x)*pow(p,-1,q)%q)
    z = lo+1+(z-lo-1)%(p*q)
    return z if z<=hi-k else None

def hit(i,z,p,r):
    assert D==(20**2+43**2)*d and gcd(D,w)==1
    E = e[i]
    assert prime(v[i]) and E%v[i]==0 and v[i]**80>X
    assert prime(p) and prime(r) and E<p<r and gcd(p*r,c*w)==1
    assert (D*E+w)%(11*c)==0 and gate(4*D*E+t)
    assert (d*E)**3>X**2 and (d*E)**10<=X**7
    assert ((D*E+w)//c-p*r)%W==0
    assert gate(4*c*p*r+s) and 8*c*p*r>2*X-s and p%4==r%4
    U, V = (D*E+w)//c, C*E//c
    F = (U+V*z)//gcd(U,V)
    assert F%p==0
    return F//p

for z, rows in ((a,A),(b,B)):
    assert len(set(sum(rows,())))==8
    u = [hit(i,z,*row) for i,row in enumerate(rows)]
    assert all(gcd(u[i],u[j])==1 and abs(u[i]-u[j])>2
               for i in range(4) for j in range(i+1,4))
    assert all(64*hi<=p*q<128*lo
               for p,r in rows[:2] for q,vv in rows[2:])
    print(z,prod(p for p,r in rows)%4)

P = [(A[i][0],B[i][0]) for i in range(4)]
assert k<min(min(pair) for pair in P)
assert len(set(sum(P,())))==8 and all(abs(p-q)>200 for p,q in P)
assert all(lift(i,*pair)==a for i,pair in enumerate(P))
z = lift(0,alt[0][0],alt[1][0])
assert z==a+77 and abs(alt[0][0]-alt[1][0])>200
for zz,row in zip((z,z+k),alt):
    hit(0,zz,*row)
    assert all(64*hi<=row[0]*q<128*lo
               for q in (A[2][0],A[3][0],B[2][0],B[3][0]))
assert abs(w)*(max(e)-min(e))<C*min(e)**2
assert len({*sum(P[1:],()),alt[0][0],alt[1][0]})==8
print(k,z,lift(1,*P[1]),int(z==lift(1,*P[1])))
