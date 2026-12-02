from math import isqrt
w=145136801226917022041956472894336429954
def mult(x,y,D,p=None):
    a,b=x;c,d=y
    z=(a*c+D*b*d,a*d+b*c)
    return z if p is None else tuple(v%p for v in z)
u=(19,6)
for k in range(1,6):
    assert isqrt(1+10*k*k)**2!=1+10*k*k
a,b=1,0
for i in range(5):
    assert (b%5==0)==(i==0)
    a,b=mult((a,b),u,10)
assert a==39480499 and b//5==2496966 and b%5==0
beta=(a,b//5)
assert beta[0]**2-250*beta[1]**2==1
def points(p,L):
    t=(1,0); arr=[]
    for i in range(L):
        arr.append(t)
        t=mult(t,beta,250,p)
        assert (t==(1,0))==(i+1==L)
    assert arr[L//2]==(p-1,0)
    return arr
def residue(a,b,W,p):
    r=a*b+W
    return (11*r*r+(200*b*b+36)*r-16)%p
t59,t103=points(59,4),points(103,8)
rs59=[residue(a,b,w,59) for a,b in t59]
rs103=[residue(a,b,w,103) for a,b in t103]
assert rs59[::2]==[18,18] and rs103[1::2]==[10,85,10,85]
assert pow(18,29,59)==58
assert all(pow(x,51,103)==102 for x in (10,85))
assert all(pow(residue(a,-b,w,103),51,103)==102 for a,b in t103[1::2])
gates=[]
for p,L,r,ts in [(59,4,0,t59),(103,8,1,t103)]:
    gates.append({W for W in range(p) if all(pow(residue(a,b,W,p),(p-1)//2,p)==p-1 for a,b in ts[r::2])})
assert w%6077==1179
assert w%59 in gates[0] and w%103 in gates[1]
print(rs59,rs103,len(gates[0]),len(gates[1]),"all original integral-tau indices excluded")
all_bad=lambda W: all(any(pow(residue(*ts[i],W,p),(p-1)//2,p)==p-1 for p,ts in [(59,t59),(103,t103)]) for i in range(4))
assert sum(map(all_bad,range(6077)))==2352
print("Reusable offset classes: 2352")
