"""Here: python3 -I -B -S code/iidcheck.py .work/iid_24_1_400_test.txt"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markscheck import rate,ratio,maximum,parse,S,T,M,Q
import marksinitial
def test(path):
    k,policy=Path(path).read_text().splitlines()[1].split()
    assert k=='iid'
    J,groups,steps,meta,ref=parse(path)
    assert J==(24,1,101,1)
    A=625;n=24;size=A*24
    reports=Counter()
    def jump(X,p,q,b):
        mx=max(X)
        K=1
        while 2*(K+2)*mx>512*p**K:K+=1
        W=[512]*size
        for k in range(1,K+1):
            r=(k+1).bit_length()-1
            f=F(2**(r+1),k+1)-1
            wt=F(T*(q-1),q*p**(k-1)*(k+1))
            l=ceil(f*wt)
            u=ceil((1-f)*wt)
            ids=[[min(j+a*b,n) for a in range(k+1)] for j in range(25)]
            Y=[0]*size
            # Direct lookup of the full inverse image of each target.
            for a in range(24):
                s=min(M,a+r)*A;t=min(M,a+r+1)*A
                y=a*A
                for i in range(0,A,25):
                    for j in range(25):
                        v=sum(X[s+i+w]*l+X[t+i+w]*u for w in ids[j])
                        Y[y+i+j]=-(-v//T)
                for i in range(25):
                    for j in range(25):
                        W[y+25*i+j]+=sum(Y[y+25*w+j] for w in ids[i])
        reports['ops']+=1
        return W
    tables=[]
    for hue in range(3):
        W=[(S>>37)*(8*Q if m==M else min(5<<m,8*Q)) for m in range(M+1) for _ in range(A)]
        for p,q,b,count,summ in reversed(groups):
            V=jump(W,p,q,b)
            w,lam=rate(p)
            @lru_cache(None)
            def price(m,i,j):
                a=w*2**m/p
                t=F(1) if p<=97 else F(int(policy),1000)*min(1,2/a)
                if m==M:t=F(0)
                c=lam*w
                f1,f2=(F(2),F(1)) if m==M else ((a,0) if a<=1 else (2-1/a,1-1/a))
                y,z=(F(1,p**(h-1)) if p>97 else F(0) for h in (i,j))
                x=F(p,p-1)
                h=int(y==1)+int(z==1)
                fee=F(0)
                if h:
                    cnt=int(z==1 and hue>0)+int(y==1 and hue==2)
                    fee=(f1 if h==2 else f2)*(1-ratio(101,p)*cnt/h)
                if m<M and a<=1:fee+=a*(x*x*y*z-int(h==2))
                else:fee+=x*(y+z)-h
                mix=1 if h==1 else y*(1-z)+(1-y)*z
                fee+=c*t*mix*min(x/2,a*x*x/4)
                loss=c/a*t*(2-t)*(1-y)*(1-z)
                return ceil(S*fee),int(S*loss/4096**2)
            G=[]
            stepsizes=[max(1,ceil(F(n-i,b))) for i in range(25)]
            for m in range(24):
                for i,j in product(stepsizes,repeat=2):
                    v,c=price(m,i,j)
                    pos=len(G);d=max(0,V[pos]-W[pos])
                    h=maximum(d,c,0) if p>31 else -((-4*d)//3)
                    G.append(-(-(v+h)*summ//T))
            W=[x+y for x,y in zip(W,G)]
            for j in range(2,count+1):
                if max(G)<=1024:
                    W=[v+64 for v in W];break
                V=jump(G,p,q,b)
                f=-(-2*summ//j)
                G=[-(-f*t//T) for t in V]
                W=[x+y for x,y in zip(W,G)]
            for m in (0,3,8,16,21,23):
                for i,j in ((0,24),(0,0),(12,6),(24,24)):
                    assert steps[hue,p,q,m,i,j]==W[m*A+i*25+j]
                    reports['entries']+=1
        tables.append(W)
    print('operators entries',reports['ops'],reports['entries'],'PASS',flush=True)
    marksinitial.check(tables,meta,ref,101,True)
if __name__=='__main__':test(sys.argv[1])
