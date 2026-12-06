from fractions import Fraction as F
M,a,X=148176,436,2**53
s,t=3**5+5**3,3**7+5**5
assert (s,t)==(368,5312) and (t-s)%103==0 and (t-s)%103**2
p,q=11,103
def hit(x,z,p):
    return (x-z)%p==0 and (x-z)%(p*p)!=0
assert all((hit(r,s,q) or hit(r,t,q))==(r%q==s%q) for r in range(q*q))
def crt(r,m):
    row=a+M*((r-a)*pow(M,-1,m)%m)
    D=m*M
    return (2*X-row)//D-(X-row)//D
cnt={(u,v):0 for u in (0,1) for v in (0,1)}
for c in range(121):
    for d in range(103):
        rr=c+121*((d-c)*pow(121,-1,103)%103)
        cnt[int(hit(c,s,p)),int(d==s%103)]+=crt(rr,121*103)
x,y=F(10,121),F(1,103)
g,h=x/(1-x),y/(1-y)
G=1+h+g*h
amp=lambda u,v:(1+h*(1-v/y)+g*h*(1-u/x)*(1-v/y))/G
assert amp(0,0)==1 and amp(1,0)==F(11322,11443)
assert 1/G==F(11322,11443)<1-y
while_wrong = sum(n*amp(*k)**2 for k,n in cnt.items())
true = sum(cnt[(u,0)] for u in (0,1))
assert true==60197000313 and while_wrong//1==60144394352
for i,n in enumerate((9023567076927076,9023744712834868)):
    assert X<n<=2*X and n%M==a and int(hit(n,s,p))==i and n%q!=s%q
assert 9023567076927076-s==212**2+94992458**2
assert 9023567076927076-t==200**2+94992458**2
assert (2*x+4)/(1-2*x)==F(504,101)<5
print("native support minimum mean",1-y,"false centered",1/G)
print("literal window minimum",true,"false centered floor",while_wrong//1)
print("true-pair control; separate V=0,U=1 native amplitude:",amp(1,0))
print("uniform local L1 ceiling",F(504,101))
