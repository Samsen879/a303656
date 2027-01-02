"""Here after halfrot.sh: python3 -I -B -S code/halfprice.py 6 31 2 46 32"""
import sys,io,contextlib
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from signprice import setup,run
from roundmass import scheme
from oldjoint import tables
from halfvar import read
from nonzeroparts import rows,root,cuts,sq,A,S,tail
from nonzerovar import out

def calculator(cap):
    def check(ctx,c,J,cost):
        U=ctx[1][0].copy()
        H=(69*J+3)//4
        # If 5|M the 01 slot is inactive. Its original 31-bound still works.
        path=f'rotmean_{c}_{J}' if (cap,c)==(31,1) else f'halfrot_{cap}_{c}_{J}'
        rec=list(rows(root/(path+'.csv')))
        assert rec[0]==['setup',c,J,255255,17,1<<24,16,H,H-646,A]
        assert rec[1][:2]==['fixed',4879] and 0<rec[1][2]<2**61 and rec[1][3]<=H
        assert rec[-1][:3]==['end',1077870,3] and 0<rec[-1][3]<2**61
        new=rec[2:-1]
        m=list(rows(root/'nonzeroparts_mean.csv'))
        old=m[10:]
        _,v=list(rows(root/'nonzeroparts_var.csv'))
        assert len(old)==len(new)==len(cost)==len(U)==31
        assert m[9][:2]==['total',1857858] and sum(t[3] for t in old)==m[9][2]
        end=tail(F(m[9][3],A)**2,30000000,4,F(2),0)
        mean=F(0)
        for s in range(31):
            assert old[s][:3]==new[s][:3]==['slice',s,cuts[s]]
            if s<3 or s==30:assert new[s][3]==0
            if s<3:continue
            V=F(v[s+1],S)
            M=F(old[s][3],A*A)
            if s==30:
                V+=F(3610,10**12)
                M+=end
            assert U[s]==sq(M+V)
            if s!=30:
                M=min(M,F(new[s][3],A*A))
                mean+=M
            assert M>0 and cost[s]>=0
            U[s]=sq(M+cost[s])
        print('mean slices 3..29, variance all, norm last x1e18',out(mean),out(sum(cost)),out(U[30]))
        return U
    return check

def even(data,cap):
    from intersections import price,a
    from three import up
    ctx,(sm,front),cost,row=data
    orig,_,span,x=ctx[1]
    m=list(rows(root/'nonzeroparts_mean.csv'))[10:]
    def part(c,i,k):
        assert c==0
        return front[c][i] if i<30 and k==i+1 else span(c,i,k)
    for lift in (0,6):
        U=orig.copy()
        for s in range(3,31):
            M=F(m[s][3],A*A)
            if s==30:
                mx=list(rows(root/'nonzeroparts_mean.csv'))[9][3]
                M+=tail(F(mx,A)**2,30000000,4,F(2),0)
            U[s]=sq(M+cost[s])
        if lift:U[30]=F(0)
        nohigh=[F(0)]*12
        # 00 has no zero target. Lifted version pays every high label meeting (711).
        table={0:{38:row if lift else nohigh}}
        total,_=price((U,sm,part,table),38,0,F(0),lambda _:F(1),lambda _:F(0))
        used=a+sq(total-F(2,5)*a)
        room=(F(1,5)-used)*10**4
        assert room>0 and int(room)<room
        print('even',cap,lift,'T',int(room),'1e15',up(used),up(used+F(int(room),10**4)))

def main(stop,cap,c,J,n):
    ctx,front,_,row=setup(stop,10**6)
    data=ctx,front,read(show=False,cap=cap),row
    print('half, category, J, bins',cap,c,J,n)
    assert cap in (31,97) and c in (0,1,2,3)
    if c==0:
        assert J==38 and not n
        return even(data,cap)
    if c==2 or (c,J)==(1,38):
        name=f'combined_{J}_12_50' if c==2 else 'manyline_38_15_50'
        assert n>0
        scheme(data,c,J,name,n,tables(c)[2],calc=calculator(cap),reprice_half=True)
    else:
        assert J in (46,47) and n==0
        name='manyline_46_12_50' if J==46 else 'many_47_12_50'
        run(data,c,J,name,use_kernel=False,calc=calculator(cap),reprice_half=True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
