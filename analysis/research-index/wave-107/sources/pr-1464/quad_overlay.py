from hashlib import sha256
from pathlib import Path
import sys

p = Path(sys.argv[1])
raw = p.read_bytes()
assert sha256(raw).hexdigest() == (
    "080e83bbb9e9f5d924b8f481e4891236f1a93a3c9e5c29983af7e621192f4b78"
)
base = raw.decode()
last = 'exec(compile(s,"screen416","exec"),{})\n'
assert base.endswith(last)
sys.argv = sys.argv[1:]
ns = {}
exec(base[:-len(last)], ns)
s = ns["s"]

def ed(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)

kernel = r'''
from itertools import combinations
from math import comb
quad_winners={}
quad_rows={}
quad_stats={}

def qcut(H,marks,V,ell):
    if ell==1: return F(0)
    n=sum(H.values())
    b=1+V/(1-ell)
    fac=(1-ell/b)/(ell*b*b)
    owner={(0,1,2):(0,1),(0,1,3):(0,3),(0,2,3):(0,2),(1,2,3):(1,2)}
    dims=tuple(range(4))
    E={I:Counter() for I in combinations(dims,2)}
    L={I:Counter() for I in combinations(dims,3)}
    A=[[0]*p for p in marks]
    for t,w in H.items():
        for i,a in enumerate(t): A[i][a]+=w
        for S in (E,L):
            for I in S: S[I][tuple(t[i] for i in I)]+=w
    U=prod(F(p,p-1) for p in marks)
    if b>=U: return F(0)
    u=U/n
    m=u.numerator*b.denominator
    q=u.denominator*b.denominator
    off=b.numerator*u.denominator
    G=[Counter(m*t for t in a) for a in A]

    def hist(I):
        out=Counter({0:1})
        for i in I:
            nxt=Counter()
            for x,a in out.items():
                for y,c in G[i].items(): nxt[x+y]+=a*c
            out=nxt
        return out

    def prefix(C):
        Y=sorted(C)
        S=[[0] for _ in range(4)]
        for y in Y:
            for k in range(4): S[k].append(S[k][-1]+C[y]*y**k)
        def ask(z,r):
            j=bisect_left(Y,z)
            return sum((-1)**k*comb(r,k)*z**(r-k)*S[k][j] for k in range(r+1))
        return ask

    comp=lambda I:tuple(i for i in dims if i not in I)
    head,back=hist((0,1)),prefix(hist((2,3)))
    Q={I:prefix(hist(comp(I))) for I in list(E)+list(L)}
    moments=[]
    for r in (2,3):
        def h(z): return max(0,z)**r
        z0=m*n-off
        base=sum(w*back(z0-x,r) for x,w in head.items())
        pair=tri=quad=0
        for I,C in E.items():
            k=Q[I]
            for t,w in C.items():
                z=z0-m*sum(A[i][a] for i,a in zip(I,t))
                pair+=k(z+m*w,r)-k(z,r)
        for I,C in L.items():
            k,P0=Q[I],owner[I]
            for t,w in C.items():
                e=E[P0][tuple(t[I.index(i)] for i in P0)]
                assert e>=w
                z=z0-m*sum(A[i][a] for i,a in zip(I,t))
                tri+=k(z+m*(e-w),r)-k(z+m*e,r)
        for t,w in H.items():
            z=z0-m*sum(A[i][a] for i,a in enumerate(t))
            quad+=h(z+m*w)-h(z)
        assert base>=0 and pair+tri>=0 and quad>=0
        moments.append(F(base+pair+tri+quad,prod(marks)*q**r))
    return fac*moments[0]+moments[1]/(b**3*U)

def pick_quad(i,inv,old,T,back,oldrow,out,details,cuts,more,lat):
    groups=quad_winners[i]
    quad_rows[i]=[]
    if not groups: return
    _,rc,counts,start,_,nb,_=keys[i]
    pq=(43,127,883,211)
    assert tuple(P5[j] for j in (0,1,4,2))==pq
    flat=lat[:,:,[0,1,4,2]].reshape(11025,4)
    mass=np.zeros(len(T),dtype=np.int64)
    weights=np.zeros((len(old),nb),dtype=np.int64)
    for grid in groups:
        u,v=np.nonzero(grid)
        f=np.bincount(inv[u]*ng+v,minlength=len(old)*ng).reshape(len(old),ng)
        weights+=np.add.reduceat(f[:,rc]*counts,start,axis=1)
    np.add.at(mass,back,weights.ravel())
    hot={int(r) for r in np.argsort(-mass,kind="stable")[:8] if mass[r]>0}
    if not hot: return
    grid=np.logical_or.reduce(groups)
    valid=np.isin(back,list(hot)).reshape(len(old),nb)
    histmap={tuple(map(int,t)):j for j,t in enumerate(right_profiles[i])}
    pk=prepared[i][1]
    hits=[]
    nseen={h:0 for h in hot}
    phase=phases[i]
    seeds=[]
    for p in P:
        u=np.array([pow(3,phase[0]+2*j,p) for j in range(315)])[:,None]
        v=np.array([pow(5,phase[1]+18*j,p) for j in range(5)])[None,:]
        seeds.append((u+v)%p)
    U3=prod(F(p,p-1) for p in pq[:3])
    for rv,t in enumerate(RR):
        j=histmap[tuple(vector((1,1,1),pk(*t)))]
        for u in np.flatnonzero(valid[inv,j] & grid[:,ri[rv]]):
            h=int(back[inv[u]*nb+j])
            if nseen[h]>=12: continue
            nseen[h]+=1
            k,V,ell,_=details[int(oldrow[h])]
            if ell==1: continue
            target=LL[u]+t
            live=np.logical_and.reduce([a!=v for a,v in zip(seeds,target)])
            assert int(live.sum())==k
            rows=flat[np.tile(live,(1,7)).ravel()]
            assert len(rows)==7*k
            b=1+V/(1-ell)
            c4=np.bincount(rows[:,3],minlength=211)
            D=max(F(0),211*U3*F(int(c4.max()),7*k)-1)/210**2
            cap=(V+D)/(ell*b*b)
            m=F(k,1575)/d0
            J0=K5*max(F(1),sharp_inverse(V,ell)-cap)/m
            s0=int(out[h])-int(cuts[h])-int(more[h])
            room=max(0,s0-up_score(envelope(m,J0)))
            if room:
                hits.append((room*sum(int(g[u,ri[rv]]) for g in groups),
                             int(mass[h]),int(u),rv,h,room,rows))
        if all(nseen[h]>=12 for h in hot): break
    for _,__,u,rv,h,room,rows in sorted(
            hits,key=lambda a:(-a[0],-a[1],a[2],a[3]))[:12]:
        k,V,ell,_=details[int(oldrow[h])]
        m=F(k,1575)/d0
        cut=qcut(Counter(map(tuple,rows.tolist())),pq,V,ell)
        J=K5*(sharp_inverse(V,ell)-cut)/m
        assert J>=K5/m
        s0=int(out[h])-int(cuts[h])-int(more[h])
        s4=up_score(envelope(m,J))
        dec=max(0,s0-s4)
        assert dec<=room
        quad_rows[i].append((u,rv,dec))
        if dec and i not in quad_stats:
            quad_stats[i]=(phase,u,rv,s0,s4,dec,room)
'''

entry = 'def screen(i,inv,old,T,back,oldrow,out,details,x,y,z):'
ed(entry, kernel+'\n'+entry.replace('x,y,z):','x,y,z,lat):'))
line = '    triple_counts.append((tested,int((more>0).sum())))'
ed(line, line+'\n    pick_quad(i,inv,old,T,back,oldrow,out,details,cuts,more,lat)')
line = '    screen(i,inv,old,T,back,oldrow,out,details,x,y,lat[:63,::5,4].ravel())'
ed(line, line[:-1]+',lat)')
ed('    for i in range(36): winner_targets[i]={}', '''    quad_winners.update({i:[] for i in range(36)})
    for r in (35,143,23,131):
        j=eligible(r)
        best=kscores[j[0]].copy()
        who=np.full(best.shape,j[0],dtype=np.uint8)
        for i in j[1:]:
            sw=kscores[i]>best
            best[sw]=kscores[i][sw]
            who[sw]=i
        for i in j: quad_winners[i].append(who==i)
    for i in range(36): winner_targets[i]={}''')
ed('        vals=[0]*12','        vals=[0]*13')
line = '            vals[11]+=int(w2@d3)'
ed(line, line+'\n            vals[12]+=sum(dec for u,rv,dec in quad_rows[i] if winner[u,ri[rv]]==i)')
ed('        assert vals[11]<=vals[10]<=vals[9]', '''        vals[12]=vals[11]-vals[12]
        assert vals[12]<=vals[11]<=vals[10]<=vals[9]''')
line = '    print("triple",*nums)'
ed(line,line+'''
    qq=[out[j][12] for j in js]
    assert len(qq)==216 and all(a>=b for a,b in zip(nn,qq))
    assert sum(len(v) for v in quad_rows.values())==156
    assert sum(d>0 for v in quad_rows.values() for _,__,d in v)==156
    assert sum(a>b for a,b in zip(nn,qq))==159
    assert sum(nn)-sum(qq)==13513706914306
    assert sum(qq)==15641421317531544207558399
    assert max(qq)==qq[35]==qq[143]==73280987802786772131906
    assert [r for r,x in enumerate(qq) if x==max(qq)]==[35,143]
    assert (up(sum(qq),100*216*M),up(max(qq),100*M))==(
        224883760290295,227576254883171)
    print("quad",up(sum(qq),100*216*M),up(max(qq),100*M))
''')
exec(compile(s,"quad216","exec"),{})
