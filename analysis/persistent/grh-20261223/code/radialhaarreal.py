"""After bash code/radialrows.sh 1024 1025 3 1:
python3 -I -B -S code/radialhaarreal.py | cmp - code/receipts/radialhaarreal.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import prod,ceil
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialhaar import mat,k,m,T,fk
from radialleadreal import sample,DEN,read,local,parts,fac
L=fk.primes_upto(241)[1:]
@cache
def cell(l,z,a,b):
    scale=k(l,z,a,b)
    low=m(l,z,a)*m(l,z,b)/T(l,z,0)/scale
    direct=m(l,z,a)/scale if a==b else F()
    high=mat(l,z,a,b)/scale
    return tuple(x.as_integer_ratio()for x in (high,low,direct))
def combine(A,B):
    return tuple((a*c,b*d)for (a,b),(c,d) in zip(A,B))
unit=((1,1),)*3
@cache
def gap(a,b):
    ans=unit
    for l in L:
        if a<l<b:ans=combine(ans,cell(l,0,0,0))
    return ans
def measures(u,j,z0,c,bad,W):
    # At each common leading prime multiply by the ratios up to that point.
    if z0==1:return
    ch=fac(u);cj=fac(j);end=max(fac(z0))
    allterms=iter(parts(z0));lead,t=next(allterms)
    a=0;vec=unit
    for l in sorted(set(ch)|set(cj)):
        if l>end:break
        v=ch.get(l,0);w=cj.get(l,0)
        vec=combine(vec,gap(a,l))
        if v and w:
            assert lead==l
            if bad%l:
                z=W*t*(l if c%l==0 else -1)/(l+1)
                yield (z.numerator,z.denominator),combine(vec,cell(l,1,v-1,w-1))
            if l==end:break
            lead,t=next(allterms)
        vec=combine(vec,cell(l,0,v,w));a=l
def run():
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    stats=Counter();out=defaultdict(Counter)
    for q in (101,127,211,241):
        bad={}
        for p,h,g,s in rows[q]:
            M,D,r=local(p,h,g,q);u=M
            while u%q==0:u//=q
            assert u not in bad
            bad[u]=prod(l for l in fac(u)if M//D%l==0)
        for diag,par,u,j,mm,z,c,W in sample(q,rows[q],stats,False):
            for (n,d),result in measures(u,j,mm,c,bad[u]*bad[j],W):
                stats['terms']+=1
                vals=[n//d]+[n*a//(d*b) for a,b in result]
                for s in par:
                    for h,y in enumerate(vals):out[s,diag][h]+=y
                    out[s,diag][4]+=1
    print('counts',sorted(stats.items()))
    old=Path('code/receipts/radialleadreal.txt').read_text().splitlines()
    print('s mode terms; true, gamma, mean, full mass x1e27 floor-ceiling')
    for s in (1,2,3):
        both=Counter({h:out[s,True][h]+out[s,False][h] for h in range(5)})
        rec=next(r.split()[2:]for r in old if r.startswith(str(s)+' known1 '))
        for name,nums in (('total',both),('diag',out[s,True]),('off',out[s,False])):
            intervals=[]
            for i in range(4):
                lo=nums[i]*10**27//DEN;hi=-(-(nums[i]+nums[4])*10**27//DEN)
                assert hi-lo<=2
                intervals.extend((lo,hi))
            print(s,name,nums[4],*intervals)
            if name!='off':assert 0<=nums[0]<=nums[1]+nums[4] and 0<=nums[2]<=nums[0]+nums[4] and nums[1]<=nums[3]+nums[4]
            if name!='diag':
                j=0 if name=='total'else 2
                assert intervals[:2]==list(map(int,rec[j:j+2]))
        print('gamma/true up x1e6',ceil(F(both[1]+both[4],both[0])*10**6))
    print('PASS')
if __name__=='__main__':run()
