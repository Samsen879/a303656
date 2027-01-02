"""Here: python3 -I -B -S code/matchaudit.py matchcap 256 246 236 226 -- tap01 tap27 tap284a tap284b"""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tapcap import reference
from autoaudit import cells,root,base,pre,A,Z,schur,sqrtup,grid,budget

@cache
def new(j,s,c):
    lines=(root/f'matchcells_{j}_{s}_{c}_5.txt').read_text().splitlines()
    assert lines[0]==f'matchcells J y parity slope grid threshold {j} {s} {c} 5 8 48 {Z}'
    data={}
    for v in lines[5:]:
        k,h,*w=v.split()
        assert len(h)==len(w)==57-4*s and int(k) not in data
        data[int(k)]=list(map(int,w))
    assert sorted(data)==list(range(144,385))
    return data

@cache
def extra(y,c):
    path=root/f'ownmany_{y}_{c}_5.txt'
    meta,*lines=path.read_text().splitlines()
    assert meta==f'ownmany y parity slope nrows unit {y} {c} 5 6 {Z}'
    for text,h in zip(lines[:4],(14,18,24,28),strict=True):
        h1,_h2,t,x,v,*s=text.split()
        assert h1=='level' and int(_h2)==h and t=='sha256' and len(x)==len(v)==64
        assert list(map(int,s))==[a for a in (24,40,54,68,84,102,120) if a<4*h+20]
    price={}
    for k,line in enumerate(lines[4:],144):
        m,w,*v=line.split()
        assert int(m)==k and len(w)==len(v)==24 and min(map(int,v))>0
        for idx,x in enumerate(v):
            j=226+10*(idx//6);t=4*y+idx%6
            price[j,t,k]=int(x)
    assert len(price)==5784
    return price

def verify(name,js,files,own=False):
    events={}
    for v in (root/'missingtop.txt').read_text().splitlines()[1:]:
        i,b,*_,w=map(int,v.split())
        assert (i,b) not in events and w>0
        events[i,b]=w
    assert len(events)==62*30
    result=(root/(name+'.txt')).read_text().splitlines()
    rows=[k for k,line in enumerate(result) if line.startswith('match ')]+[len(result)]
    seen=set();best={};strict=0;slack=F(1)
    for i,end in zip(rows,rows[1:]):
        batch=result[i:end]
        j,b0,c,fee,sch=map(int,batch[0].split()[-5:])
        assert (j,b0) not in seen and c in (0,1,2,4)
        seen.add((j,b0))
        assert fee==sum(events[t,b] for t in range(j,288) for b in range(b0+1,49))
        q=F(sch,10**12)
        assert q>=schur(48)
        Y,B,R,m,late=reference(j,384,files)
        assert batch[1].split()[:2]==['parameters',str(j)] and m==40
        assert list(map(int,batch[2].split()[1:]))==B
        plan=list(map(int,batch[3].split()[1:]))
        assert sorted(plan)==plan and 20<=plan[0]<=plan[-1]==Y[-1]
        assert len(B)==len(plan) and all(t==Y[-1] for b,t in zip(B,plan) if not b or b>48)
        strips=0
        for y,r in zip(Y[:-1],R,strict=True):
            n=sum(t<=y for t in plan)
            if n:strips+=min(r[n-1:])
        sq=old=win=0
        for k in range(144,385):
            # Traverse all original heights and sieve variants at each integer k.
            t=next(t for b,t in zip(B,plan) if 8*b>k or b==48)
            opts=[];v=[]
            for s in range(5,min(9,t//4)+1):
                col=t-4*s
                opts.extend((ceil(grid(j,s)[k][col]*Z),cells(j,s)[k][col]))
                if k>8*b0:
                    v.append(new(j,s,c)[k][col])
                    if own and t<=4*s+5:v.append(extra(s,c)[j,t,k])
            x=min(opts);a=min(opts+v)
            assert 0<a<=x
            sq+=a;old+=x;win+=int(a<x)
        if b0==48:assert sq==old and fee==0
        f=sqrtup(F(base(j)[plan[0]-20],Z))+F(strips+late,Z)+F(1,10**15)+F(1,10**24)
        h=sqrtup(F(sq,Z)+q*q)
        w=list(map(int,batch[4].split()[-7:]))
        assert w[1]==ceil(F(strips*10**12,Z))
        assert f<=F(w[4]+1,10**12) and h<=F(w[5]+50,10**12)
        room=F(1,5)-F('.000369633')-A-f-F(fee,10**18)
        d=budget(j)
        assert len(batch)>5 and len(batch)%2==1
        for a in range(5,len(batch),2):
            u=batch[a].split();v=batch[a+1].split()
            assert u[:2]==['cap',str(j)] and v[:2]==['finite',u[2]] and int(v[3])==d
            n,sig=map(int,u[2:4]);T=list(map(int,u[5:9]))
            assert [k-d for k in T]==list(map(int,v[5:]))
            for pos,((P,H),t) in enumerate(zip(pre(n,sig),T,strict=True)):
                if pos not in {0:(0,2),1:(1,),2:(3,),4:(0,1,2,3)}[c]:continue
                gap=room-F(t,10**8)
                val=P+2*H*h+h*h
                assert gap>0 and gap*gap>val
                slack=min(slack,gap-sqrtup(val));strict+=1
                key=(j,n,pos)
                best[key]=max(best.get(key,(-10**9,0)),(t-d,b0))
        print('row',j,b0,'fee18',fee,'sq',sq,'old',old,'new lower',win,flush=True)
    assert seen=={(j,b) for j in js for b in range(18,49,2)}
    assert slack>0
    for j,n in sorted(set(k[:2] for k in best)):
        print('best',j,n,*(v for i in range(4) for v in best.get((j,n,i),('NA','NA'))))
    print('strict',strict,'slack x1e16',slack*10**16//1,'PASS')
if __name__=='__main__':
    t=sys.argv.index('--')
    own=sys.argv[-1]=='--own'
    if own:sys.argv.pop()
    verify(sys.argv[1],set(map(int,sys.argv[2:t])),tuple(sys.argv[t+1:]),own)
