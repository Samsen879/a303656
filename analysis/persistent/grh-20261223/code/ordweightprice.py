"""Here: python3 -I -B -S code/ordweightprice.py 8"""
from pathlib import Path
from fractions import Fraction as F
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordgrow import opts,large,tail,item,up,sr,ranges,pay,root
from ordgroups import S

def rows(u):
    hd,idx,t,*lines=csv.reader(open(root/f'weighted3_{u}.csv'))
    assert hd[:3]==['weighted3','0',str(u)] and list(map(int,hd[4:]))==[len(ranges)-1,1077870,S]
    assert idx[0]=='J' and t==['cuts',*map(str,ranges)]
    assert len(lines)+1==len(ranges)
    out=[]
    keys=list(map(int,idx[1:]))
    assert keys[0]==0 and keys[-1]==256 and sorted(set(keys))==keys
    for j,r in enumerate(lines):
        assert r[:2]==['fee',str(j)] and len(r)==len(keys)+2
        col=list(map(int,r[2:]))
        assert all(x>=y>=0 for x,y in zip(col,col[1:]))
        z={l:F(v,S) for l,v in zip(keys,col)}
        if j+1==len(lines):
            for l in keys:z[l]+=F(1,1<<118)
        out.append({k:sr(v) for k,v in z.items()})
    return keys,out
def main(u):
    keys,t=rows(u)
    print('weighted3',u,len(keys),len(t))
    fee=large()+tail()
    print('all tail x1e18',up(fee))
    print('J norm full x1e18; residual T and (12) x1e8; z mix and new x1e15')
    best=9999
    def c(i,b):return t[i][b]
    for j in keys:
        if not 72<=j<=173:continue
        z=item(j,c,fee,j in (96,112,128,144,152,156,160,173))
        print(*z)
        if z[2]<=33631*10**12:best=min(best,j)
    print('first listed at 33631',best)
    print('uniform continuous; same columns')
    for j in keys:
        if j<72:continue
        v=[d[j] for d in t]
        x=v[:34]+[sr(sum(z*z for z in v[34:]))]
        base=sr(sum(z*z for z in x))
        re,values=pay(x,fee)
        print('flat',j,up(base),up(base+fee),*re,*values)
if __name__=='__main__':main(int(sys.argv[1]))
