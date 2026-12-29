"""Here: python3 -I -B -S code/squareall.py 3072 | cmp - code/receipts/squareall3072.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from contextlib import redirect_stdout
import sys,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rangesquare import read
from bare import sqrtup,load,kept_count,root,counted,norm,factor
def run(n):
    assert n in (3072,4096)
    with redirect_stdout(io.StringIO()):
        grids=[read(n,s)[0][0]for s in range(8)]
    print('b N low high_dropped high_CS total_lower total_upper norm_upper x1e15')
    U=[F()]*35;L=F();N=0
    for a in range(1024,n,512):
        b=a+512;k=kept_count(a,b)
        i=a
        while i<b:
            name,=root.glob(f'fold{i}_[0-9]*.csv')
            tag,g,_,c,v,_=load(name)
            t=tag[2]
            assert tag==('range',i,t,k,1) and i<t<=b and sum(c.values())==sum(v.values())
            i=t
            N+=sum(v.values())
            for s in range(k,35):
                f=factor(s)*g[s]['Gi']
                U[s]+=sqrtup(f)
                L+=f
        for s in range(8,k):
            tag,g,_,_,_,_=load(root/f'low{a}_{b}_{s}_{s+1}.csv')
            assert tag==('low',a,b,s,s+1)
            f=factor(s)*g[s]['Gi']
            U[s]+=sqrtup(f)
            L+=f
        assert counted(1024,b,N)
        h=b//512-2
        low=sum(sum(row[:h]) for z in grids for row in z[:h])
        den=(1+F(1,2**22))**2
        lower=(L+low)/den
        upper=low+norm(U)
        print(b,N,ceil(low*10**15),int(L*10**15/den),ceil(norm(U)*10**15),int(lower*10**15),ceil(upper*10**15),ceil(sqrtup(upper)*10**15))
        old,=[x.split() for x in (root/f'bare{n}.txt').read_text().splitlines() if x.startswith('from 1024 '+str(b)+' ')]
        assert int(old[3])==N and F(int(old[5]),10**15)<lower<=upper<F(int(old[6]),10**15)
if __name__=='__main__':run(int(sys.argv[1]))
