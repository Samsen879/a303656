from pathlib import Path
from hashlib import sha256
import sys

paths = list(map(Path, sys.argv[1:]))
hashes = (
    "82aa88b0daa3bc58b42ff273ca3d046c9c6af48a6eaebbfb799a59c3628dafc2",
    "ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1",
    "ee1f6e20b215b1cf5517673d28381069f7451e8655054b8bbedcdee00e856e86",
    "c6328652db2cd7f86bbc11f20cb23aee653dd162c2cb83107cd6d787c576d147",
)
assert len(paths) == len(hashes)
for path, digest in zip(paths, hashes):
    assert sha256(path.read_bytes()).hexdigest() == digest
s = paths[0].read_text()
sys.argv = [str(p) for p in paths]

def edit(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)

kernel = r'''
from math import comb
def triple_cut(line,x,y,z,V,ell):
    if ell==1: return F(0)
    b=1+V/(1-ell)
    marks=(43,127,883)
    U=prod(F(p,p-1) for p in marks)
    if b>=U: return F(0)
    H=Counter()
    for j,t in enumerate(zip(x,y,z)):
        w=int(line[j//7])
        if w: H[tuple(map(int,t))]+=w
    n=7*sum(map(int,line))
    assert sum(H.values())==n
    A=[[0]*p for p in marks]
    E={(0,1):Counter(),(0,2):Counter(),(1,2):Counter()}
    for t,w in H.items():
        for i in range(3): A[i][t[i]]+=w
        for i,j in E: E[i,j][t[i],t[j]]+=w
    f=U/n
    m=f.numerator*b.denominator
    den=f.denominator*b.denominator
    off=b.numerator*f.denominator
    G=[Counter(m*t for t in a) for a in A]
    tail=Counter()
    for s,v in G[1].items():
        for t,w in G[2].items(): tail[s+t]+=v*w
    def prefix(C):
        Y=sorted(C)
        S=[list(accumulate((C[y]*y**k for y in Y),initial=0)) for k in range(4)]
        def ask(t,d):
            a=bisect_left(Y,t)
            return sum((-1)**k*comb(d,k)*t**(d-k)*S[k][a] for k in range(d+1))
        return ask
    B=prefix(tail)
    Q=[prefix(g) for g in G]
    moments=[]
    for d in (2,3):
        def h(t): return max(0,t)**d
        v=sum(w*B(m*n-off-s,d) for s,w in G[0].items())
        for (i,j),e in E.items():
            q=Q[3-i-j]
            for (s,t),w in e.items():
                u=m*(n-A[i][s]-A[j][t])-off
                v+=q(u+m*w,d)-q(u,d)
        for t,w in H.items():
            u=m*(n-sum(A[i][t[i]] for i in range(3)))-off
            shifts=[m*e[t[i],t[j]] for (i,j),e in E.items()]
            v+=h(u+sum(shifts)-m*w)-h(u)-sum(h(u+a)-h(u) for a in shifts)
        assert v>=0
        moments.append(F(v,prod(marks)*den**d))
    return (1-ell/b)*moments[0]/(ell*b*b)+moments[1]/(b**3*U)

triple_deltas=[]
triple_counts=[]
'''

entry = "def screen(i,inv,old,T,back,oldrow,out,details,x,y):"
edit(entry, kernel+"\n"+entry.replace("x,y):", "x,y,z):"))
edit('    for r in np.argsort(-mass,kind="stable")[:160]:',
     '''    more = np.zeros(len(T),dtype=np.int64)
    tested=0
    for rank,r in enumerate(np.argsort(-mass,kind="stable")[:160]):''')
edit("    deltas.append(cuts[back])",
     """        if rank<32:
            tested+=1
            J3=K5*(sharp_inverse(V,ell)-triple_cut(T[r],x,y,z,V,ell))/m
            assert J3>=K5/m
            s2=int(out[r])-int(cuts[r])
            more[r]=max(0,s2-up_score(envelope(m,J3)))
            assert 0<=more[r]<=s2
    deltas.append(cuts[back])
    triple_deltas.append(more[back])
    triple_counts.append((tested,int((more>0).sum())))""")
edit("    screen(i,inv,old,T,back,oldrow,out,details,x,y)",
     "    screen(i,inv,old,T,back,oldrow,out,details,x,y,lat[:63,::5,4].ravel())")
edit('edit("        vals=[0]*10", "        vals=[0]*11")',
     'edit("        vals=[0]*10", "        vals=[0]*12")')
edit("            vals[10]+=int(w2@d)",
     """            vals[10]+=int(w2@d)
            d3=triple_deltas[i]
            assert M*int(d3.max())<2**63
            vals[11]+=int(w2@d3)""")
edit("        assert vals[10]<=vals[9]",
     """        vals[11]=vals[10]-vals[11]
        assert vals[11]<=vals[10]<=vals[9]""")
line = '    print("new",up(sum(new),100*216*M),up(max(new),100*M))'
edit(line, line+"""
    nn=[out[j][11] for j in js]
    assert len(nn)==216 and all(a>=b for a,b in zip(new,nn))
    assert sum(a for a,b in triple_counts)==sum(b for a,b in triple_counts)==416
    assert sum(a>b for a,b in zip(new,nn))==159
    assert sum(new)-sum(nn)==318483976772193280
    assert sum(nn)==15641421317545057914472705
    assert max(nn)==73280987802970795973267
    assert [i for i,x in enumerate(nn) if x==max(nn)]==[35,143]
    nums=up(sum(nn),100*216*M),up(max(nn),100*M)
    assert nums==(224883760290489,227576254883743)
    print("triple",*nums)
""")
exec(compile(s,"screen416","exec"),{})
