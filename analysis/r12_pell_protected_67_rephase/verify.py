from math import isqrt, lcm
from runpy import run_path

v = run_path("verify47.py")
D,d,n,T = (v[k] for k in ("D","d","n","T"))
pw,raw,rows = (v[k] for k in ("pw","raw","rows"))
p = 67
N = 30*lcm(p**3, *(q*q for _,_,q,_ in rows))

s = isqrt(d)
m,Q,a = 0,1,s
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = Q*a-m
    Q,r = divmod(d-m*m,Q)
    assert r==0 and Q>0
    a = (s+m)//Q
    assert ((m,Q)==(s,1)) == (j==150877)
x,y = pw((x,y),3,d,N)
assert y%30==0 and D==900*d
g = x,y//30

def F(k,c,e,q):
    return raw(pw(g,k,D,q),c,e,q)

assert pw(g,4*T,D,67**2)==(1,0)
assert F(n,2,85,67**2)==268 and F(n,1,9,67**2)==2345

S,r = divmod(T,67)
assert r==0 and S%(v["H"]*v["L"])==0
for c,e,q,res in rows:
    if q!=67:
        assert pw(g,4*S,D,q*q)==(1,0)
        assert F(n+66*S,c,e,q*q)==q*res
assert pw(g,4*67*T,D,67**3)==(1,0)
assert F(n+66*S,2,85,67**2)==67
assert all(F(n+66*S+j*67*T,1,9,67**3)==42*67**2 for j in range(4))

# #213 的原冻结类，单独使用 D=250。
R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499,2496966)
assert pw(beta,4*M,250,67**2)==(1,0)
assert raw(pw(beta,R,250,67**2),1,9,67**2)==9
print("original v67=1; rephase v67=2; #213 v67=0")
