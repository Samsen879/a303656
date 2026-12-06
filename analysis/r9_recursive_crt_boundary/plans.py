from math import gcd,lcm,isqrt,log
from random import Random
from itertools import combinations
from functools import lru_cache
from time import perf_counter

def factors(n):
    f={}
    for d in range(2,isqrt(n)+1):
        if d*d>n:break
        while n%d==0:
            f[d]=1+f.get(d,0);n//=d
    if n>1:f[n]=1
    return f
def order(g,p):
    if g%p==0:return 1
    n=p-1
    for q in factors(n):
        while n%q==0 and pow(g,n//q,p)==1:n//=q
    if p%4==1 and pow(g,n,p*p)!=1:n*=p
    return n
def row(p):return (p,order(9,p),order(5**18,p))
def core(Y):
    f=bytearray(b'\1')*(Y+1);f[:2]=b'\0\0'
    for p in range(2,isqrt(Y)+1):
        if f[p]:f[p*p::p]=b'\0'*(1+(Y-p*p)//p)
    rows=[row(p) for p in range(5,Y+1) if f[p]]
    rows=[(p,a,b) for p,a,b in rows if p>=max(factors(lcm(a,b)))**2]
    while True:
        top={}
        for p,a,b in rows:
            for i,n in enumerate((a,b)):
                for q,e in factors(n).items():
                    if (i,q) not in top or top[i,q][0]<e:top[i,q]=(e,{p})
                    elif top[i,q][0]==e:top[i,q][1].add(p)
        drop={p for (_,q),(_,S) in top.items() if len(S)<q for p in S}
        if not drop:return rows
        rows=[r for r in rows if r[0] not in drop]

class CounterCRT:
    def __init__(self,rows):
        self.rows=tuple(rows)
        self.all=(1<<len(rows))-1
    @lru_cache(None)
    def per(self,s):
        if not s:return 1,1
        h=s&-s
        _,a,b=self.rows[h.bit_length()-1]
        c,d=self.per(s^h)
        return lcm(a,c),lcm(b,d)
    @lru_cache(None)
    def cut(self,s):
        a,b=self.per(s);c,d=self.per(self.all^s)
        return gcd(a,c),gcd(b,d)
    def join_shape(self,s,t):
        a,b=self.cut(s);c,d=self.cut(t)
        return lcm(a,c),lcm(b,d)
    def weight(self,s,t):
        a,b=self.join_shape(s,t)
        return a*b
    def leaf_cost(self,s):
        a,b=self.per(s);c,d=self.cut(s)
        return a+b+c*d
    def exact_plan(self):
        n=self.all
        cost=[0]*(n+1);split={}
        for s in range(1,n+1):
            h=s&-s
            if h==s:
                cost[s]=self.leaf_cost(s);continue
            v=(s-h-1)&(s-h)
            best=None
            while True:
                t=v|h;u=s^t
                w=cost[t]+cost[u]+self.weight(t,u)
                if best is None or w<best:best=w;split[s]=(t,u)
                if not v:break
                v=(v-1)&(s-h)
            cost[s]=best
        return cost[n],split
    def greedy(self,seed=0,noise=0.0,scale=0.0):
        rng=Random(seed)
        active=[1<<i for i in range(len(self.rows))]
        split={}
        cost=sum(self.leaf_cost(s) for s in active)
        peak=0
        while len(active)>1:
            def score(entry):
                s,t=entry
                a,b=self.cut(s|t)
                return log(self.weight(s,t))+scale*log(a*b)+rng.random()*noise
            s,t=min(combinations(active,2),key=score)
            active.remove(s);active.remove(t);active.append(s|t)
            split[s|t]=(s,t);w=self.weight(s,t);cost+=w;peak=max(peak,w)
        return cost,peak,split
    def stats(self,split):
        active=[self.all]
        big=peak=0
        while active:
            s=active.pop()
            a,b=self.cut(s);big=max(big,a*b)
            if s in split:
                u,v=split[s];active.extend((u,v))
                peak=max(peak,self.weight(u,v))
        return big,peak
    def count(self,split,phase,n,limit=10_000_000):
        if max(self.stats(split))>limit:
            raise ValueError("dense counting plan exceeds declared budget")
        c0,d0=phase
        def cycle(base,v,m,L):
            out=[]; v%=m
            for k in range(L):
                out.append(v);v=v*base%m
            assert len(set(out))==L and v==out[0]
            return out
        def work(s):
            dx,dy=self.cut(s)
            if s not in split:
                p,a,b=self.rows[s.bit_length()-1]
                m=p if p%4==3 else p*p
                xs=cycle(9,3**c0,m,a)
                ys=cycle(5**18,0 if p==5 else 5**d0,m,b)
                yidx={r:j for j,r in enumerate(ys)}
                mat=[a*b//(dx*dy)]*(dx*dy)
                for i,v in enumerate(xs):
                    j=yidx.get((n-v)%m)
                    if j is not None:
                        mat[(i%dx)*dy+j%dy]-=1
                return mat
            s1,s2=split[s];V=work(s1);W=work(s2)
            ux,uy=self.cut(s1);vx,vy=self.cut(s2)
            mx,my=lcm(ux,vx),lcm(uy,vy)
            assert mx%dx==my%dy==0
            mat=[0]*(dx*dy)
            cols=[(j%uy,j%vy,j%dy) for j in range(my)]
            for i in range(mx):
                a,b,c=(i%ux)*uy,(i%vx)*vy,(i%dx)*dy
                for j,k,l in cols:mat[c+l]+=V[a+j]*W[b+k]
            return mat
        z=work(self.all)
        assert len(z)==1
        return z[0]
def literal(C,phase,n):
    c0,d0=phase
    X,Y=C.per(C.all)
    vals=[]
    for p,a,b in C.rows:
        m=p if p%4==3 else p*p
        x=[pow(3,c0+2*i,m) for i in range(a)]
        y=[0 if p==5 else pow(5,d0+18*j,m) for j in range(b)]
        vals.append((m,a,b,x,y))
    return sum(all((xs[i%a]+ys[j%b]-n)%m for m,a,b,xs,ys in vals)
               for i in range(X) for j in range(Y))

def main():
    p14=(7,11,19,23,31,43,67,71,79,103,127,131,151,163)
    C=CounterCRT([row(p) for p in p14])
    assert C.per(C.all)==(34459425,1276275)
    start=perf_counter()
    cost,plan=C.exact_plan()
    elapsed=perf_counter()-start
    cheapest=min(
        a*b+c*d
        for m in range(1,C.all//2+1)
        for (a,b),(c,d) in [(C.per(m),C.per(C.all^m))])
    assert (cost,C.stats(plan),cheapest)==(20419,(4225,12675),55078092),(cost,C.stats(plan),cheapest)
    print("native 14-row tree: post-plan work, (max table,max join), best two rectangles",
          cost,C.stats(plan),cheapest,"; planning seconds",elapsed,flush=True)
    for n,expect in [(20470,18251869825602),(6624,21044302901853)]:
        assert C.count(plan,(0,0),n)==expect
        print("exact 14 rows",n,expect,flush=True)
    M=CounterCRT([row(p) for p in (7,13,11,19)])
    _,mix=M.exact_plan()
    for c0 in range(2):
        for d0 in range(18):
            for n in (6624,14149,20470):
                got=M.count(mix,(c0,d0),n)
                assert got==literal(M,(c0,d0),n),(c0,d0,n,got)
                if (c0,d0,n)==(0,0,20470):assert got==36608
    print("PASS 108 mixed-modulus literal checks",flush=True)
    assert not core(12250)
    N=CounterCRT(core(12251))
    assert len(N.rows)==51 and N.per(N.all)==(70945875,7882875)
    options=[N.greedy(i,0.15*(i%6),(.15*i)%0.6) for i in range(12)]
    cost,peak,plan=min(options,key=lambda t:(t[0],t[1]))
    assert (cost,peak)==(1117473215855,924392503125),(cost,peak)
    assert max(N.stats(plan))>10_000_000
    print("51-row heuristic plan only",cost,N.stats(plan),
          "exceeds dense limit; no count claimed",flush=True)

if __name__=='__main__':main()
