from math import isqrt

# 2-rank, prime, z, x, y, square root of 620(x+1)
rows = (
    (0,15468751,13785626,5486381,10057104,4462485),
    (2,96187499,69842352,43100716,33577586,76264568),
    (3,91367,25725,1921,71328,65377),
    (4,483407,288610,406907,32253,203032),
    (5,190367,50519,83115,150962,185155),
    (6,744767,65192,628682,453220,721685),
    (7,2867327,297932,1871473,2598790,2024339),
)
for a,r,z,x,y,v in rows:
    assert all(r%d for d in range(2,isqrt(r)+1))
    assert r%4==3 and r%11==1
    chi = 1 if a==0 else -1
    assert pow(10,(r-1)//2,r)==chi%r and (r-chi)%9==0
    if a in (0,2):
        assert (r-chi)%5**6==0
    if a:
        assert (r+1)%2**a==0 and (r+1)%2**(a+1)!=0
    assert (100*z*z+36*z+5)%r==0
    assert (x*x-1-250*z)%r==0 and (y*y-25*z)%r==0
    assert (v*v-620*(x+1))%r==0 and v%r!=0
print("PASS seven signed-root witnesses")

