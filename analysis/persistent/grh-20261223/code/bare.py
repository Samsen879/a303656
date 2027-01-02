"""Here: python3 -I -B -S code/bare.py 3072 | cmp - code/receipts/bare3072.txt"""
from collections import Counter
from math import ceil,isqrt
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import load,kept_count,root,counted
from cost39 import factor
def sqrtup(x):
    z=1<<96
    a=isqrt(int(x*z*z))
    assert F(a,z)**2<=x<F(a+1,z)**2
    return F(a+1,z)
def norm(u):
    return sum(x*x for x in u)
def plan(J=256,n=1024):
    assert (J,n)==(256,1024)
    v=[]
    for i,c in enumerate([0,1,0,2]):
        rec=(root/f'exactcap{c}_check.txt').read_text().splitlines()
        assert rec[-1].endswith(' PASS')
        line,=[r.split() for r in rec if r.startswith(f'best {J} {n} ')]
        v.append(int(line[3+2*i]))
    assert v==[10431910,11854088,9436738,10167157]
    print('post (1407) x1e8',*v)
    # Undo the old arm, then keep the part in PLAINPOWER (1528), (1534).
    from ordscale import cap
    a=cap(J)
    assert a==F(652790895,10**12)
    b=F(min(v)+62309,10**8)-a
    assert b>F(943,10000)
    print('common x1e12',int(b*10**12),'use',94300000000)
    assert (F(21,10))**3>9 and 50**3<300001
    assert F(3,2)**2>2+F(1,300001)
    assert F(21,10)**3<16
    # Extra price if the bottom bins are merged, using the floor at hg=2^27.
    from jointscale import Htable
    H=Htable()
    new=5*H[27]*F(21,10<<18)
    light=5*H[18]/(1<<18)
    assert new-light<F('0.00051')
    v0=F(1005096607+2111370378,10**12)+new-light
    assert v0<F('0.00363') and F(9,100)+v0<F(943,10000)
    print('joint (256,5) x1e12',ceil(v0*10**12),'finite energy',81,10000)
def chunks(n):
    assert 1536<=n<=8192 and n%512==0
    U=[F(0)]*35
    lower=F(0);total=0
    for a in range(1024,n,512):
        b=a+512;k=kept_count(a,b)
        rows=Counter();u=[F(0)]*35
        L=F(0);nB=0
        i=a
        while i<b:
            name,=root.glob(f'fold{i}_[0-9]*.csv')
            tag,g,_,c,v,_=load(name)
            r=tag[2]
            assert tag==('range',i,r,k,1) and i<r<=b and sum(c.values())==sum(v.values())
            i=r
            nB+=sum(v.values());rows.update(c)
            for s in range(k,35):
                t=g[s]['Gi']*factor(s)
                L+=t;u[s]+=sqrtup(t)
        assert counted(a,b,nB)
        for s in range(2,k):
            tag,g,_,c,_,_=load(root/f'low{a}_{b}_{s}_{s+1}.csv')
            assert tag==('low',a,b,s,s+1) and rows[s]==c[s]
            t=g[s]['Gi']*factor(s)
            L+=t;u[s]=sqrtup(t)
        tiny=[]
        for t in [a,b]:
            tag,g,_,c,_,_=load(root/f'tiny0_{t}_0_2.csv')
            assert tag==('fused',0,t,0,2)
            tiny.append(g)
        for s in range(2):
            assert rows[s]==tiny[1][s]['new']-tiny[0][s]['new']
            u[s]=sqrtup((tiny[1][s]['Gi']-tiny[0][s]['Gi'])*factor(s))
        assert all(v>=0 for v in u) and nB==sum(rows.values())
        total+=nB
        # All per-vector numerators are upward multiples of 2^-64.
        bits=22 if b<=4096 else 21
        assert b<<30<=1<<(64-bits)
        lower+=L/(1+F(1,2**bits))**2
        for s in range(2,35):U[s]+=u[s]
        t0=load(root/'tiny0_1024_0_2.csv')[1]
        for s in range(2):
            U[s]=sqrtup((tiny[1][s]['Gi']-t0[s]['Gi'])*factor(s))
        print('window',a,b,nB,'upper x1e15',
           *(ceil(10**15*x) for x in [norm(u[:2]),norm(u[2:8]),norm(u[8:]),norm(u),sqrtup(norm(u))]))
        assert counted(1024,b,total)
        print('from 1024',b,total,'x1e15',int(lower*10**15),ceil(norm(U)*10**15),
              ceil(sqrtup(norm(U))*10**15),'ppb of .0081',ceil(norm(U)*10**13/81))
if __name__=='__main__':
    plan()
    chunks(int(sys.argv[1]))
