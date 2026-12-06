from pathlib import Path
from runpy import run_path

path=str(Path(__file__).with_name("verify17.py"))
ctx=run_path(path,init_globals={"LEVEL":18})
previous=run_path(path,init_globals={"LEVEL":17})
old_mod=11**17
assert [{e:c%old_mod for e,c in f.items() if c%old_mod}
        for f in ctx["P"]]==previous["P"]
p,m,O,E,R,heads,divide,polyadd,comp,value,e,v,prod,sha256=(
    ctx[n] for n in ('p','m','O','E','R','heads','divide','polyadd','comp','value','e','v','prod','sha256'))
offset=(14,15,16,17)
def tail(t):
    z=heads(t,4)
    return [comp(divide(f,w),z,p**(18-w)) for f,w in zip(R[2:],offset)]
X,Y,K=({z:1} for z in E[:3])
def chart(y):
    h=polyadd((6*y-18,{O:1}),(-6,X),(-48,Y),(p,K),mod=p**9)
    return [X,polyadd((-1,X),(-2,Y),(p,h),mod=p**9),Y]
def at(f,d,q):
    return sum(c*prod(x**a for x,a in zip(d,t)) for t,c in f.items())%q
for y,constant,ax,by,slope in ((4,9,8,6,5),(7,1,7,0,6)):
    t=chart(y)
    g=[{k:c%p for k,c in divide(f,17-w).items() if c%p}
       for w,f in zip(offset,tail(t))]
    want={k:u for k,u in zip((O,*E[:3]),(constant,ax,by,slope)) if u}
    assert g==[want,{},{},{}]
    assert slope==4*y%p
    k=-constant*pow(slope,-1,p)%p
    print("BRANCH18",y,constant,ax,by,slope,"FIXED_DIGIT",k,"ROOTS",p**41)
    # Match failed and successful next-digit choices with the same old
    # scalar branch. Remaining heads are solved to higher precision for
    # both controls, so the only original-row error is row 28.
    for d in (0,k):
        z=[at(f,(0,0,d,0,0),p**9) for f in heads(t,9)]
        rows,x=value(z)
        result=e["original"](x,m)
        assert tuple(result)==e["F"](x,m)
        actual=[(i,b) for i,b in enumerate(result) if b]
        assert actual==([(28,constant*p**17)] if d==0 else [])
        vv=tuple(w+p**4*j for w,j in zip(v,z))
        assert tuple(w%p**4 for w in vv)==(7060,14474,13859,13109,1292)
        print("RAW18",y,d,vv,actual,sha256(repr(x).encode()).hexdigest())
print("TOTAL18",2*p**41)

