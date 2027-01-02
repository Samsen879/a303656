"""Here after radialgrid.sh 1,2,3:
python3 -I -B -S code/radialgridcheck.py | cmp - code/receipts/radialgrid_check.txt
Independent reversed shifts adapted from siftcheck.py, including the extra tail vector.
"""
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairedsift import S,mask,extraction,fk,tag,subprocess
def up(t,d):
    return (t+d-1)//d
def ceilroot(x):
    return isqrt(x-1)+1 if x else 0
L=1<<44
from pairedsift import ranges
def check(c):
    base='.work/radialgrid_'+str(c)+'.test'
    lines=Path(base).read_text().splitlines()
    assert lines[0]=='grid,105,137,4,%s,%s'%(c,S)
    R,P,h,N=105,137,4,48;dims=R,P,h,c
    ans={(r[0],int(r[1])):tuple(map(int,r[2:])) for r in (l.split(',') for l in lines[1:])}
    assert len(ans)==13 and len(lines)==14
    paid={j:[0]*11 for j in ans}
    W=[[int(i==0 and a==1)*L for a in range(R)] for i in range(N+1)]
    T=[[mask(a,c,R)*L*int(i==0) for a in range(R)] for i in range(N+1)]
    for p in fk.primes_upto(P)[1:]:
        b=(p**h).bit_length()
        # reverse lookup lists instead of scatter updates
        pre=[[] for _ in range(R)]
        for a in range(R):pre[p*a%R].append(a)
        H=[[0]*R for _ in range(N+1)];H[N]=[up(sum(map(sum,W)),p-1)]*R
        for i in range(b,N):
            H[i]=[up(sum(H[i-b][j]+W[i-b][j] for j in v),p) for v in pre]
        for _ in range(52):
            H[N]=[up(sum(H[t][j]+W[t][j] for t in range(N-b,N+1) for j in v),p) for v in pre]
        M,D=(4,3) if p<=31 else (2,1)
        v=[[up((D*p-M)*M*x+(p-1)*M*D*y,D*D*p*p) for x,y in zip(a,g)]
           for a,g in zip(W,H)]
        for i in range(b,N):
            for a,l in enumerate(pre):W[i][a]+=sum(v[i-b][j] for j in l)
        for a,l in enumerate(pre):W[N][a]+=sum(v[t][j] for t in range(N-b,N+1) for j in l)
        B=[[up(max(T[0]),p-1)]*R]
        for _ in range(52):
            B[0]=[up(B[0][a*p%R]+T[0][a*p%R],p) for a in range(R)]
        for i in range(1,N+1):
            j=max(0,i-b)
            B.append([up(B[j][a*p%R]+T[j][a*p%R],p) for a in range(R)])
        for i in range(N+1):
            for a in range(R):
                T[i][a]+=B[i][a] if R%p==a%p==0 else up(M*B[i][a],D)
        if p>97:
            for (key,j) in ans:
                z=0
                for i in range(N+1):
                    if key=='H' and i<j*h:continue
                    k={'H':0,'T':j*h,'J':max(0,j*h-i-b)}[key]
                    z+=sum(x*up(T[k][a*p%R]**2,L) for a,x in enumerate(W[i]))
                paid[key,j][tag(p)]+=up(S*z,p*p*L*L)
    rows=Path(base+'.ranges').read_text().splitlines()
    assert tuple(map(int,rows[0].split()))==(P,h,len(rows)-1,S)
    for d in range(1,R+1):
        if R%d:continue
        sel=[a for a in range(R) if gcd(a,R)==d]
        def collapse(x,t):
            def norm(row):
                z=[row[a]*(S//L) for a in sel]
                if not t:return max(z)
                if t==1:return sum(z)
                v=sum(r**t for r in z)
                return ceilroot(ceilroot(v)) if t==4 else ceilroot(v)
            return list(map(norm,x))
        F=[collapse(T,k) for k in [0,4,2]]
        G=[collapse(W,k) for k in [1,2,0]]
        # Accumulate W before projecting, using direct sums of the disjoint bins.
        Sum=[[sum(W[k][j] for k in range(i,N+1)) for j in range(R)] for i in range(N+1)]
        C=[collapse(Sum,k) for k in [1,2,0]]
        for row in rows[1:]:
            g,b,s,z,w=map(int,row.split())
            y=up(s+z,2)
            for col in F+C:
                a=[up(s*col[0],S-y)]
                for i in range(1,N+1):
                    j=max(i-b,0)
                    a.append(up(s*col[j]+y*a[j],S))
                col[:]=[x+v for x,v in zip(col,a)]
            for col in G:
                a=[0]*(N+1)
                for i in range(N):
                    a[min(i+b,N)]+=s*col[i]+y*up(a[i],S)
                for i in range(N):col[i]+=up(a[i],S)
                col[N]+=up(a[N]+s*col[N],S-y)
            V=[[x*x for x in col] for col in F]
            for key,k in ans:
                if key=='J':
                    t=0
                    for i in range(N+1):
                        j=max(0,k*h-i-b)
                        t+=min(G[l][i]*V[l][j] for l in range(3))
                else:
                    i,j=(k*h,0) if key=='H' else (0,k*h)
                    t=min(C[l][i]*V[l][j] for l in range(3))
                paid[key,k][g]+=up(w*t,S**3)
    for j in ans:assert tuple(paid[j])==ans[j],(j,paid[j],ans[j])
    print('end to end',dims,'all',len(ans)*11,'integer prices PASS')
if __name__=='__main__':
    for c in (1,2,3):
        check(c)
    for e in ('.test.ranges','.ranges'):
        f=['.work/radialgrid_'+str(c)+e for c in (1,2,3)]
        assert len({Path(p).read_bytes() for p in f})==1
        ranges(f[0])
