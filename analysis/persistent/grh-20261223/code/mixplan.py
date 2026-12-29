"""Here: python3 -I -B -S code/mixplan.py 12 sieve trial 2 1"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import ceil,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from paidfront import high,prices as priceP,root
from paidmix import Z,A,append,original,Hvec,sp,ranges,cert,sqrtup
from bandplan import names,better,prices,prices18,first,outer
from matchaudit import base
N=32
piunit=10**8
def dot(v,w):return sum(a*b for a,b in zip(v,w,strict=True))

class Grid:
    """One symbol column. Keep heights as offsets from 20 internally."""
    def __init__(self,c):
        Y,B,T,m,late=better(256,384,names(c))
        assert Y==list(range(20,57)) and B[0]==18 and m==40
        self.Y=range(len(Y));self.B=B[:B.index(48)+1]
        self.start=first(Y,B,T)[:len(self.B)]
        self.fee=prices18(256);self.late=late
        self.lo=outer(256,Y,40)[0]
        assert list(self.lo)==list(base(256))
        self.node={};self.edge={}
        for i,t in enumerate(Y):
            raw,new=prices(256,t,c,True)
            for s,d in enumerate([raw,new]):
                assert len(d)==241
                for j in range(1,31):
                    k=8*(j-1)
                    self.node[j,i,s]=sum(d[k+int(j!=1):k+8+int(j==30)])
                    self.edge[j,i,s]=d[k] if j>1 else 0
                    assert self.node[j,i,s]>0
        self.seed=0
        self.pairs=[(h,s)for h in self.Y for s in (0,1)]

    def get(self,plan):
        heights,bits=plan
        assert len(bits)==30 and len(heights)==len(self.B)
        assert tuple(sorted(heights))==heights and 0<=heights[0]<=heights[-1]<=36
        paid=sum(v[t]for v,t in zip(self.start,heights))
        rows=[((0,),self.lo[heights[0]])]
        i=1
        for j,e in enumerate(bits,1):
            b=j+18
            if b>self.B[i]:i+=1
            t=heights[i]
            paid+=self.fee[b]*e
            rows.append(((j,),self.node[j,t,e]))
            if j>1:rows.append(((j-1,j),self.edge[j,t,e*bits[j-2]]))
        assert len(rows)==60 and all(v>0 for _,v in rows)
        return paid,rows

    def candidate(self,w):
        # A separable tangent to each candidate at estimated row masses.
        # This routine only proposes a plan. All selected rows are re-read below.
        dp=[];best=None
        for h in self.Y:
            a=(w[0]*sqrt(self.lo[h]/Z)+self.start[0][h]/Z,(h,),())
            if best is None or a<best:best=a
            dp.append((best[0],best[1],best[2],1.,1))
        m=0
        for j in range(1,31):
            b=j+18
            fresh=b-1 in self.B
            if fresh:m+=1
            assert self.B[m]>=b
            nextdp=[]
            for t,e in self.pairs:
                x=self.node[j,t,e]/Z
                L=self.edge[j,t,e]/Z
                R=self.edge.get((j+1,t,e),0)/Z
                d=sqrt(x+(L+R)/2)/max(w[j],1.e-26)
                fixed=e*self.fee[b]/Z+(self.start[m][t]/Z if self.B[m]==b else 0.)
                fixed+=(d*w[j]**2+x/d)/2
                if j==1:items=[dp[t]]
                elif fresh:items=dp[:2*t+2]
                else:items=dp[2*t:2*t+2]
                best=None
                for cost,heights,bits,prev,flag in items:
                    a=cost+self.edge[j,t,e*flag]/(2*Z*min(d,prev))
                    if best is None or a<best[0]:
                        best=(a,heights,bits)
                v,heights,bits=best
                nextdp.append((v+fixed,heights+((t,) if fresh else ()),bits+(e,),d,e))
            dp=nextdp
        z=min(dp)
        return z[1:3]

@lru_cache(None)
def grid(c):return Grid(c)

class Share:
    """Tentative nonnegative split of rows among their allowed top bins."""
    def __init__(self,rows,weight=1.,fixed=0.):
        self.rows=rows;self.k=weight;self.fixed=fixed
        self.x=x=[0.]*N
        self.free=[]
        for ids,v in rows:
            m=float(v);u=m/len(ids)
            for i in ids:x[i]+=u
            if len(ids)>1:self.free.append((ids,m,[u]*len(ids)))
        self.r=[sqrt(a)for a in x]
    def sweep(self,other):
        c=[v*v+1.e-48 for v in other]
        for ids,total,amount in self.free:
            x=self.x
            for i,v in zip(ids,amount):x[i]=max(0.,x[i]-v)
            if len(ids)==2:
                i,j=ids
                p=(total+x[i]+x[j])/(c[i]+c[j])
                t=max(0.,min(total,p*c[i]-x[i]))
                amount[:]=[t,total-t]
            else:
                active=ids
                while True:
                    p=(total+sum(x[i]for i in active))/sum(c[i]for i in active)
                    nxt=[i for i in active if p*c[i]>x[i]]
                    if not nxt or len(nxt)==len(active):break
                    active=nxt
                amount[:]=[max(0.,p*c[i]-x[i])for i in ids]
            for i,v in zip(ids,amount):x[i]+=v
        self.r=[sqrt(v) for v in self.x]

def addplan(g,plan,weight=0.):
    paid,rows=g.get(plan)
    return Share([(s,F(v,Z))for s,v in rows],weight,paid/Z)

def fixedparts(sig,early,late,g,col,mode):
    R=defaultdict(F)
    original(R,sig,col,early)
    append(R,'R',(31,),F(late,10**12)**2)
    outside=A+F('.000369633')+F('.000652790895')+F('.000192225784')+F(1,10**15)+F(1,10**24)+F(g.late,Z)
    if mode:
        amt,b=Hvec(mode)
        for j,w in enumerate(amt):
            append(R,'H',sp(ranges[j],ranges[j+1]),w*w)
        outside+=b
    return {d:Share([(s,x) for (f,s),x in R.items() if f==d])
            for d in sorted(set(t for t,s in R))},outside

def shape(common,mix,steps,change):
    allrows=[*common.values(),*mix.values()]
    active=list(mix.values())
    for u in range(steps):
        overall=[sum(q.k*q.r[i]for q in allrows)for i in range(N)]
        for q in allrows:
            if not q.free:continue
            res=[max(0.,x-q.k*y)for x,y in zip(overall,q.r)]
            q.sweep(res)
            overall=[x+q.k*y for x,y in zip(res,q.r)]
        norm=sqrt(dot(overall,overall))
        w=[x/norm for x in overall]
        score=[q.fixed+dot(w,q.r)for q in active]
        val=norm+sum(q.fixed*q.k for q in active)
        if change and u+1<steps:
            h=max((s,i)for i,(s,q)in enumerate(zip(score,active))if q.k>1.e-12)[1]
            l=min(range(len(score)),key=score.__getitem__)
            diff=score[h]-score[l]
            if diff>1.e-14:
                dist=sum((x-y)**2 for x,y in zip(active[h].r,active[l].r))
                move=min(active[h].k,.8*diff*norm/(dist+1.e-38))
                active[h].k-=move;active[l].k+=move
    grad=sum(q.k*v for q,v in zip(active,score))-min(score)
    return val,w,grad

def weights(mix):
    stored={p:int(q.k*piunit+.5) for p,q in mix.items() if q.k>=1.e-7}
    p=max(stored,key=stored.get)
    stored[p]+=piunit-sum(stored.values())
    assert min(stored.values())>0
    return stored

def final(common,g,mix,outside,opt):
    Q=weights(mix) if opt else {next(iter(mix)):piunit}
    active={p:addplan(g,p,w/piunit) for p,w in Q.items()}
    shape(common,active,92,False)
    factors={'T'+str(i):v for i,v in enumerate(active.values())}
    scaled={}
    for i,(p,v) in enumerate(Q.items()):
        outside+=F(g.get(p)[0]*v,Z*piunit)
        scaled['T'+str(i)]=F(v,piunit)
    C=defaultdict(F)
    piv={}
    for d,s in (common|factors).items():
        ratio=scaled.get(d,F(1))
        for ids,y in s.rows:
            append(C,d,ids,y*ratio**2)
            for i in ids:
                piv[d,i]=int(10**24*s.r[i]*float(ratio))+1
    n=sqrtup(cert(C,piv))
    return outside,n,Q,piv

def inspect(sig,early,late,col,mode,trial):
    g=grid((0,1,0,2)[col])
    common,outside=fixedparts(sig,early,late,g,col,mode)
    # Seed using a nearly flat positive reference profile.
    p=g.candidate([.18]*N)
    mix={p:addplan(g,p,1.)}
    best=None
    for i in range(14):
        v,w,gap=shape(common,mix,60 if i else 24,True)
        p=g.candidate(w)
        if trial:
            print('round',i,'mix',len(mix),'free',.2-v-float(outside),'gradient',gap,
                  'candidate',p[0],''.join(map(str,p[1])),flush=True)
        if p in mix:
            if gap<1.e-9:break
            continue
        mix[p]=addplan(g,p)
    for p,q in mix.items():
        if q.k<1.e-12:continue
        a,b,Q,v=final(common,g,{p:q},outside,False)
        if best is None or a+b<best[0]+best[1]:best=a,b,Q,v
    assert best
    shape(common,mix,140,True)
    combo=final(common,g,mix,outside,True)
    if trial:print('single',float(F(1,5)-best[0]-best[1]),'mix',float(F(1,5)-combo[0]-combo[1]),'distribution',weights(mix))
    a,b,Q,v=min([best,combo],key=lambda e:e[0]+e[1])
    print('result',col,mode,'x1e12',ceil(a*10**12),ceil(b*10**12),
          int((F(1,5)-a-b)*10**12),len(Q),flush=True)
    for p,mass in Q.items():
        print('plan',mass,''.join(map(str,p[1])),*(20+t for t in p[0]))
    for d in sorted(set(d for d,i in v)):
        print('weights',d,*(v.get((d,i),0)for i in range(N)))

def main():
    sig=int(sys.argv[1]);choice=sys.argv[2];trial=sys.argv[3]=='trial'
    late=high(choice)
    if trial:
        cols=[int(sys.argv[4])];modes=[int(sys.argv[5])]
        slices=list(map(int,sys.argv[6:]))
    else:
        assert sys.argv[3]=='full'
        cols=modes=range(4)
        slices=list(map(int,sys.argv[4:]))
    early=priceP(sig,slices,False)
    print('prefix',sig,'high',late,'slices',*slices,flush=True)
    for col in cols:
        for mode in modes:inspect(sig,early,late,col,mode,trial)
if __name__=='__main__':main()
