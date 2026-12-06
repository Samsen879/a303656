m=761
def mul(a,b):
 x,y=a; z,w=b
 return ((x*z-11*y*w)%m,(x*w+y*z)%m)
t=(-178 % m,40); a,b=(2,0),t
for _ in range(2,241):
 c=mul(t,b); a,b=b,((c[0]-a[0])%m,(c[1]-a[1])%m)
assert b==(224,318),b
print("PASS Dickson D_240 coefficient control mod 761", b)
