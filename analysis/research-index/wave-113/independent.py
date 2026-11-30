from pathlib import Path
import sys
base=Path("inputs/wave108-independent.py").read_text()
mark="tables=[{} for _ in range(4)]"
assert base.count(mark)==1
exec(compile(base.split(mark)[0],"inputs/wave108-independent.py","exec"))

ld=np.longdouble
Q=10**15
assert np.finfo(ld).nmant>=63
selected=tuple(P.index(p) for p in (43,127,271))
assert [axes[j] for j in selected]==[(21,7),(63,7),(15,3)]

def machine(dtype):
    def hi(x):
        return np.nextafter(x,dtype(np.inf))
    def lo(x):
        return np.nextafter(x,dtype(-np.inf))
    def bracket(x):
        if dtype is np.float64:
            xx=dtype(float(x))
            return lo(xx),hi(xx)
        n,d=dtype(str(x.numerator)),dtype(str(x.denominator))
        assert n>0 and d>0
        return lo(lo(n)/hi(d)),hi(hi(n)/lo(d))
    def above(x):
        return bracket(x)[1]
    def below(x):
        return bracket(x)[0]
    return hi,lo,above,below

# Reproduce the pinned binary64 evaluation order on independently computed features.
def bound64(k,e,peak,mach,coeff):
    hi,lo,up,down=mach
    h=np.zeros(len(k))
    val=np.zeros(len(k))
    for (_,js,_),c in zip(terms,coeff):
        val=hi(val+hi(np.min(e[:,js],axis=1)*c))
    V=hi(hi(up(A0)*hi(1.+val))-1.)
    for j in range(7):
        h=hi(h+peak[:,j])
    ell=lo(down(U)*lo(1.-h))
    z=1.-ell
    excess=hi(hi(V*hi(z))/lo(ell*lo(lo(z)+V)))
    aa=hi(up(K7)*hi(1.+excess))
    tt=lo(.75/hi(hi(1.75*aa)-1.))
    m_unit=F(1,1575)/d0
    ml,mh=lo(k*down(m_unit)),hi(k*up(m_unit))
    rl=lo(down(beta)/hi(up(A)*mh))
    rh=hi(up(beta)/lo(down(A)*ml))
    f=hi(up(E)+hi(hi(rh/lo(down(A)*lo(rl+1.75)))*
                   hi(1.+hi(.75/lo(rl+tt)))))
    assert np.all((ell>0)&(ell<1)&(V>=0)&(tt>0))
    return np.ceil(hi(f*Q)).astype(np.int64)

# Second upper enclosure. Reassociate the correction as V/[ell+ell*V/(1-ell)]
# and use beta/(A^2*m) in the final expression rather than r/A.
def bound_extended(k,e,peak,mach,coeff):
    hi,lo,up,down=mach
    S=np.zeros(len(k),dtype=ld)
    for (_,js,_),c in zip(terms,coeff):
        S=hi(S+hi(e[:,js].min(axis=1)*c))
    vv=hi(hi(up(A0)*hi(1+S))-1)
    h=np.zeros(len(k),dtype=ld)
    for col in peak.T:
        h=hi(h+col)
    ell=lo(down(U)*lo(1-h))
    d=lo(ell*lo(1+lo(vv/hi(1-ell))))
    aa=hi(up(K7)*hi(1+hi(vv/d)))
    t=lo(ld(.75)/hi(hi(ld(1.75)*aa)-1))
    m_unit=F(1,1575)/d0
    m0=lo(k*down(m_unit)); m1=hi(k*up(m_unit))
    r0=lo(down(beta)/hi(up(A)*m1))
    b0=lo(lo(down(A)*down(A))*m0)
    b1=lo(b0*lo(r0+ld(1.75)))
    f=hi(up(E)+hi(hi(up(beta)/b1)*hi(1+hi(ld(.75)/lo(r0+t)))))
    assert np.all((ell>0)&(ell<1)&(vv>=0)&(t>0)&(b1>0))
    return np.ceil(hi(f*ld(Q))).astype(np.int64)

def exact(cap,key):
    k=int(key[0])
    peaks,e=capacity(cap,k)
    pk=[F(h*1575,den*k) for den,h,*_ in cap[:7]]
    e=[F(ceil(scale*x),scale) for x in e]
    for i,j in enumerate(selected):
        mass=k*axes[j][1]
        e[j]=F(int(key[1+2*i]),mass**2)
        pk[j]=F(int(key[2+2*i]),mass)
    var=A0*(1+sum(F(w,pd)*min(e[j] for j in js) for _,js,w in terms))-1
    ell=U*(1-sum(pk))
    a=K7*(1+excess(ell,var))
    m=F(k,1575)/d0
    high=F(7,4)*m
    low=(high-m)/(F(7,4)*a-1)
    wt=(high-m)/(high-low)
    return 1-wt*low/(A*low+beta)-(1-wt)*high/(A*high+beta)

machines=[machine(np.float64),machine(ld)]
coeffs=[[m[2](F(w,pd)) for _,_,w in terms] for m in machines]
right=np.asarray(RR)
right_pos=right[:,1]*71+right[:,2]
left=np.asarray(LL)
u=np.arange(315)
t11=np.repeat(np.arange(11),71)
t71=np.tile(np.arange(71),11)
grid=list(product(range(35),range(5)))

total_profiles=control=uncertain=excess_ticks=0
profile_tables={}
for i,phi in enumerate(PH):
    im7={tag(phi,q,0,7) for q in range(3)}
    im31={tag(phi,q,0,31):q for q in range(15)}
    keep=np.flatnonzero(~np.isin(left[:,0],list(im7)))
    exclude=np.flatnonzero(np.isin(left[:,0],list(im7)))
    assert len(keep)==76 and len(im31)==15
    assert values[i,exclude,:].max()<=1050
    left9=np.asarray([tag(phi,q,0,19) for q in range(9)])
    Z,lid=np.unique(left9[None,:]!=left[keep,1,None],axis=0,return_inverse=True)
    assert len(Z)==10
    assert len(np.unique(Z.reshape(-1,3,3).sum(axis=1),axis=0))==4
    rr=np.asarray([1+im31.get(int(a),-1) for a in right[:,0]])
    rows11=np.asarray([tag(phi,a,b,11) for a,b in grid])
    rows71=np.asarray([tag(phi,a,b,71) for a,b in grid])
    N=((t11[:,None]!=rows11)&(t71[:,None]!=rows71)).reshape(781,35,5).sum(axis=-1)

    # Independent literal incidence on u mod 315. Each retained site makes one
    # contribution at the paid row's u residue, before counting its v lifts.
    out=np.empty((10,16,781,7),dtype=np.int64)
    for q,j in enumerate(selected):
        p=P[j]
        a,b=axes[j]
        paid=np.array([np.bincount([tag(phi,x,y,p) for y in range(b)],minlength=p)
                       for x in range(a)])
        for ix,keep9 in enumerate(Z):
            for r in range(-1,15):
                valid=u[keep9[u%9] & (u%15!=r)]
                index=(valid%35)*a+valid%a
                compat=np.bincount(index,minlength=35*a).reshape(35,a)
                H=(N@compat)@paid
                mass=H.sum(axis=1)
                assert np.all(mass%b==0) and int(mass.max())**2<2**53
                if q==0:
                    out[ix,r+1,:,0]=mass//b
                else:
                    assert np.array_equal(out[ix,r+1,:,0],mass//b)
                out[ix,r+1,:,1+q*2]=(H*H).sum(axis=1)
                out[ix,r+1,:,2+q*2]=H.max(axis=1)
    assert np.array_equal(out[lid[:,None],rr,right_pos,0],values[i][np.ix_(keep,inv)])

    feat,inverse=np.unique(out.reshape(-1,7),axis=0,return_inverse=True)
    eligible=feat[:,0]>=1095
    keys=feat[eligible]
    k=keys[:,0]
    cap=table(phi)
    engine=[]
    for dtype,mach in zip((np.float64,ld),machines):
        hi,lo,up,down=mach
        e=np.zeros((1576,28),dtype=dtype)
        pk=np.zeros((1576,7),dtype=dtype)
        for mass in set(map(int,k)):
            _,es=capacity(cap,mass)
            e[mass]=[up(F(ceil(scale*x),scale)) for x in es]
            pk[mass]=[up(F(h*1575,den*mass)) for den,h,*_ in cap[:7]]
        e,pk=e[k],pk[k]
        for j,column in enumerate(selected):
            mass=k*axes[column][1]
            e[:,column]=hi(keys[:,1+2*j].astype(dtype)/(mass*mass))
            pk[:,column]=hi(keys[:,2+2*j].astype(dtype)/mass)
        engine.append((e,pk))

    ticks=bound64(k,*engine[0],machines[0],coeffs[0])
    certified=bound_extended(k,*engine[1],machines[1],coeffs[1])
    suspect=np.flatnonzero(ticks<certified)
    uncertain+=len(suspect)
    for j in suspect:
        assert exact(cap,keys[j])*Q <= int(ticks[j])
    excess_ticks+=np.count_nonzero(ticks>certified)
    checks=sorted({0,len(k)//2,len(k)-1})
    for j in checks:
        ref=exact(cap,keys[j])*Q
        assert int(ticks[j])-2<ref<=int(ticks[j])
    control+=len(checks)
    total_profiles+=len(k)
    assert 0<int(ticks.min())<=int(ticks.max()) and int(ticks.max())*M<2**63
    stamped=np.zeros(len(feat),dtype=np.int64)
    stamped[eligible]=ticks
    actual=stamped[inverse.reshape(10,16,781)][:,rr,right_pos]
    packet=[]
    count=[]
    # Sort each physical right address by its full selector class, with exact integer sums.
    sort=np.argsort(inv)
    breaks=np.r_[0,np.flatnonzero(np.diff(inv[sort]))+1]
    for row in actual:
        packet.append(np.add.reduceat(row[sort],breaks))
        count.append(np.add.reduceat((row[sort]>0).astype(np.int64),breaks))
    profile_tables[i]=(keep,lid,np.asarray(packet),np.asarray(count))

assert (total_profiles,control)==(1337344,108)
print("PRECISION",total_profiles,control,uncertain,excess_ticks,flush=True)
sp={}
win_hash=sha256()
# Include a digest of the full compressed winner table and the literal right class map.
win_hash.update(inv.astype("<i8").tobytes())
for J in dict.fromkeys(groups):
    j=np.asarray(J)
    who=j[np.argmax(values[j],axis=0)]
    win_hash.update(who.astype("u1").tobytes())
    ticks=mass=0
    for i in J:
        keep,lid,packet,count=profile_tables[i]
        w=who[keep]==i
        assert np.count_nonzero(w)==np.count_nonzero(who==i)
        ticks+=int((packet[lid]*w).sum(dtype=np.int64))
        mass+=int((count[lid]*w).sum(dtype=np.int64))
    assert mass==M
    sp[J]=mass,ticks
out=[sp[J] for J in groups]
assert sum(a for a,b in out)==695533608
s=sum(b for a,b in out)
peak=max(b for a,b in out)
worst=[r for r,(_,b) in enumerate(out) if b==peak]
assert (s,peak,worst)==(155940044968311763172,730590323972772871,[71,179])
assert (ceil(F(1000*s,216*M)),ceil(F(1000*peak,M)))==(224202027299178,226886965867679)
print("WINNERS",win_hash.hexdigest())
for r,row in enumerate(out):
    print("SLICE",r,*row)
