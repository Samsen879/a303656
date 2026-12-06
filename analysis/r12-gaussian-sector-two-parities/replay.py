from math import isqrt

def reps(n):
    return [(x,y) for y in range(0,isqrt(n)+1,4)
            if (x:=isqrt(n-y*y))%2 and x*x+y*y==n]

def parities(A,B):
    out=set()
    for x,y in reps(A):
        for s,t in reps(B):
            for v in {y,-y}:
                for u in {t,-t}:
                    a,b=x-2*v,2*x+v
                    K,J=a*s+b*u,b*s-a*u
                    if K and abs(K)>=2*abs(J):
                        out.add(0)
                    if J and abs(J)>=2*abs(K):
                        out.add(1)
    return out

for U,g,w,want in (
    (364,(1015,1716),(401,4440),{1}),
    (848,(1665,4336),(10215,1876),{0}),
):
    A,B=1+30*U*U,1+150*U*U
    assert reps(A)==[g] and reps(B)==[w]
    assert parities(A,B)==want
    assert isqrt(1+2250*U*U)**2!=1+2250*U*U

A=1+30*1756**2
H,J=5141797,-68775263
assert (H+2)**2+J*J==10*A*H
assert 2*abs(J)<=5*A-2-H
assert 445490952**2+431995005**2==9*A*(5*A-4)
print("two indispensable parity branches and exact coordinate control: PASS")

