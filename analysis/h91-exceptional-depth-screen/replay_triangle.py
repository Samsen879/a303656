from pathlib import Path
f=Path(__file__).resolve().with_name("replay_escape.py")
exec(compile(f.read_bytes(),str(f),"exec"))
n_even=ne
def vv(n,m):
    return phase(j,n,m)[1]
ne = n_even
Dstar = D*109*2399
protected = (3,7,11,23,47,2399,4799)
assert all(power(B(z),Dstar,z)==(1,0) for z in protected)
assert [vv(ne,z) for z in protected]==[2,5,4,2,12,2073,665]
assert power(B(p**3),Dstar,p**3)==power(B(q**3),Dstar,q**3)==(1,0)

r,h = 619,73043
assert all(z%4==3 and all(z%d for d in range(2,isqrt(z)+1))
           for z in (r,h))
assert power(B(h),59*r,h)==(1,0)
assert all(power(B(h),i,h)!=(1,0) for i in (59,r))
assert power(B(h*h),59*r,h*h)==(1,9466*h)
H,K = 31*Dstar,59*31*Dstar
assert gcd(K,r*h)==1 and H%124==0
assert (vv(ne+H,r*r)-vv(ne,r*r))%(r*r)==60*r
assert -323*pow(60,-1,r)%r==170

na = ne+14999*H
assert power(B(h),K,h)!=(1,0) and power(B(h),r*K,h)==(1,0)
assert [k for k in range(r) if vv(na+K*k,h)==0]==[0]
assert vv(na,r*r)==237*r and vv(na,h*h)==43585*h
assert (vv(na+r*K,h*h)-vv(na,h*h))%(h*h)==15600*h
kb = (170-14999)*pow(59,-1,r)%r
assert kb==567
nb = na+kb*K
assert vv(nb,r**3)==302*r*r and vv(nb,h)==35873
assert [vv(nb,z**3) for z in (p,q)]==[182*p*p,687*q*q]
assert tuple(residue(j,nb,m)[0] for m in mods)==vals

def factor(n):
    out=[]
    t=2
    while t*t<=n:
        k=0
        while n%t==0:n//=t;k+=1
        if k:out.append((t,k))
        t+=1 if t==2 else 2
    if n>1:out.append((n,1))
    return out
inert={r for r,e in factor(Dstar) if r%4==3}
assert inert<=set(protected)|{p,q,31}
assert vv(ne,31)!=0 and vv(ne,23)!=0
a,b=pair(j,ne,31)
x,y=a,5*b
u,v=mul((x,y),power(B(31),Dstar,31),31)
scale=u*pow(x,-1,31)%31
assert scale and v==scale*y%31
print("PASS finite-clock exact overlapping address and protected support",sorted(inert))
