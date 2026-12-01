from math import isqrt
def mul(x,y,D,m):
 a,b=x;c,d=y
 return ((a*c+D*b*d)%m,(a*d+b*c)%m) if m else (a*c+D*b*d,a*d+b*c)
g=(1,0)
for _ in range(5):g=mul(g,(19,6),10,0)
assert g==(39480499,12484830) and g[1]%5==0
assert all(isqrt(1+10*h*h)**2 != 1+10*h*h for h in range(1,6))
G=(g[0],g[1]//5)
cycle=[(1,0)]
for _ in range(4):cycle.append(mul(cycle[-1],G,250,19))
assert cycle==[(1,0),(0,5),(18,0),(0,14),(1,0)]
assert {z*z%19 for _,z in cycle}=={0,6}
squares={b*b%19 for b in range(19)}
assert not {8,10}&squares
z,b=5108,371025
assert b*b-5276*z*z==-68639
assert 100*z**4+36*z*z+5==260916378**2+b*b
assert (3*3-250*z*z-1)%19==0
assert not isqrt(250*z*z+1)**2==250*z*z+1
print('PASS: k=264 chart, real norm seed, raw mod-19 control and exact full Pell-orbit exclusion')
