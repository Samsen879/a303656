exec(open(__file__.replace('check_cayley.py','check_torus.py')).read())

N=50000
H=power((39480499,2496966),N)
assert norm(H)==1
z=2*H[0]%R
l=2*(250*A-C)%R
nu=norm(left)
K=(z*z-4)*(l*l-4*nu)%R
Xc=ratio(7,25044)
p0,p1=mul(Xc,inv(H)),mul(Xc,H)
assert (p0,p1)==(ratio(7,44),ratio(7,50044))
T=add(mul(left,Xc),mul(right,inv(Xc)))
assert T[1]==0
W=(2*T[0]+l*z)%R
assert (W*W-K-4*250**2*read(p0)[0]*read(p1)[0])%R==0
assert jacobi((W*W-K)%R,R)==-1
for idx,n in enumerate((44,50044)):
    X=ratio(7,n)
    assert gcd(norm(sub(X,xr)),R)==1
    assert jacobi(value(7,n,R),R)==(1,-1)[idx]
    assert jacobi(read(X)[0],R)==(1,-1)[idx]
    for p in (2,5,7,31,59,103):
        y=value(7,n,p**12)
        v=0
        assert y
        while y%p==0:
            v+=1; y//=p
        assert v%2==0 and (y%8==1 if p==2 else pow(y,(p-1)//2,p)==1)
for j,n in ((7,0),(7,1064),(9,9)):
    assert gcd(read(p1)[0]-read(ratio(j,n))[0],R)==1
print("native paired Cayley norm and endpoint Jacobi +1, -1 verified")
