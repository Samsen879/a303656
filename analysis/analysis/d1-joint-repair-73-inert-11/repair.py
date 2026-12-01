from pathlib import Path
import re,sys

argv=sys.argv
sys.argv=["joint.py","focus"]
src=Path("joint.py").read_text()
exec(re.split(r'^if (?:mode|MODE)\s*==\s*"controls":',src,
              maxsplit=1,flags=re.M)[0])
sys.argv=argv

U,a,d,profile,bad=certify(2,37613,81648,34662954333)
s,t=A//a,S//d
assert U%2**32==318189851 and profile==(1181,29,5501,53,956353)
assert bad==(11,) and U%121==18
assert all((U*U-pow(3,E[i],121))%121==55 for i in (0,4))

mode=sys.argv[1]
mods=(P0,5501,1181,73)
M=384*prod(mods)
ALL=384*11*prod(F)
keys,m=[310],384
for p in mods:
    keys,m=crt(keys,m,[-2,2],p)
assert m==M and len(keys)==16

def traces(x,y,u,v):
    return (x*x+y*y)%11,(u*u+v*v)%11

def inert11(L,R):
    return ((L+R)*6)%11 in (0,2,3,8,9)

def clock():
    for p,n in ((5501,22),(1181,10),(P0,34)):
        L=(a*a+s*s)%p
        D,T=d*d%p,t*t%p
        w=1
        good=[]
        for i in range(n):
            v=(L+D*w+T*pow(w,-1,p))%p
            if v in (2,p-2):
                good.append(i)
            w=w*9%p
            assert (w==1)==(i==n-1)
        assert good==[0]
        print("clock",p,n,good)
    assert all(dd*dd+(S//dd)**2+2*A>2*V for dd in (d//3,3*d))

es=active[:36]
HH=[es[::2],es[1::2]]
G0=prod(q**e for q,e in es)
K0=a//gcd(a,G0)
K0//=gcd(K0,P0*P1)
Ks=[K0*j for j in (1,P0,P1,P0*P1)]

def evaluate(i,l,r,dc):
    aa=Ks[i]*product_at(HH[0],l)*product_at(HH[1],r)
    dd=seed(right,dc)
    ss,tt=A//aa,S//dd
    assert aa*ss==A and dd*tt==S and (ss-aa)%2==(tt-dd)%2==0
    x,y=(ss-aa)//2,(tt-dd)//2
    UU=B+2*(x*x+y*y)
    assert 2*UU==aa*aa+ss*ss+dd*dd+tt*tt and (UU%64,UU%3)==(27,2)
    assert all(UU%p in (1,p-1) for p in mods)
    if not B<UU<=V:
        return None
    assert sum(q*q for q in twice_mul(x,y,x+aa,y+dd))==UU*UU-B*B
    assert sum(q*q for q in twice_mul(x+aa,y,x,y+dd))==UU*UU-C*C
    full=tuple(p for j,p in enumerate(F,1) if row(UU,j,p))
    bad=tuple(p for p in I if any((UU*UU-pow(3,e,p))%p==0 for e in E))
    tr=traces(aa,ss,dd,tt)
    assert inert11(*tr)==(11 not in bad)
    return UU,aa,dd,full,bad,tr

if mode=="controls":
    clock()
    goal=(73,1181,5501,P0)
    for i,l,r,dc,tag,h,tr,full,bad in (
        (0,34275,335672,30179941721,821490395,12879,(5,10),goal,()),
        (0,202425,77859,33690027440,956629147,16067,(5,6),goal,()),
        (1,197024,303770,30799414210,444167003,11086,(8,10),goal,()),
        (2,123609,38988,34833123930,2399319451,13665,(7,10),goal,()),
        (0,42249,186201,35561490786,378435099,11892,(7,6),goal,(11,)),
        (0,2360,386318,30904984583,1038281819,17400,(7,10),
         (73,1181,5501,53,P0),(19,)),
    ):
        UU,aa,dd,ff,bb,tt=evaluate(i,l,r,dc)
        assert (UU%2**32,tt,ff,bb)==(tag,tr,full,bad)
        assert 10000*(25+UU*UU)//(25+B*B)==h
        assert aa not in (a,s) and dd not in (d,t)
        print(tag,tt,bb,tuple(UU%(p*p) for p in goal))
    raise SystemExit

plus=plus_records()
assert len(plus)==435899
if mode=="lock":
    clock()
    L={p:(a*a+s*s)%p for p in mods[:-1]}
    found=[dc for dc,R in plus.items()
           if all((R+l)%p in (2,p-2) for p,l in L.items())]
    assert sorted(found)==[34662954333,36465101474]
    assert {seed(right,c) for c in found}=={d,t}
    print("locked",found)
    raise SystemExit

assert mode=="full"
count=prod(e+1 for _,e in right[0])*(N+1)
assert right[1]==1 and prod(q**e for q,e in right[0])==S//C
unique={}
for dc,R in plus.items():
    dc=min(dc,count-1-dc)
    assert dc not in unique or unique[dc]==R
    unique[dc]=R
assert len(unique)==217958

bot,top=window(A,S)
lines=[f"{M} {len(unique)} {len(keys)}"," ".join(map(str,keys))]
lines.extend(f"{R%M} {dc}" for dc,R in unique.items())
for side in HH:
    lines.append(str(len(side)))
    for q,e in reversed(side):
        lo,hi=logs(q)
        lines.append(f"{e} {pow(q,2,M)} {lo} {hi}")
lines.append("4")
for k in Ks:
    j,rem=divmod(A,k*G0)
    assert not rem and val(k,2)==1 and k%3
    lo,hi=logs(ceil(bot,k))[0],logs(top//k)[1]
    lines.append(f"{pow(k,2,M)} {pow(j,2,M)} {lo} {hi}")

cp=run(["./fold"],input="\n".join(lines)+"\n",capture_output=True,
       text=True,check=True)
sizes=[tuple(map(int,x.split())) for x in cp.stderr.splitlines()]
assert sizes==[(0,417556105,13),(1,401810008,6),
               (2,399261948,5),(3,378199007,2)]
print("join",sizes)
cnt=Counter()
for line in cp.stdout.splitlines():
    i,l,r,dc=map(int,line.split())
    hit=evaluate(i,l,r,dc)
    if hit is None:
        cnt["height rejected"]+=1
        continue
    UU,aa,dd,full,bad,tr=hit
    cnt["height"]+=1
    if set(mods)<=set(full):
        cnt["four physical"]+=1
        if 11 not in bad:
            cnt["repair 11"]+=1
        if not bad:
            cnt["all inert"]+=1
            if {29,53}<=set(full):
                cnt["six"]+=1
    print("literal",i,l,r,dc,UU%2**32,full,bad,tr)
assert dict(cnt)=={"height":20,"height rejected":6,
                   "four physical":18,"repair 11":16,"all inert":4}
print(dict(cnt))
