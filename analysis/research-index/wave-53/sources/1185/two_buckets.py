from hashlib import sha256
from pathlib import Path
import sys

raw = Path(sys.argv[2]).read_bytes()
assert sha256(raw).hexdigest() == (
    "ee1f6e20b215b1cf5517673d28381069f7451e8655054b8bbedcdee00e856e86")
tail = 'exec(compile(src, "refined_367_replay.py", "exec"))'
init = raw.decode().rstrip("\n")
assert init.endswith(tail)
ns = {}
exec(init[:-len(tail)], ns)
src = ns["src"]

def edit(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)

edit("def up_score(x):", """def convex_marker_inverse(V,ell,H,n):
    if ell==1:
        return F(1)
    p=43
    b=1+V/(1-ell)
    d=(p-1)*n
    B,D=b.numerator,b.denominator
    live=Counter(p*(n-int(h)) for h in H)
    weighted=F(0)
    for a,k in live.items():
        excess=a*D-d*B
        if excess>0:
            weighted+=F(k*excess*excess)*(1-ell*F(d,a))
    answer=sharp_inverse(V,ell)-weighted/(p*ell*(d*B)**2)
    assert answer>=1
    return answer

def up_score(x):""")
edit("(len(T),8)", "(len(T),9)")
edit("q[good[j]]=first+extra+[final]",
"""convex_J=K5*convex_marker_inverse(V,ell,H43[j],7*k)/m
        convex_final=up_score(envelope(m,convex_J))
        assert convex_J<=J2 and convex_final<=final
        if i==5 and row==[69,57,66,66,54,69,69,57,69,66,57,66,69,57,69,69,54,66,66,57,69]:
            assert (final,convex_final)==(23274095035629925,23274090531659224)
        q[good[j]]=first+extra+[final,convex_final]""")
edit("vals=[0]*8", "vals=[0]*9")
edit("for col in range(8):", "for col in range(9):")
edit("if col<4: assert frac==(",
     "if col==7: assert frac==(224883859964835,227576361000963)\n"
     "        if col<4: assert frac==(")
assert sha256(src.encode()).hexdigest() == (
    "94648055352c34ede4fb87ce04ece9bab9ebc72db5f8165c079aece0983d4f4d")

edit("keys=[]; kscores=[]", "keys=[]; kscores=[]; right_profiles=[]")
edit("ub,bi=np.unique(right,axis=0,return_inverse=True)",
     "ub,bi=np.unique(right,axis=0,return_inverse=True)\n"
     "    right_profiles.append(ub)")
edit("def one_scores(i):", """def fine_shape(i):
    phi=phases[i]
    ai,rc,counts,start,na,nb,T=keys[i]
    a={label(phi,j,0,7):j for j in range(3)}
    b={label(phi,j,0,19):j for j in range(9)}
    F63=np.array([[int(a.get(x,-1)!=h%3 and b.get(y,-1)!=h%9)
                   for h in range(63)] for x,y in LL],dtype=np.int16)
    L,inv=np.unique(F63,axis=0,return_inverse=True)
    old=np.full(len(L),-1,dtype=np.int64)
    for j,x in enumerate(inv):
        assert old[x] in (-1,ai[j])
        old[x]=ai[j]
    assert np.array_equal(L.reshape(-1,3,21).sum(axis=1),lhs[i][np.unique(ai,return_index=True)[1]][:,np.arange(21)%3][old])
    U=(L[:,None,:]*right_profiles[i][None,:,np.arange(63)%21]).reshape(-1,63)
    assert np.array_equal(U.reshape(-1,3,21).sum(axis=1),T.reshape(na,nb,21)[old].reshape(-1,21))
    return inv,old,U

def bucket_column(i,rev,details,old_scores,H43,lat):
    inv,old,U=fine_shape(i)
    na,nb=keys[i][4:6]
    ii=(old[:,None]*nb+np.arange(nb)).ravel()
    T,back=np.unique(U,axis=0,return_inverse=True)
    idx=np.unique(back,return_index=True)[1]
    oldrow=rev[ii[idx]]
    assert np.array_equal(oldrow[back],rev[ii])
    # Each (u mod 63,v mod 7) is one sparse joint position per unit mass.
    x,y=(lat[:63,::5,j].ravel() for j in (0,1))
    assert max(T.sum(axis=1))*7<=11025
    assert all(pow(z,e,p)==1 for z,e,p in ((9,21,43),(5,126,43),(9,63,127),(5,126,127)))
    order=np.argsort(x,kind="stable")
    xx,yy=x[order],y[order]
    dep=np.flatnonzero(np.r_[True,xx[1:]!=xx[:-1]])
    reps=xx[dep]
    B=np.zeros((63,127),dtype=np.int32)
    np.add.at(B,(np.repeat(np.arange(63),7),y),1)
    out=np.full(len(T),-1,dtype=np.int64)
    called=0
    D0=10**15
    for j in range(0,len(T),256):
        grid=T[j:j+256]
        h127=grid.astype(np.int32)@B
        low=np.argsort(h127,axis=1,kind="stable")[:,:64]
        flag=np.zeros(h127.shape,dtype=np.bool_)
        np.put_along_axis(flag,low,True,axis=1)
        mass=(h127*flag).sum(axis=1)
        assert np.array_equal(h127.sum(axis=1),7*grid.sum(axis=1))
        Hlow=np.zeros((len(grid),43),dtype=np.int32)
        Hlow[:,reps]=np.add.reduceat(grid[:,order//7]*flag[:,yy],dep,axis=1)
        for r,line in enumerate(grid,j):
            z=oldrow[r]
            if z not in details:
                continue
            k,V,ell,Jold=details[z]
            assert ncheck(line,k)
            if ell==1:
                out[r]=old_scores[z]
                continue
            called+=1
            n=7*k
            A=H43[z]
            a=int(mass[r-j]); hit=Hlow[r-j]
            assert int(hit.sum())==a and (hit<=A).all()
            b=1+V/(1-ell)
            e,f=ell.numerator,ell.denominator
            h,g=b.numerator,b.denominator
            cut=0
            for size,Bhit,hits in ((64,a,hit),(63,n-a,A-hit)):
                d=n*42*126*size
                dh=d*h; de=d*e
                scale=e*dh*dh
                for A0,H0 in zip(A,hits):
                    z0=43*127*(size*(n-int(A0))-Bhit+int(H0))
                    dif=z0*g-dh
                    if dif>0:
                        cut+=size*(D0*(z0*f-de)*dif*dif//(scale*z0))
            m=F(k,1575)/d0
            J=min(Jold,K5*(sharp_inverse(V,ell)-F(cut,43*127*D0))/m)
            out[r]=up_score(envelope(m,J))
            assert out[r]<=old_scores[z]
    if i==5:
        j=LL.index((3,3)); w=RR.index((3,3,3))
        v=vector((1,1,1),prepared[i][1](*RR[w]))
        bi0=int(np.flatnonzero((right_profiles[i]==v).all(axis=1))[0])
        loc=int(inv[j])*nb+bi0
        native=out[back[loc]]
        assert native>=23274086129712283
        assert native<23274090531659224
        print("native pooled 1e20",int(native),flush=True)
    return inv,old,out[back].reshape(len(old),nb),len(T),called

def ncheck(line,k):
    return int(line.sum())==k

def one_scores(i):""")
edit("good=np.flatnonzero(T.sum(axis=1)>=1095)",
     "good=np.flatnonzero(T.sum(axis=1)>=1095)\n    details={}")
edit("q[good[j]]=first+extra+[final,convex_final]",
     "q[good[j]]=first+extra+[final,convex_final]\n"
     "        details[good[j]]=k,V,ell,convex_J")
edit("return q[rev]", """all43=np.zeros((len(T),43),dtype=np.int32)
    all43[good]=H43
    return q[rev],bucket_column(i,rev,details,q[:,8],all43,lat)""")
edit("    Qs=[]", "    Qs=[]; Bs=[]")
edit("        Qs.append(one_scores(i))",
     "        q,b=one_scores(i)\n        Qs.append(q)\n        Bs.append(b)")
edit('print("score tables sha256",digest(Qs),flush=True)',
     '''assert digest(Qs)=="53e7b48081218b6e9afd8dce5751cbe88f0dec2b2b292ceddc29c900213d71dc"
    print("score tables sha256",digest(Qs),flush=True)
    print("bucket tables sha256",digest([a for u,l,t,_,_ in Bs for a in (u,l,t)]),flush=True)
    print("unique and evaluated profiles",sum(b[3] for b in Bs),sum(b[4] for b in Bs),flush=True)''')
edit("Hi,Lo=zip(*(np.divmod(q,radix) for q in Qs))",
     """Hi,Lo=zip(*(np.divmod(q,radix) for q in Qs))
    Bh,Bl=zip(*(np.divmod(b[2].ravel(),radix) for b in Bs))
    assert M*max(int(np.abs(a).max()) for a in Bh+Bl)<2**63""")
edit("vals=[0]*9", "vals=[0]*10")
edit("            seen+=int(wt.sum())",
     """            fine,old,t,_,_=Bs[i]
            f2=np.bincount(fine[u]*ng+v,minlength=len(old)*ng).reshape(len(old),ng)
            wt2=np.add.reduceat(f2[:,rc]*counts,start,axis=1)
            verify=np.zeros((na,nb),dtype=np.int64)
            np.add.at(verify,old,wt2)
            assert np.array_equal(verify.ravel(),wt)
            w2=wt2.ravel()
            assert (w2[t.ravel()<0]==0).all()
            vals[9]+=radix*int(w2@Bh[i])+int(w2@Bl[i])
            seen+=int(wt.sum())""")
edit("        assert seen==M", "        assert seen==M and vals[9]<=vals[8]")
edit("for col in range(9):", "for col in range(10):")
edit("        if col==7:",
     "        if col==8: assert frac==(224883809328005,227576308591905)\n"
     "        if col==7:")
assert sha256(src.encode()).hexdigest() == (
    "a10cf52cbdebb996f0e836c1573d07ae9cfbc32504fc7b54c677f5b8de78b7ca")
if "--check" not in sys.argv:
    exec(compile(src, "bucket43_127.py", "exec"))
else:
    print("source hashes verified")
