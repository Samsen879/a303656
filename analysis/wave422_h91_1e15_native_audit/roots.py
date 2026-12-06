"""Independent H91 Pell roots, raw-row signed windows, and slab-wise boundary sweep."""
from argparse import ArgumentParser
from ast import Assign, Name, literal_eval, parse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path

LO,HI=-332904757,333015868
WIDTH=HI-LO+1
LEFT,RIGHT=-2269919,10_000_000
UNIT=(39480499,2496966)
TARGETS={LEFT,LEFT+1,LEFT+2,0,3309353,RIGHT}
EXPECT={LEFT:912148020791942,LEFT+1:-87785929009907,LEFT+2:-87785929009907,
        0:-82016016131463862,3309353:-240935120817935219,RIGHT:-163954823555492030}


def sha(x):
    return sha256(x).hexdigest()


def pin(path,want):
    data=path.read_bytes()
    assert sha(data)==want,(path,want)
    return data


def factor(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,1)*p
            n//=p
        p+=1
    if n>1:
        out[n]=n
    return out


def root_set(x,p):
    x%=p
    y=pow(x,(p+1)//4,p)
    return {y,-y%p} if y*y%p==x else set()


def mul(a,b,m):
    x,y=a
    u,v=b
    return (x*u+250*y*v)%m,(x*v+y*u)%m


def power(a,k,m):
    v=(1,0)
    for bit in bin(k)[2:]:
        v=mul(v,v,m)
        if bit=="1":
            v=mul(v,a,m)
    return v


def polynomial(z,m):
    q=z*z%m
    return (5+(36+100*q)*q)%m


def algebraic_rows(R,M):
    cells={}
    panel=[p for p in range(3,65001,4)
           if all(p%d for d in range(2,isqrt(p)+1))]
    assert len(panel)==3257
    assert UNIT[0]**2-250*UNIT[1]**2==1
    for p in panel:
        assert p!=5
        w,inv=set(),pow(200,-1,p)
        for d in root_set(-704,p):
            t=(-36+d)*inv%p
            for z in root_set(t,p):
                assert polynomial(z,p)==0
                w.update((u,z) for u in root_set(1+250*t,p))
        if not w:
            continue
        assert all((u*u-250*z*z)%p==1 for u,z in w)
        order=p-1 if pow(250,(p-1)//2,p)==1 else p+1
        step=power(UNIT,2*M,p)
        assert power(step,order,p)==(1,0)
        for q in factor(order):
            while order%q==0 and power(step,order//q,p)==(1,0):
                order//=q
        assert all(power(step,order//q,p)!=(1,0) for q in factor(order))

        # Find root addresses with a meet-in-the-middle in the genuine orbit.
        width=1+isqrt(order-1)
        v=(1,0)
        baby={}
        for j in range(width):
            baby[v]=j
            v=mul(v,step,p)
        giant=(v[0],(-v[1])%p)
        origin=power(UNIT,2*R,p)
        inv_origin=(origin[0],(-origin[1])%p)
        roots=[]
        for target in w:
            q=mul(target,inv_origin,p)
            for j in range((order+width-1)//width):
                if q in baby:
                    k=(j*width+baby[q])%order
                    assert mul(origin,power(step,k,p),p)==target
                    roots.append(k)
                    break
                q=mul(q,giant,p)
        if not roots:
            continue
        roots=sorted(set(roots))
        assert gcd(order,p)==1
        lifted=[]
        q=p*p
        cycle=power(UNIT,2*M*order,q)
        assert (cycle[0]%p,cycle[1]%p)==(1,0) and cycle!=(1,0)
        for k in roots:
            z=power(UNIT,2*(R+M*k),q)
            base=polynomial(z[1],q)
            nextvalue=polynomial(mul(z,cycle,q)[1],q)
            assert base%p==nextvalue%p==0
            slope=(nextvalue-base)//p%p
            assert slope
            lift=k+order*(-base//p*pow(slope,-1,p)%p)
            assert polynomial(power(UNIT,2*(R+M*lift),q)[1],q)==0
            lifted.append(lift%p)
        cells[p]=(order,roots,lifted)
    assert (len(cells),sum(len(row[1]) for row in cells.values()))==(103,221)
    assert sha(repr(sorted(cells.items())).encode())=="24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a"
    return cells


@cache
def combine_data(m,n):
    g=gcd(m,n)
    q=n//g
    # The opposite CRT orientation starts in the new class b mod n.
    return g,m//g,pow(n//g,-1,m//g) if m//g>1 else 0,m*q


def join(a,m,b,n):
    g,q,inv,lcm=combine_data(m,n)
    if (a-b)%g:
        return None
    return b+n*((a-b)//g*inv%q),lcm


def prepare(cells):
    powers={}
    for T,_,_ in cells.values():
        for p,nu in factor(T).items():
            powers[p]=max(nu,powers.get(p,1))
    groups={p:p for p in powers}
    def representative(q):
        while groups[q]!=q:
            q=groups[q]
        return q
    rows={}
    scopes={}
    assert set(cells)&set(powers)=={839,25799} and len(powers)==102
    for p,(T,roots,vals) in cells.items():
        shared=p in powers
        scope=set(factor(T))|({p} if shared else set())
        scopes[p]=scope
        head=min(representative(t) for t in scope)
        for t in scope:
            groups[representative(t)]=head
        lifts=set()
        if shared:
            lifts={join(a,T,h,p)[0] for a,h in zip(roots,vals)}
        d=p+1
        atoms=[(a,T,-d if shared else -p) for a in roots]
        atoms.extend((a,T*p,p) for a in sorted(lifts))
        rows[p]=d,T,frozenset(roots),frozenset(lifts),tuple(atoms)
    return rows,powers,scopes,representative


def comparator(rows,powers,scopes,representative):
    components=defaultdict(list)
    for p in powers:
        components[representative(p)].append(p)
    ledger=[]
    for comp in sorted(components.values(),key=min):
        names=sorted(p for p in rows if scopes[p].intersection(comp))
        terms={(0,1):1}
        den=1
        peak=1
        period=prod(powers[p] for p in comp)
        for p in names:
            d,T,roots,lifts,atoms=rows[p]
            out=defaultdict(int)
            for (a,m),k in terms.items():
                out[a,m]+=d*k
                for b,n,c in atoms:
                    v=join(a,m,b,n)
                    if v is not None:
                        out[v]+=k*c
            terms={key:v for key,v in out.items() if v}
            den*=d
            peak=max(peak,len(terms))
        assert all(period%m==0 for a,m in terms)
        mean=sum((F(v,den*m) for (a,m),v in terms.items()),F(0))
        ledger.append((sorted(comp),names,str(mean),len(terms),peak))
    assert len(ledger)==92 and sha(repr(ledger).encode())=="d39bd76fadb0601c1f4878d1b3135ff60dc9cab5b4496f2ae8f6cf79c8c27435"
    out=prod(F(q[2]) for q in ledger)
    assert sha(str(out).encode())=="6eeef50ff9767ee43d0ac9e911db802ef0e0e5654505314015ccd7198b25274f"
    return out


def local_numerator(p,row,k):
    d,T,roots,lifts,_=row
    if k%T not in roots:
        return d
    if p not in (839,25799):
        return 1
    return p*int(k%(p*T) in lifts)


def relevant(rows,k):
    return [(p,F(local_numerator(p,q,k),q[0])) for p,q in rows.items()
            if local_numerator(p,q,k)!=q[0]]


def signed_sum(rows,L,U):
    order=sorted(rows.items(),key=lambda z:-max(n for a,n,v in z[1][4]))
    n=len(order)
    suffix=[1]*(n+1)
    for t in range(n-1,-1,-1):
        suffix[t]=suffix[t+1]*order[t][1][0]
    pref=[[suffix[i]//suffix[j] for j in range(n+1)] for i in range(n)]
    stats=Counter()

    def visit(i,a,m):
        offset=(a-L)%m
        first=L+offset
        count=(U-first)//m+1
        if count<=0:
            stats["empty"]+=1
            return 0
        if i==n:
            return count
        if count<=2:
            stats[("singleton","two-point")[count-1]]+=1
            return sum(prod(local_numerator(p,row,k) for p,row in order[i:])
                       for k in range(first,U+1,m))
        stats["expansion"]+=1
        result=suffix[i]*count
        for j in range(i,n):
            paircoef=pref[i][j]
            for b,mod,c in order[j][1][4]:
                v=join(a,m,b,mod)
                if v is not None:
                    result+=paircoef*c*visit(j+1,*v)
        return result
    return F(visit(0,0,1),suffix[0]),dict(stats)


def sweep(rows,native_left,full):
    if not full:
        return
    den=prod(q[0] for q in rows.values())
    # Start at the independently computed reversal and advance in
    # one direction. Generate exact boundary positions in slabs,
    # without the producer's heap or two opposite passes.
    samples={}
    minv,maxv=None,None
    minimizers,maximizers=[],[]
    current=0
    lo=LEFT
    lastshift=LEFT
    counts=Counter()
    tie=None

    def consume(a,b):
        nonlocal minv,maxv,minimizers,maximizers
        if b<a:
            return
        for h in TARGETS:
            if a<=h<=b:
                samples[h]=current
        a=max(a,LEFT+1)
        if a>b:
            return
        if minv is None or current<minv:
            minv,minimizers=current,[(a,b)]
        elif current==minv:
            if minimizers[-1][1]+1==a:
                minimizers[-1]=(minimizers[-1][0],b)
            else:
                minimizers.append((a,b))
        if maxv is None or current>maxv:
            maxv,maximizers=current,[(a,b)]
        elif current==maxv:
            if maximizers[-1][1]+1==a:
                maximizers[-1]=(maximizers[-1][0],b)
            else:
                maximizers.append((a,b))

    while lo<RIGHT:
        hi=min(lo+2**17,RIGHT)
        maps=[]
        for base in (LO,HI+1):
            v={}
            for p,row in rows.items():
                d,T,roots,lifts,atoms=row
                plain=not lifts
                for a in roots:
                    first=lo+(a-base-lo)%T
                    for h in range(first,hi,T):
                        v[h]=v.get(h,den)//d*(1 if plain else
                                             p*int((base+h)%(p*T) in lifts))
            maps.append(v)
        for h in sorted(maps[0].keys()|maps[1].keys()):
            counts[-1 if h<0 else 1]+=1
            consume(lastshift,h)
            left,right=(v.get(h,den) for v in maps)
            if tie is None and h in maps[0] and h in maps[1]:
                localL,localR=relevant(rows,LO+h),relevant(rows,HI+1+h)
                if max(len(localL),len(localR))>=2 and all(w for _,w in localL+localR):
                    assert F(left,den)==prod(w for _,w in localL)
                    assert F(right,den)==prod(w for _,w in localR)
                    assert F(right-left,den)!=sum((w-1 for _,w in localR),F(0))-sum((w-1 for _,w in localL),F(0))
                    tie=h,localL,localR
            current+=right-left
            lastshift=h+1
        lo=hi
    consume(lastshift,RIGHT)
    assert counts=={-1:511632,1:2253430}
    assert set(samples)==TARGETS and minv==samples[3309353] and maxv==samples[LEFT+1]==samples[LEFT+2]
    assert minimizers==[(3309353,3309356)] and maximizers==[(-2269918,-2269917)]
    assert native_left+F(maxv,den)<0<native_left
    assert tie is not None
    print("Independent full sweep:",dict(counts),"with min intervals",minimizers,"and max intervals",maximizers)
    print("Simultaneous boundary rows at tied update",tie)
    for h,num in sorted(samples.items()):
        value=native_left+F(num,den)
        tick=value*10**15//1
        assert tick==EXPECT[h]
        print("Shift",h,"G floor at 10^15",tick)
    return {h:native_left+F(v,den) for h,v in samples.items()}


def main(argv=None):
    p=ArgumentParser()
    p.add_argument("--full-sweep",action="store_true")
    p.add_argument("--inputs",type=Path,default=Path(__file__).resolve().parent)
    arg=p.parse_args(argv)
    raw=pin(arg.inputs/"base_plane_verify.py",
            "c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c")
    pin(arg.inputs/"verify.py","5b5c9761822afdbc707cf51290a250ffd69d44d3ec2797a380fef6559062f250")
    literal={}
    for node in parse(raw).body:
        if isinstance(node,Assign) and len(node.targets)==1 and isinstance(node.targets[0],Name):
            target=node.targets[0].id
            if target in ("R","M"):
                literal[target]=literal_eval(node.value)
    cells=algebraic_rows(**literal)
    rows,powers,scopes,representative=prepare(cells)
    mean=comparator(rows,powers,scopes,representative)
    print("Independent square roots, true orders and finite-difference lifts: 3257 primes, 103 rows, 221 roots, 92 components")
    assert WIDTH==665920626
    rs=arg.inputs/"3074-published.log"
    log=pin(rs,"9bf3731d941d1723b245df1bb0bed0c1d06085a1385123b5544ea3bb011087df").decode()
    published=F(next(a.split(": ",1)[1] for a in log.splitlines() if a.startswith("Signed window mean:")))
    discrepancy=F(next(a.split(": ",1)[1] for a in log.splitlines() if a.startswith("Exact discrepancy:")))
    center,stats=signed_sum(rows,LO,HI)
    actual=center/WIDTH
    assert published==actual and discrepancy==actual-mean
    assert sha(str(actual).encode())=="72a2bdabc10241d13c1f07fb16b05564558c4853f6bf85ab2a5017276acb4963"
    assert actual*10**24//1==880605872909112270246044
    assert (actual-mean)*10**24//1==-123161849820017231
    print("Original signed full-window mean and discrepancy reproduced from raw rows",stats)
    sm0=-407
    sm1=219
    exact,_=signed_sum(rows,sm0,sm1)
    den=prod(row[0] for row in rows.values())
    assert exact==F(sum(prod(local_numerator(p,row,k) for p,row in rows.items())
                        for k in range(sm0,sm1+1)),den)
    assert signed_sum(rows,1,0)[0]==0
    assert signed_sum(rows,-1,-1)[0]==prod(w for p,w in relevant(rows,-1))
    bad,stats=signed_sum(rows,LO+LEFT,HI+LEFT)
    gbad=bad-WIDTH*mean
    assert gbad*10**15//1==EXPECT[LEFT]
    enter,exit=LO+LEFT,HI+LEFT+1
    assert relevant(rows,enter)==[] and relevant(rows,exit)==[(15139,F(1,15140))]
    local=rows[15139]
    assert local[1]==757 and exit%757==538
    edge=gbad-1+F(1,15140)
    assert edge*10**15//1==EXPECT[LEFT+1] and edge<0<gbad
    print("Full raw-row reversal window independently reproduced",stats)
    print("Reversal mean SHA-256",sha(str(bad/WIDTH).encode()),"G SHA-256",sha(str(gbad).encode()))
    print("Adjacent left step increases G by exactly 15139/15140")
    result=sweep(rows,gbad,arg.full_sweep)
    if result:
        assert result[0]==center-WIDTH*mean and result[LEFT+1]==edge
        extreme,_=signed_sum(rows,LO+3309356,HI+3309356)
        assert extreme-WIDTH*mean==result[3309353]
        print("An independent full window at shift 3309356 reproduces the minimum exactly")
    print("Independent H91 frozen finite-window audit PASS")


if __name__=="__main__":
    main()
