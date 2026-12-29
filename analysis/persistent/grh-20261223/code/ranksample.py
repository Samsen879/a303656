"""Here: python3 -I -B -S code/ranksample.py 31 | cmp - code/receipts/ranksample31.txt"""
from collections import Counter,defaultdict
from pathlib import Path
from hashlib import sha256
from math import prod,lcm
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unioncap import row,S,J,K,root,fk
from rankjoint import plans,height,D,ranks,up
def tables(b):
    N=sorted({1}|{x for v in plans.values() for l,x,m in v})
    t={n:[] for n in N}
    for k,v in ranks(b,19,N):
        for n,x in zip(N,v):t[n].append(x)
    ans={}
    for name,P in plans.items():
        ans[name]=[max(m*t[n][max(0,l*b-i)] for l,n,m in P) for i in range(40*b+1)]
    return ans
def main(qmax):
    assert 3<=qmax<=31
    b=128
    tables0=tables(b)
    ref=[list(map(int,t.split()[1:])) for t in (root/'unioncap31.txt').read_text().splitlines() if t.split()[0] in ('base','00','01','10','11')]
    src=Path('.work/selplus_4096_3_13.rows.csv')
    assert sha256(src.read_bytes()).hexdigest()==(root/'selplus_4096.txt').read_text().splitlines()[0].split()[-1]
    by=defaultdict(list)
    for line in csv.reader(src.open()):
        p,q,h,g=map(int,line)
        if p>(1<<41) and q<=qmax:by[q].append((p,h,g))
    n0=n1=n2=0
    store=defaultdict(lambda:[[0]*5 for _ in range(4)])
    logs={q:(q**b).bit_length() for q in fk.primes_upto(qmax)}
    for q in sorted(by):
        data=defaultdict(lambda:[0]*6)
        for p,h,g in by[q]:
            n0+=1
            for u,co in row(p,q,h,g):
                t=data[u];t[5]+=1;n1+=1
                for c,a in enumerate(co):t[c]+=a[0]
        n2+=len(data)
        print('q',q,n0,n1,n2,flush=True)
        for u,t in data.items():
            fac=fk.factorize(u)
            assert max(fac,default=1)<q
            sz=min(40*b,logs[q]+sum(logs[v]*i for v,i in fac.items()))
            top=q.bit_length()-1
            j=J*prod(3*v-4 if e==1 else (v-1)*3*v**(e-1) for v,e in fac.items())//4**len(fac)
            assert j and J%4**len(fac)==0
            num=S*4**len(fac);den=q*u*3**len(fac)*D
            z=height(top,96 if sz==40*b else sz//b-top)
            v={'raw':0,'tau_grid':z}
            for s,ls in tables0.items():
                v[s]=ls[sz]
                v[s+'+t']=max(z,ls[sz])
            for k,a in v.items():
                y=w=(num*a)//den
                w+=int(w*den<num*a)
                lo,hi,count,poss=store[k]
                for c,x in enumerate(t[:5]):
                    h=x+t[5]
                    if x>w:count[c]+=1;lo[c]+=j*(x*x-w*w)
                    if h>y:poss[c]+=1;hi[c]+=j*(h*h-y*y)
    if qmax==31:assert (n0,n1,n2)==(24601,6497774,200571)
    print('x1e20, per row lower upper, count lower upper. Columns rho 00 10 01 11')
    for name,(l,h,c,t) in store.items():
        vals=[]
        for i in range(5):
            low=4*K*l[i]//(3*J*S*S);high=up(4*K*h[i],3*J*S*S)
            assert 0<=low<=high and 0<=c[i]<=t[i]
            if name=='raw' and qmax==31:assert [low,high]==ref[i][4:6]
            vals.extend([low,high,c[i],t[i]])
        print(name,*vals)
if __name__=='__main__':main(int(sys.argv[1]))
