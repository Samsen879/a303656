import re
import sys
from pathlib import Path

source=Path(sys.argv[1]).read_text()
sys.argv=sys.argv[1:]

def replace(old,new,multiple=False):
    global source
    assert source.count(old)>=1 if multiple else source.count(old)==1,old
    source=source.replace(old,new)

for a,b in [
    ("(310,179,29,5,9)","(106,75,9,1,9)"),
    ("(2,0,7)","(5,0,6)"),
    ("(34,35,2,0,7)","(58,45,5,0,6)"),
    ("(1,4,0,0,0,0)","(8,4,0,0,0,0)"),
    ("(10,1,0,0)","(0,10,0,0)"),
    ("(4,6,0,0,0,0,0)","(4,0,7,0,0,0,0)"),
]:
    replace(a,b,True)
source,n=re.subn(r"(?m)^    if s(?:!=0)?:$", "    if s!=4:",source)
assert n==1
source=source.replace("        assert 7*s**2%p==10*(2*s)**2%p\n","")
for a,b in [
    ("(4+5*idx)%p","(7+7*idx)%p"),
    ("7*s**2%p","6*(s-4)**2%p"),
    ("if idx==0 else","if idx==4 else"),
    ("L=(1,10,2,9,3)","L=(1,2,9,6,5)"),
    ("a==(3+2*u+7*v+w)%p","a==(2*u+9*v+5*w)%p"),
    ("h==(3+2*u+6*v+4*w)%p","h==(4+2*u+3*v+6*w)%p"),
    ("(5+10*a+2*b+3*b*b,8+2*a+10*b*b,8+7*b+b*b)",
     "(2*a+b+6*b*b,7*a+2*b+2*b*b,7*b+5*b*b)"),
    ("((u+3*w)%p,(6+4*u+8*v+4*w)%p,(10+3*u+8*v+3*w)%p)",
     "((1+10*u+7*v+2*w)%p,(4+5*u+7*v+9*w)%p,(10+9*u+4*v+8*w)%p)"),
    ("bb447800e33466e92958568b12c56ac6529bf1912449c4e55c0d68f0027707b6",
     "92b939b585d370f94c8ebd40e20543d533b6fa0c9e52355caab457e48f6ab892"),
    ("70fea54e44506fe59539c918f35ed76e316d29af3075bea39f9e5b3f391d26d9",
     "074caa548b30bbc3dc69bd8935c4e9e5fc2770aceae0d8ed9c9950f401dd0931"),
]:
    replace(a,b)
exec(compile(source,"<K9(7) frozen stack>","exec"))

raw,F=build(14)
a=(1,47,9,0)
slots=(7,15,23,31)
weights=(705,-571,-189,55)
for i in range(11):
    key=(i,(5-i)%p,(4-4*i)%p,(-3*i)%p,9)
    _,x=raw(a,key,3)
    assert tuple(x[j] for j in slots)==tuple(p**2*c for c in (1,10,10,9))

def diag(x):
    return sum(c*x[j]**2 for j,c in zip(slots,weights))

v=(180934541,64825759,17823540,3466783,112363)
_,x=raw(a,v,14)
assert not any(F(x,p**14))
assert diag(x)%p**14==0
diff=tuple((diag(r.add(x,r.unit(32,j),p**e))-diag(x))%p**14//p**13
           for j,e in zip(slots,(11,11,11,10)))
assert diff==(2,9,4,2)
values=tuple(10*(4*(-2)+9*e1*(-2)+10*e2*8)**2%p
             for e1,e2 in ((1,1),(1,-1),(-1,1),(-1,-1)))
assert values==(10,6,7,6)
assert (4*7+9*7+10*2)%p==1
print("ROW15",diff,"QUADRATIC-SIGN-PREDICTIONS",values,"ACTUAL",0)
