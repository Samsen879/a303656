#!/usr/bin/env python3
"""Exact terminal signed phase replay for the frozen qp3 bridge."""
from itertools import combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import sys,json,argparse
from bisect import bisect_left
ap=argparse.ArgumentParser()
ap.add_argument("caps")
ap.add_argument("legacy")
ap.add_argument("selector")
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
qbytes=Path(sys.argv[1]).read_bytes()
assert sha256(qbytes).hexdigest()=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
with ZipFile(BytesIO(qbytes)) as z:
    prior_bytes=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    qsrc=z.read("verify_mixed_q_order_caps.py").decode()
prefix=qsrc[:qsrc.index("\ncheck_signed_controls()")]
read_line="\nseed_bytes = Path(sys.argv[1]).read_bytes()\n"
assert prefix.count(read_line)==1
exec(prefix.replace(read_line,"\nseed_bytes = prior_bytes\n"))
check_signed_controls()
F=q*p3
B=isqrt(isqrt(EU//q))+1
lo_s=EU//(F*B**2)+1
hi_s=EU//(F*B)
assert (F,B,lo_s,hi_s)==(44207255603145529268429377537,296728550909,1588373,471315330545295571)
assert (f[20],1) in known
assert F*B**3>EU and F*(lo_s-1)<EL
assert 0<g*N-13*H*EU**2
assert (g*N-13*H*EL**2)**2<sigma*EL**2
assert lo*EU<=N<=hi*EL
inventory=[(p,k) for p,k in known if p!=f[20]]
assert prod(p**k for p,k in inventory)*f[20]==v["P"]
R1=R//(q*p2*p3)
assert R1*q*p2*p3==R and gcd(R1,v["P"]*q*p2*p3)==1
mods={i:v["red"][i]//gcd(v["red"][i],q*p2*p3) for i in orders}
assert prod(mods.values())==R1
minprime={i:1+M*ceil(B-1,M) for i,M in orders.items()}
assert all(B<=v<B+orders[i] and v%orders[i]==1 for i,v in minprime.items())

def parts(factors,U):
    out=[1]
    for p,k in factors:
        out=sorted(x*p**j for x in out for j in range(k+1) if x*p**j<=U)
    assert len(set(out))==len(out)
    return out

def exact(s,u):
    e=F*s*u
    k,rem=divmod(N,e)
    assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*u
    assert k%f[25]==0
    T=g*k-13*H*e
    L2=sigma-T*T
    M2=L2+52*A
    assert 0<T and 0<L2<M2
    isq=lambda t:isqrt(t)**2==t
    return e,isq(L2),isq(M2)

def intersect(a,b,u,m,L,U):
    h=gcd(b,m)
    if (u-a)%h:return None
    nmod=m//h
    start=a+b*((u-a)//h*pow(b//h,-1,nmod)%nmod)
    step=b*nmod
    start+=step*ceil(L-start,step)
    count=(U-start)//step+1
    return (start,step,count) if count>0 else None

def intersect_opposite(a,b,u,m,L,U):
    h=gcd(b,m)
    if (a-u)%h:
        return None
    step=m*(b//h)
    q=(a-u)//h*pow(m//h,-1,b//h)%(b//h)
    start=u+m*q
    start+=step*ceil(L-start,step)
    n=(U-start)//step+1
    return (start,step,n) if n>0 else None

def keep_small(lane,masks):
    if lane is None:
        return 0
    x,y,n=lane
    assert gcd(x,6)==1 and y%6==0
    p=17 if y%17 else 1
    q0=19 if y%19 else 1
    if p==1 and x%17 not in masks[17]:
        return 0
    if q0==1 and x%19 not in masks[19]:
        return 0
    left={(u-x)*pow(y,-1,17)%17 for u in masks[17]} if p>1 else {0}
    right={(u-x)*pow(y,-1,19)%19 for u in masks[19]} if q0>1 else {0}
    count=split_count(left,right,n,p,q0)
    # Independent direct residue-period count, bounded by 17*19.
    M=p*q0
    count2=sum(1+(n-1-r)//M for r in range(min(M,n))
               if (x+y*r)%17 in masks[17] and (x+y*r)%19 in masks[19])
    assert count==count2
    return count

def common_pair_clip():
    # This audits only the necessary product projection in the two-factor part.
    sm=parts(inventory,lo_s-1)
    assert len(sm)==37
    rows=[]
    bare_count=0
    low_closed=[]
    pairs=tuple(combinations_with_replacement(orders,2))
    for s in sm:
        E=F*s
        masks={17:{u for u in range(1,17) if all(w in squares[17] for w in gate17(E,u))},
               19:read(E,19)}
        for j in range(1,20):
            for ph,a,b,n in limbs(j,F*s):
                assert n
                live=[]
                for i,h in pairs:
                    m=gcd(orders[i],orders[h])
                    L=max(a,minprime[i]*minprime[h])
                    U=a+b*(n-1)
                    lane=intersect(a,b,1,m,L,U)
                    assert lane==intersect_opposite(a,b,1,m,L,U)
                    if lane:
                        bare_count+=1
                        visits=keep_small(lane,masks)
                        if visits:
                            live.append([i,h,*lane,visits])
                rows.append([s,j,ph,live])
                if not live:
                    for i,M in orders.items():
                        L=max(a,minprime[i])
                        U=a+b*(n-1)
                        lane=intersect(a,b,1,M,L,U)
                        assert lane==intersect_opposite(a,b,1,M,L,U)
                        assert not keep_small(lane,masks)
                    low_closed.append([s,j,ph])
    assert (len(rows),bare_count,sum(len(r[3]) for r in rows),len(low_closed))==(1406,11566,7045,99)
    print("QP3_PAIR_PROJECTION",len(sm),len(rows),len(rows)*len(pairs)-bare_count,bare_count,
          sum(len(row[3]) for row in rows),sum(not row[3] for row in rows),flush=True)
    return rows,low_closed

def vp(z,p):
    assert z
    k=0
    while z%p==0:
        z//=p
        k+=1
    return k

def pair(e,m):
    assert gcd(e,m)==1
    T=(g%m)*(N%m)*pow(e,-1,m)-13*(H%m)*(e%m)
    return ((sigma-T*T)%m,(sigma+52*A-T*T)%m)

def gate17(E,u):
    h=vp(E,17)
    pwr=17**h
    m=17**(3 if h==1 else 1)
    assert h<=2 and N%pwr==0 and u%17
    T=((g%m)*(N//pwr%m)*pow((E//pwr)*u,-1,m)-13*(H%m)*(E*u%m))%m
    L0=(sigma-T*T)%m
    M0=(sigma+52*A-T*T)%m
    if h==1:
        assert M0%289==0
        return (L0%17,M0//289)
    return (L0,M0)

assert N%17**2==0 and (sigma+52*A)%17**2==0
squares={p:{u*u%p for u in range(p)} for p in (11,17,19,23,31,37,41,47,61,79,89)}
r11={e for e in range(1,11) if all(x in squares[11] for x in pair(e,11))}
r41={e for e in range(1,41) if all(x and x in squares[41] for x in pair(e,41))}
sq41={x*x%1681 for x in range(1681)}
assert r11=={2,5,6,9} and len(r41)==20
assert {e for e in range(1,1681) if e%41 and all(x in sq41 for x in pair(e,1681))}=={
    e for e in range(1,1681) if e%41 in r41}
assert all(p<B and all(p%j for j in range(2,isqrt(p)+1)) for p in squares)
print("QP3_41_FULL",sorted(r41),flush=True)

def read(E,p):
    assert gcd(E,p)==1
    if p==11: return frozenset(u for u in range(1,p) if E*u%p in r11)
    if p==41: return frozenset(u for u in range(1,p) if E*u%p in r41)
    return frozenset(u for u in range(1,p) if all(x in squares[p] for x in pair(E*u,p)))

def split_count(left,right,n,p,q):
    inv=pow(p,-1,q)
    shaped=sorted(inv*t%q for t in right)
    tested=0
    for r in left:
        if r>=n:continue
        cycles,rem=divmod((n-1-r)//p+1,q)
        off=inv*r%q
        tested+=cycles*len(right)
        tested+=bisect_left(shaped,min(q,off+rem))-bisect_left(shaped,off)
        if off+rem>q: tested+=bisect_left(shaped,off+rem-q)
    return tested

from collections import Counter,defaultdict
caps_receipt_hash="90bd67e1e45ec9d41c8c2906dc8c59636fb59ee4c5d05bd951fdeeea6e0e5487"
clip,old_closed=common_pair_clip()
assert len(old_closed)==99 and sha256(json.dumps(clip,separators=(",",":")).encode()).hexdigest()==caps_receipt_hash
unresolved=[(s,j,ph,z) for s,j,ph,z in clip if z]
assert len(unresolved)==1307
target=[(s,j,ph,z) for s,j,ph,z in unresolved if j==16]
assert len(target)==69
primes_used=(7,11,13,17,19,23,31,37,41,47,61,79,89)
promoted=(7,11,13)
extra=tuple(p for p in primes_used if p not in (17,19,*promoted))
for p in (7,13):
    squares[p]={u*u%p for u in range(p)}
assert all(p<B for p in primes_used)

def mod_masks(E):
    tab={p:read(E,p) for p in primes_used if p!=17}
    tab[17]=frozenset(u for u in range(1,17) if all(w in squares[17] for w in gate17(E,u)))
    return tab

def index_filters(a,b,masks):
    tests=[]
    for p in extra:
        assert b%p
        tests.append((p,{(u-a)*pow(b,-1,p)%p for u in masks[p]}))
    return sorted(tests,key=lambda z:(len(z[1])/z[0],z[0]))

def packed(a,b,length,starts,step,masks):
    width=2048
    periods=[]
    for p in sorted(extra,key=lambda p:(len(masks[p])/p,p)):
        A0,B0=a%p,b%p
        words=[]
        offsets=[B0*step*t%p for t in range(p)]
        for z in range(p):
            w=sum(1<<t for t,delta in enumerate(offsets)
                  if (A0+B0*z+delta)%p in masks[p])
            span=p
            while span<width:
                w|=w<<span
                span*=2
            words.append(w)
        periods.append((p,words))

    hits=[]
    visits=0
    for start in starts:
        for x in range(start,length,step*width):
            terms=min(width,1+(length-1-x)//step)
            visits+=terms
            remaining=(1<<terms)-1
            for p,words in periods:
                remaining &= words[x%p]
                if not remaining:
                    break
            while remaining:
                bit=remaining & -remaining
                hits.append(x+step*(bit.bit_length()-1))
                remaining-=bit
    return visits,sorted(hits)

def stream(length,starts,step,tests):
    assert 0<length<2**64 and 0<step<2**64
    src=[f"{length} {step} {len(starts)} {len(tests)}"," ".join(map(str,starts))]
    src.extend(f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in tests)
    cmd=run([args.selector],input="\n".join(src)+"\n",text=True,capture_output=True,check=True)
    lines=cmd.stdout.splitlines()
    visits,n=map(int,lines[0].split())
    hits=list(map(int,lines[1:]))
    assert len(hits)==n and hits==sorted(set(hits))
    return visits,hits

def fuse(a,b,length,minimum,masks):
    # One lower endpoint per residue modulo 323. Merge the fixed
    # 7/11/13 panel using two independent ways to cover all lifts.
    P=323
    Q=prod(promoted)
    S=P*Q
    assert gcd(P*b,Q)==1
    bases={r:t for r,t in minimum.items()
           if (a+b*r)%17 in masks[17] and (a+b*r)%19 in masks[19]}
    old_count=sum(1+(length-1-first)//P for first in bases.values())
    # Forward prefix uses wholly literal values of u.
    t1=[]
    for r,first in bases.items():
        for z in range(first,min(length,first+S),P):
            u=a+b*z
            if all(u%p in masks[p] for p in promoted):
                t1.append(z)
    # Reverse prefix forms the Q classes before visiting the P classes.
    active=[t for t in range(Q) if all((a+b*t)%p in masks[p] for p in promoted)]
    inv=pow(Q,-1,P)
    t2=[]
    for t in active:
        for r,first in bases.items():
            x=t+Q*((r-t)*inv%P)
            x+=S*ceil(first-x,S)
            if x<length:
                t2.append(x)
    assert sorted(t1)==sorted(t2) and len(t1)==len(set(t1))
    count=sum(1+(length-1-v)//S for v in t1)
    left_count,from_left=packed(a,b,length,t1,S,masks)
    right_count,from_right=stream(length,t2,S,index_filters(a,b,masks))
    assert left_count==right_count==count and from_left==from_right
    return old_count,count,[a+b*x for x in from_left]

def allocs(s,j,ph,old_pairs):
    E=F*s
    masks=mod_masks(E)
    first,step,n0=next((a,b,n) for side,a,b,n in limbs(j,E) if ph==side)
    last=first+step*(n0-1)
    assert E*first>=EL and E*last<=EU
    assert first-step < ceil(EL,E) and last+step > EU//E
    P=323
    assert gcd(step,P)==1
    minimum={}
    threshold_labels={}
    order_rows=[]
    literal_specs=[]
    def include(key,line,M,L,expect=None):
        # The CRT supplies a full tail from its first hit, all the
        # way through the native inclusive upper endpoint.
        a,b,n=line
        assert first<=a<=a+b*(n-1)<=last<a+b*n
        assert (a-first)%step==0 and b%step==0
        offset=(a-first)//step
        d=b//step
        assert P%d==0
        individual_count=0
        for r in range(offset%d,P,d):
            x=r+P*ceil(offset-r,P)
            if x>=n0:
                continue
            assert offset<=x and (x-offset)%d==0
            minimum[r]=min(minimum.get(r,n0),x)
            threshold_labels.setdefault(r,[]).append((x,key))
            if (first+step*r)%17 in masks[17] and (first+step*r)%19 in masks[19]:
                individual_count+=1+(n0-1-x)//P
        if expect is not None:
            assert individual_count==expect
        order_rows.append([list(key),a,b,n,individual_count])
        literal_specs.append((key,M,L))
    for i,h,a,b,n,expect in old_pairs:
        M=gcd(orders[i],orders[h])
        L=max(first,minprime[i]*minprime[h])
        assert intersect(first,step,1,M,L,last)==(a,b,n)
        include((i,h),(a,b,n),M,L,expect)
    for i,M in orders.items():
        L=max(first,minprime[i])
        line=intersect(first,step,1,M,L,last)
        assert line==intersect_opposite(first,step,1,M,L,last)
        if line is not None:
            include((i,),line,M,L)

    # Independent construction starts from the literal u mod M test
    # and the full height floor for every residue. It does not read
    # the projected first hits or their strides.
    check_min={}
    check_labels={}
    for r in range(P):
        u0=first+step*r
        for key,M,L in literal_specs:
            assert step*P%M==0
            if u0%M!=1:
                continue
            x=r+P*max(0,ceil(L-u0,step*P))
            if x<n0:
                check_min[r]=min(check_min.get(r,n0),x)
                check_labels.setdefault(r,[]).append((x,key))
    assert check_min==minimum and check_labels==threshold_labels
    union_raw=sum(1+(n0-1-x)//P for x in minimum.values())
    old_count,advanced_count,selected=fuse(first,step,n0,minimum,masks)
    selections={}
    for u in selected:
        x,rem=divmod(u-first,step)
        assert rem==0 and 0<=x<n0
        info={key for y,key in threshold_labels[x%P] if x>=y}
        assert info=={key for key,M,L in literal_specs if u%M==1 and u>=L}
        assert info
        selections[u]=info
    data=dict(classes=len(minimum),raw=union_raw,after_17_19=old_count,after_early_panel=advanced_count)
    return (first,step,n0),order_rows,selections,data

def gcd_windows(items,modulus,width=256):
    # Complementary product-gcd path. For each term compare with the
    # divisor of the native modulus found by the full window.
    hist=[]
    out={}
    for i in range(0,len(items),width):
        window=items[i:i+width]
        z=prod(window)
        h=gcd(z,modulus)
        hist.append([len(window),sha256(format(z%modulus,"x").encode()).hexdigest(),format(h,"x")])
        if h!=1:
            for u in window:
                d=gcd(h,u)
                if d>1:out[u]=d
    return out,hist

def check_alloc(u,keys,mod_stock):
    # These are necessary divisor conditions. A one-block allocation
    # can be left as a divisor, even if it is not certified prime.
    out=[]
    for bs in sorted(keys):
        if len(bs)==1 or bs[0]==bs[-1]:
            if mod_stock[bs[0]]%u==0:
                out.append(bs)
        else:
            i,h=bs
            a,b=gcd(u,mod_stock[i]),gcd(u,mod_stock[h])
            if a*b==u and a>=minprime[i] and b>=minprime[h]:
                assert gcd(a,b)==1 and a%orders[i]==1 and b%orders[h]==1
                out.append(bs)
    return out

def controls():
    control=6065816916062199861209125813070686788456503315399162885777
    u,rem=divmod(control,q)
    assert not rem and N%control==0
    _,a,b,n=next(t0 for t0 in limbs(2,q) if (u-t0[1])%t0[2]==0)
    assert a<=u-b<u<u+b<=a+b*(n-1)
    # A genuine integer divisor at both closed ends of two clipped
    # subintervals inside its real signed lane. Neither adjacent
    # endpoint replaces it in the exact divisor test.
    for L,U in ((u-b,u),(u,u+b)):
        line=intersect(a,b,u,b,L,U)
        assert line==intersect_opposite(a,b,u,b,L,U) and line==(L,b,2)
        vals=[L,U]
        hits,_=gcd_windows(vals,N//q)
        assert hits[u]==u and ((N//q)%(sum(vals)-u))!=0
    k=N//control
    T=g*k-13*H*control
    L2=sigma-T*T
    M2=L2+52*A
    assert EL<=control<=EU and lo<=k<=hi and 0<T and 0<L2<M2
    assert all(isqrt(v0)**2!=v0 for v0 in (L2,M2))
    print("D13_TRUE_BOUNDARY_CONTROL",control, u,b,flush=True)
    return [control,u,b]

ctrl=controls()
rows=[]
bounds=[]
full_solutions=[]
product_final=1
for s,j,ph,old_pairs in target:
    E=F*s
    native,stats,alloc,unions=allocs(s,j,ph,old_pairs)
    items=sorted(alloc)
    assert len(items)==len(set(items))
    product_final=product_final*prod(items)%R1
    hits,ws=gcd_windows(items,R1)
    direct={u:gcd(R1,u) for u in items}
    assert hits=={u:h for u,h in direct.items() if h>1}
    good=[]
    for u in items:
        if direct[u]!=u:continue
        valid=check_alloc(u,alloc[u],mods)
        if valid:
            e,left,right=exact(s,u)
            good.append([u,e,[list(k) for k in valid],left,right])
            if left and right:full_solutions.append([s,j,ph,u])
    for key,a,b,n,visits in stats:
        if n==1 and visits and len(key)==2:
            bounds.append([s,j,ph,key,a,E*a,a in alloc])
    selected=[[u,[list(v0) for v0 in sorted(alloc[u])]] for u in items]
    rows.append(dict(key=[s,j,ph],native=list(native),orders=stats,unions=unions,unique=len(items),
                     selected=selected,selected_sha256=sha256(json.dumps(selected,separators=(",",":")).encode()).hexdigest(),
                     gcd_windows=ws,nonunit=[[u,d] for u,d in sorted(hits.items())],
                     exact_divisors=[u for u in items if direct[u]==u],valid=good))
assert gcd(product_final,R1)==1 and not any(r["nonunit"] for r in rows)
assert not full_solutions and not any(r["exact_divisors"] for r in rows)
assert (sum(r["unique"] for r in rows),sum(r["unique"]>0 for r in rows))==(13122,27)
assert [sum(r["unique"] for r in rows if r["key"][2]==ph) for ph in (1,17)]==[6808,6314]
assert [(x[0],x[2]) for x in old_closed if x[1]==16]==[(193,17),(577,1),(577,17),(6529,17),(55777,17)]
assert Counter(o[2]//r["native"][1] for r in rows for o in r["orders"])=={1:43,17:119,19:175,323:151}
assert tuple(sum(z[i] for r in rows for z in r["orders"]) for i in (3,4))==(4546080457,2160258913)
assert tuple(sum(r["unions"][k] for r in rows) for k in
             ("classes","raw","after_17_19","after_early_panel"))==(5647,2125287687,1032634136,297101526)
assert not bounds
control_rows=[r for r in rows if r["key"][0]==1326817]
assert [(r["key"][2],r["native"],r["unions"],r["unique"]) for r in control_rows]==[
    (1,[103185695620678096080769,177889938129776736,12474],
     dict(classes=17,raw=656,after_17_19=310,after_early_panel=88),0),
    (17,[103185700187606203123121,177889938129776736,12474],
     dict(classes=17,raw=656,after_17_19=308,after_early_panel=87),0)]
print("D13_J16_COUNTS",len(rows),
      sum(len(r["orders"]) for r in rows),
      sum(z[3] for r in rows for z in r["orders"]),
      sum(z[4] for r in rows for z in r["orders"]),
      *(sum(r["unions"][k] for r in rows) for k in ("classes","raw","after_17_19","after_early_panel")),
      sum(r["unique"] for r in rows),
      sum(len(r["nonunit"]) for r in rows),
      sum(len(r["exact_divisors"]) for r in rows),
      sum(len(r["valid"]) for r in rows),flush=True)
print("D13_J16_BOUNDARY",len(bounds),bounds[:8],flush=True)
receipt=dict(scope="fixed-U qp3 j=16 remaining 69 low-s signed intervals",
             old_projection_hash=caps_receipt_hash,old_closed=old_closed,true_control=ctrl,
             rows=rows,boundary_addresses=bounds,whole_square_hits=full_solutions)
payload=(json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n").encode()
digest=sha256(payload).hexdigest()
assert digest=="b943bea8befd2571b6e6203628c7d575d941df331b82dc4c73d71e4cc94d0d98"
if args.expect: assert Path(args.expect).read_bytes()==payload
if args.receipt:
    with Path(args.receipt).open("xb") as stream: stream.write(payload)
print("D13_J16_RECEIPT",digest,flush=True)
