from pathlib import Path
from hashlib import sha256
import sys

files = list(map(Path, sys.argv[1:]))
assert len(files) == 3
hashes = (
    "ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1",
    "ee1f6e20b215b1cf5517673d28381069f7451e8655054b8bbedcdee00e856e86",
    "c6328652db2cd7f86bbc11f20cb23aee653dd162c2cb83107cd6d787c576d147",
)
for path, value in zip(files, hashes):
    assert sha256(path.read_bytes()).hexdigest() == value
sys.argv = [str(files[2]), str(files[0]), str(files[1]), "--check"]
ns = {}
exec(compile(files[2].read_bytes(), str(files[2]), "exec"), ns)
src = ns["src"]

def edit(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)

extra = r'''
from bisect import bisect_left
winner_targets = {}
deltas = []

def sparse_cut(line, x, y, V, ell):
    if ell == 1: return F(0)
    b = 1 + V/(1-ell)
    U = F(43*127, 42*126)
    if b >= U: return F(0)
    n = 7*sum(map(int,line))
    H = Counter()
    for j,(a,d) in enumerate(zip(x,y)):
        w = int(line[j//7])
        if w: H[int(a),int(d)] += w
    A,B = [0]*43,[0]*127
    for (i,j),w in H.items():
        A[i] += w
        B[j] += w
    assert sum(A) == sum(B) == n

    f = U/n
    mul = f.numerator*b.denominator
    den = f.denominator*b.denominator
    offset = b.numerator*f.denominator
    Y = sorted(mul*t for t in B)
    S = [list(accumulate((t**j for t in Y),initial=0)) for j in range(4)]
    two = three = 0
    for a in A:
        z = mul*(n-a)-offset
        k = bisect_left(Y,z)
        two += z*z*S[0][k]-2*z*S[1][k]+S[2][k]
        three += z**3*S[0][k]-3*z*z*S[1][k]+3*z*S[2][k]-S[3][k]
    for (i,j),w in H.items():
        z = mul*(n-A[i]-B[j])-offset
        p,q = max(0,z+mul*w),max(0,z)
        two += p*p-q*q
        three += p**3-q**3
    return ((1-ell/b)/(ell*b*b)*F(two,43*127*den**2)
            + F(three,43*127*den**3)/(b**3*U))

def screen(i,inv,old,T,back,oldrow,out,details,x,y):
    _,rc,counts,start,_,_,_ = keys[i]
    mass = np.zeros(len(T),dtype=np.int64)
    for u,v in winner_targets[i].values():
        bins = np.bincount(inv[u]*ng+v,minlength=len(old)*ng)
        w = np.add.reduceat(bins.reshape(len(old),ng)[:,rc]*counts,start,axis=1)
        np.add.at(mass,back,w.ravel())
    cuts = np.zeros(len(T),dtype=np.int64)
    for r in np.argsort(-mass,kind="stable")[:160]:
        if mass[r] == 0: break
        k,V,ell,_ = details[int(oldrow[r])]
        assert out[r] >= 0
        m = F(k,1575)/d0
        J = K5*(sharp_inverse(V,ell)-sparse_cut(T[r],x,y,V,ell))/m
        assert J >= K5/m
        cuts[r] = max(0,int(out[r])-up_score(envelope(m,J)))
    deltas.append(cuts[back])
'''
edit("def bucket_column(", extra+"\ndef bucket_column(")
edit("    return inv,old,out[back].reshape(len(old),nb),len(T),called",
     """    screen(i,inv,old,T,back,oldrow,out,details,x,y)
    return inv,old,out[back].reshape(len(old),nb),len(T),called""")
edit("    Qs=[]; Bs=[]", """    Qs=[]; Bs=[]
    for i in range(36): winner_targets[i]={}
    for r in (23,131,11):
        j=eligible(r)
        best=kscores[j[0]].copy()
        who=np.full(best.shape,j[0],dtype=np.uint8)
        for i in j[1:]:
            sw=kscores[i]>best
            best[sw]=kscores[i][sw]
            who[sw]=i
        for i in j: winner_targets[i][r]=np.nonzero(who==i)
""")
edit('    print("bucket tables sha256",',
     '''    assert digest([a for u,l,t,_,_ in Bs for a in (u,l,t)]) == (
        "68014fc60d9299642cb51427d05ebd9b9345c7bb8f11debe2bfa471c15d12e95")
    print("bucket tables sha256",''')
edit("        vals=[0]*10", "        vals=[0]*11")
edit("            vals[9]+=radix*int(w2@Bh[i])+int(w2@Bl[i])",
     """            vals[9]+=radix*int(w2@Bh[i])+int(w2@Bl[i])
            d=deltas[i]
            assert M*int(d.max())<2**63
            vals[10]+=int(w2@d)""")
edit("        out[j]=vals", """        vals[10]=vals[9]-vals[10]
        assert vals[10]<=vals[9]
        out[j]=vals""")
edit('    print("max grid plateau width at 1e18",',
     '''    old=[out[j][9] for j in js]
    new=[out[j][10] for j in js]
    assert sum(new)==15641421636029034686665985
    assert max(new)==73280989903780501662171
    assert [r for r,v in enumerate(new) if v==max(new)]==[23,131]
    print("new",up(sum(new),100*216*M),up(max(new),100*M))
    print("max grid plateau width at 1e18",''')
exec(compile(src,"screen1440","exec"),{})
