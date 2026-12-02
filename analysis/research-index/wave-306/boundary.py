"""Check the fixed s61 payment thresholds and selective-square target."""
from fractions import Fraction as F
from pathlib import Path

root = Path(__file__).resolve().parent
script = root/"sources"/"2451"/"replay.py"
saved = []


def observe(payments, root, ln, Z,c,u,Gs,WI,Dtest,f,V,EH,costs):
    def raw(ticks):
        BH = F(ticks,10**24)
        high = (root(BH)+root(EH))**2+26*(1+2*u)/c
        return payments(F,root,ln,Z,c,u,Gs,WI,Dtest,f,V,high,F(0))[0]
    assert raw(32251083228)==costs[1]
    fixed = sum(costs[i] for i in (0,2,3,4,6))*10**18
    assert 218423854<fixed<218423855
    cap=1074534816
    def ceiling(t,signed):
        return -(-(fixed+10**18*raw(t)+signed)).__floor__()
    answer={}
    for signed,target in ((0,5403984513),(250000000,3338632863),
                          (500000000,1339425623),(750000000,None)):
        if target is None:
            assert ceiling(0,signed)>cap
        else:
            lo,hi=0,32251083228
            assert ceiling(lo,signed)<=cap<ceiling(hi,signed)
            while lo+1<hi:
                m=(lo+hi)//2
                if ceiling(m,signed)<=cap:
                    lo=m
                else:
                    hi=m
            assert lo==target
        answer[signed]=target
    saved.append(answer)
    return 0


a=script.read_text().split("\nreplay(True)",1)[0]
line='    exec(compile(src, str(wrapper), "exec"), env)'
inject="""    pattern = '    ns, nt ='+chr(34)*3
    probe = ("    a=edit(a, '    payment = up(', "
             +repr('    payment = observe(payments,root,ln,Z,c,u,Gs,WI,Dtest,f,V,EH,costs)+up(')
             +')'+chr(10))
    src = swap(src, pattern, probe+pattern)
    src = swap(src,'ns,nt = env["gates"]()','ns,nt = env["gates"]()'+chr(10)+'ns["observe"]=observe')
    env['observe']=observe
"""
assert a.count(line)==1
a=a.replace(line,inject+line)
import sys
sys.argv=[str(script),str(root/"sources"/"updates")]
exec(compile(a+"\nreplay(True)\n",str(script),"exec"),{"__name__":"boundary","observe":observe})
assert len(saved)==2 and saved[0]==saved[1]
assert F(4188249934+15*329684179,16)<570844539
assert 570844539+500000000+3690276+1==1074534816
assert F(4188249934+15*329684179,16)+500000000+3690276+1<1074534816
print("fixed s61 signed/tail thresholds", saved[0])
