"""Here: python3 -I -B -S code/bandverify.py 3072 11 | cmp - code/receipts/bandverify_3072_11.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from matchaudit import new,extra
from tapcap import reference,parameters
from autoaudit import cells,root,base,pre,A,Z,schur,sqrtup,grid,budget
@cache
def costs(j,c,t,k,use):
    z=[]
    for y in (5,6,7,8,9):
        l=t-4*y
        if l<0:break
        z.append(ceil(grid(j,y)[k][l]*Z))
        z.append(cells(j,y)[k][l])
        if use:
            z.append(new(j,y,c)[k][l])
            if l<=5:z.append(extra(y,c)[j,t,k])
    assert min(z)>0
    return min(z)
@cache
def paid(j,mask):
    weights={}
    for row in (root/'missingtop.txt').read_text().splitlines()[1:]:
        a,b,_,_,_,w=map(int,row.split())
        assert (a,b) not in weights and w>0
        weights[a,b]=w
    return sum(weights[a,b] for b in mask for a in range(j,288))*(Z//10**18)
def previous(n,r):
    tab={}
    for line in (root/'ownsum.txt').read_text().splitlines():
        p=line.split()
        if len(p)>3 and p[2]=='only':
            tab[int(p[0]),int(p[1])]=list(map(int,p[-4:]))
    assert len(tab)==28
    return tab
def check(n,r,js):
    print('through',n,'signed below',r)
    prev=previous(n,r)
    cnt=0;best={};slack=F(1);excess=0;peak=0;low=10000;tot=0;nonsuffix=0
    for J in js:
        for c in (0,1,2):
            ref=0 if c==0 else 4
            paths=tuple(f'exact{j}_{u}_{ref}' for j in (226,256) for u in range(5))
            Y,B,R,m,late=reference(J,384,paths)
            file=root/f'bandplan_{n}_{r}_{J}_{c}.txt'
            lines=file.read_text().splitlines()
            _,j,k,_,height,width,_,size,_,active,_,end=lines[0].split()
            assert (int(j),int(k),int(width),int(height),int(end))==(J,c,len(B),Y[-1]-19,late)
            assert sorted(B[:-1])==B[:-1] and B[-1]==0 and m==40
            peak=max(peak,int(active));low=min(low,int(size));tot+=int(size)
            for line in lines[1:]:
                label,a,s,i,cost,x,y,mask,*ts=line.split()
                a,s,i,d,x,y=map(int,(a,s,i,cost,x,y))
                assert label=='win' and (a,s) in parameters(n,r) and c==(0,1,0,2)[i]
                assert len(mask)==30 and set(mask)<=set('01')
                # Recover the actual support of every triangular weight in physical bits.
                active=frozenset(b for b in range(19,49) if mask[b-19]=='1')
                nonsuffix+=int('10' in mask)
                qfee=paid(J,active)
                plan=list(map(int,ts))
                assert len(plan)==B.index(48)+1 and sorted(plan)==plan and 20<=plan[0]<=plan[-1]<=Y[-1]
                plan.extend([Y[-1]]*(len(B)-len(plan)))
                first=ceil(sqrtup(F(base(J)[plan[0]-20],Z))*Z)
                total=first+qfee
                # Re-sum strips from their actual upper endpoint. No differences between heights.
                for t,cell in zip(Y[:-1],R,strict=True):
                    last=sum(v<=t for v in plan)
                    if last:total+=min(cell[last-1:])
                assert total==x
                head=0;num=0
                for k in range(144,385):
                    side={b for b in range(19,49) if max(k-1,8*(b-1))<min(k+1,8*b)}
                    assert side
                    t=max(next(v for l,v in zip(B,plan) if l>=b) for b in side)
                    use=side<=active
                    head+=costs(J,c,t,k,use)
                    num+=use
                assert head==y
                P,H=pre(a,s)[i]
                q=F(ceil(schur(48)*10**12),10**12)
                # Check the radical by integer squaring after a rational upper root.
                h=sqrtup(q*q+F(head,Z))
                room=F(1,5)-A-F('.000369633')-F(x+late,Z)-F(1,10**15)-F(1,10**24)
                gap=room-F(d+budget(J),10**8)
                assert gap>0 and gap*gap>P+2*H*h+h*h
                slack=min(slack,gap-sqrtup(P+2*H*h+h*h));cnt+=1
                assert (J,a,i) not in best
                best[J,a,i]=d
                if (J,a) in prev and r>=11:
                    excess+=int(d>prev[J,a][i])
                    assert d>=prev[J,a][i],(J,a,i,d,prev[J,a][i])
                print('check',J,a,i,'fee18',qfee//10**10,'used',num,'slack16',int((gap-sqrtup(P+2*H*h+h*h))*10**16))
        assert all((J,k,i) in best for k,_ in parameters(n,r) for i in range(4))
        for k,_ in parameters(n,r):
            row=[best[J,k,i] for i in range(4)]
            print('result',J,k,*row,'min',min(row))
    assert cnt==len(js)*len(parameters(n,r))*4 and slack>0
    print('PASS',cnt,'improved',excess,'nonsuffix',nonsuffix,'point counts',tot,low,peak,'slack16',int(slack*10**16))
if __name__=='__main__':
    check(int(sys.argv[1]),int(sys.argv[2]),tuple(map(int,sys.argv[3:])) or (226,236,246,256))
