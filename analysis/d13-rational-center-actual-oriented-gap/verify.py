from math import gcd, isqrt
B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
Q = 169*A*S
assert 4*Q == 169*(B*B-C*C)
V = isqrt(2*B*B+25)
rmax = isqrt(169*(V*V-B*B))
m = 2*3**22611
a = 5*rmax//8+173
b = a+262144*m-1

def vp(n,p):
    assert n
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

u,v,w=2,1,3**46189
assert gcd(u,v)==1 and u%13 and v%13
assert 13*C*C<2*B
assert u*v*(4*(w+1)**2+169*C*C)<13*B
assert (vp(A,13),vp(S,13))==(1,0)
eligible={}
for orientation in (1,-1):
    U,V=(u,v) if orientation==1 else (v,u)
    D=2*U*V
    N=13*B*(U*U-V*V)
    lo=-(-(N-w*D)//D)
    hi=(N+w*D)//D
    assert hi-lo+1==2*w
    assert (hi-lo+1)*2**18==(b-a+1)*3**23578
    assert (b<lo<=hi<rmax if orientation==1 else -rmax<lo<=hi<-b)
    vals=[]
    for z in (A,S):
        x,rx=divmod(13*U*z,V)
        y,ry=divmod(13*V*(B-z),U)
        if rx or ry:
            continue
        assert x*y==Q and lo<=x-y<=hi
        assert vp(x,13) in (1,2) and x%13**3
        assert vp(y,13) in (1,2) and y%13**3
        vals.append((x,y))
    assert len(vals)==1
    eligible[orientation]=vals[0]
assert eligible[1]==(26*S,13*A//2) and eligible[-1]==eligible[1][::-1]
print("native algebraic gap, both signs; one real integral product-pair control per sign; no native orientation")
print("count 2*3**46189 per sign; magnitude width ratio 3**23578 / 2**18")
