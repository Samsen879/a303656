from runpy import run_path

def norm_coeff(P, Q):
    out = [0]*5
    for f in (P,Q):
        for i,x in enumerate(f):
            for j,y in enumerate(f):
                out[i+j] += x*y
    return out

for D,b,P,Q in (
    (600,3,(1,520,24000),(1,-160,48000)),
    (1200,-3,(1,-560,-96000),(1,920,-48000)),
):
    assert b*b-10 == -1 and D == 100*(9-b)
    assert norm_coeff(P,Q) == [2,720,8000+720*D,16000*D,8000*D*D]

assert 49**2-600*2**2 == 1
assert 500*196**4+180*196**2+2 == 386081**2+767361**2
a,b = 1,0
for _ in range(12):
    a,b = (49*a+1200*b)%84,(2*a+49*b)%84
assert (a,b)==(1,0)

p = 4259
roots = (933,3496)
assert all((1000*q*q+360*q+73)%p == 0 for q in roots)
assert [pow(q,(p-1)//2,p) for q in roots] == [p-1,1]
v = [(1+D*3496)%p for D in (250,600,1200)]
assert v == [906,2173,86]
assert [pow(x,(p-1)//2,p) for x in v] == [1,p-1,p-1]

# 与 #213 冻结的 verify_nine.py 同目录运行。
s = run_path("verify_nine.py")
y,w = s["power"](s["R"],p*p)
Z = 2*y*w % (p*p)
assert Z*Z%p == 3496 and s["power"](s["M"],p*p)==(1,0)
assert (2*(500*Z**4+180*Z*Z)+73)%(p*p) == p*4017
