#!/usr/bin/env python3
"""Exact low phase qp2 singleton and quotient certification."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from hashlib import sha256
from collections import defaultdict, Counter
import sys

caps=Path(sys.argv[1]).read_bytes()
assert sha256(caps).hexdigest()=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
with ZipFile(BytesIO(caps)) as z:
    prior_bytes=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    qsrc=z.read("verify_mixed_q_order_caps.py").decode()
head=qsrc[:qsrc.index("\ncheck_signed_controls()")]
read_line="\nseed_bytes = Path(sys.argv[1]).read_bytes()\n"
assert head.count(read_line)==1
exec(head.replace(read_line,"\nseed_bytes = prior_bytes\n"))
F=q*p2
B=isqrt(isqrt(EU//q))+1
assert B==296728550909
cap=EU//(F*B)
assert cap==1375816987 and F*B**2>EU
R1=R//(q*F0)
assert R1*q*F0==R and gcd(R1,v["P"])==1
res={i:v["red"][i]//gcd(v["red"][i],q*F0) for i in orders}
assert prod(res.values())==R1 and gcd(R1,q*F0)==1

from concurrent.futures import ThreadPoolExecutor

# The pinned parent validates the two original anchors during setup.
# It also reconstructs the exact signed, in-height qp3 nonsquare.
check_signed_controls()
m0,M0=v["red"][29],orders[29]
assert q%M0==1 and B<=q<B*(M0+1)
assert reference_check(m0,q-7*M0,M0,15,4)==[(7,q)]
multiple=q*(M0+1)
assert multiple%M0==1 and multiple!=q
assert reference_check(q,multiple,M0,1,1)==[(0,q)]
print("PRIME_VS_PROPER_GCD_CONTROLS",q,multiple,q,flush=True)

def inventory_divisors():
    out=[1]
    for prime,exp in known:
        out=sorted(s*prime**power for s in out for power in range(exp+1)
                   if s*prime**power<=cap)
    assert len(out)==len(set(out))==154
    return out

parts=inventory_divisors()
stock=(4269313,5302369,5641553,23229617)
assert stock==tuple(sorted(p for p,_ in known if 4000000<=p<=cap))
assert min(stock)**2>cap

def intersect(a,b,M,lower,upper):
    delta=gcd(b,M)
    if (1-a)%delta:
        return a,b,0
    k=M//delta
    a+=b*((1-a)//delta*pow(b//delta,-1,k)%k)
    b*=k
    a+=b*ceil(lower-a,b)
    return a,b,max(0,(upper-a)//b+1)

def lanes(s):
    fs=F*s
    lower,upper=max(B,ceil(EL,fs)),EU//fs
    pass17,pass19=symbols(fs)
    for i,M in orders.items():
        if (M%17==0 and not pass17) or (M%19==0 and not pass19):
            continue
        for j in range(1,11):
            for side,a,b,_ in limbs(j,fs):
                a,b,n=intersect(a,b,M,lower,upper)
                if n:
                    assert a%M==1 and b%M==0
                    yield s,i,j,side,a,b,n

allrows={s:list(lanes(s)) for s in parts}

def stock_member(s):
    return any(s%p==0 for p in stock)

def unique(s,i):
    return EU//(F*s)<B*(orders[i]+1)

uniform_floor=EU//(F*B*(min(orders.values())+1))+1
assert uniform_floor==561788
open_projection={s:sorted({x[1] for x in allrows[s] if not unique(s,x[1])})
                 for s in parts}
open_projection={s:bs for s,bs in open_projection.items() if bs}
assert tuple(open_projection)==(17,97,193,289,769,3281,6529,9809,13073,16417,
                                 55777,55969,74593,110993,111361,149873,166753,222241,443713)
assert sum(map(len,open_projection.values()))==35
assert len(parts)-len(open_projection)==135
assert sum(not allrows[s] for s in parts)==59
assert all(s<uniform_floor for s in open_projection)
unresolved=[x for s in parts for x in allrows[s] if not unique(s,x[1]) and x[2]<=3]
assert (len(unresolved),sum(x[-1] for x in unresolved))==(126,10644325263802)
assert sum(len(xs) for xs in allrows.values())==2043
assert sum(x[-1] for xs in allrows.values() for x in xs)==10669054015119
print("SINGLETON_RESIDUE_LEDGER",len(parts),135,59,open_projection,len(unresolved),
      sum(x[-1] for x in unresolved),flush=True)

# Three zero fibres in block 31 admit a further exact 17-adic projection.
assert tuple(z%32 for z in (g*N,13*H,sigma,sigma+52*A))==(25,13,20,20)
pairs17={(97,31),(16417,31),(55969,31)}
pere17=Counter()
for s,blocks in open_projection.items():
    for i in blocks:
        if orders[i]%17:
            continue
        h,z=0,F*s
        while z%17==0:
            h,z=h+1,z//17
        t=g*(N//289)*pow(z,-1,17)%17
        d=13*H*z%17
        if h==1:
            normalized=(sigma%17,(1-(t-d)**2)%17)
        else:
            trace=(-d if not h else t)
            normalized=tuple((v-trace**2)%17 for v in (sigma,sigma+52*A))
        pere17[bool(0 in normalized)]+=1
        assert (0 in normalized)==((s,i) in pairs17)
        if (s,i) in pairs17:
            assert (h,normalized)==(0,(0,8))
assert dict(pere17)=={False:18,True:3}

p17=17
depth17=p17**3
squares17={x*x%depth17 for x in range(depth17)}
expect17={
    97:(86,(86,375,664,953,1242,1820,2976,3265,4421),
        (635020561036,70557840114,7839760012),(19775726814,2197302981,244144776)),
    16417:(171,(171,460,749,1038,1616,2772,3061,4217,4795),
           (3752025000,416891666,46321297),(116845070,12982787,1442532)),
    55969:(86,(86,664,953,1242,1531,1820,2398,3554,3843),
           (1100555565,122283952,13587106),(34273358,3808149,423129)),
}
def exact_square_read(s,ell,modulus):
    e=(F*s*ell)%modulus
    trace=(g%modulus*(N%modulus)*pow(e,-1,modulus)-13*(H%modulus)*e)%modulus
    left=(sigma-trace**2)%modulus
    return (left,(left+52*A)%modulus)

removed17=0
for s,i in sorted(pairs17):
    alpha,good,old_counts,new_counts=expect17[s]
    lift=tuple(x for x in range(1,p17*p17,p17) if exact_square_read(s,x,p17*p17)[0]==0)
    assert lift==(alpha,)
    choices=tuple(x for x in range(alpha,depth17,p17*p17)
                  if all(y in squares17 for y in exact_square_read(s,x,depth17)))
    assert choices==good and len(good)==9
    old,new=[0]*3,[0]*3
    selected=[r for r in unresolved if r[0]==s and r[1]==i]
    for _,_,j,_,a,b,n in selected:
        end=a+b*(n-1)
        old[j-1]+=n
        h=gcd(b,depth17)
        assert h==p17 and a%p17==1
        step=b*(depth17//h)
        for u in good:
            start=a+b*((u-a)//h*pow(b//h,-1,depth17//h)%(depth17//h))
            start+=step*ceil(a-start,step)
            new[j-1]+=max(0,(end-start)//step+1)
    assert (tuple(old),tuple(new))==(old_counts,new_counts)
    removed17+=sum(old)-sum(new)
    print("QP2_DEEP17_EXCEPTION",s,i,alpha,good,tuple(old),tuple(new),flush=True)
assert removed17==696482876152
assert sum(x[-1] for x in unresolved)-removed17==9947842387650
print("QP2_OPEN_AFTER_DEEP17",9947842387650,flush=True)

def check_lane(row):
    s,i,j,side,a,b,n=row
    modulus=res[i]
    D=1
    while n//D>D+1:
        D*=2
    assert D*D+D<B and n<B
    acc,hits=run_lane(modulus,a,b,n,D)
    assert bool(hits)==(gcd(acc,modulus)!=1)
    for offset,d in hits:
        ell=a+b*offset
        assert d==gcd(ell,modulus) and ell>=B and ell%orders[i]==1
        if d!=ell:
            assert not unique(s,i)
            print("PROPER_GCD_ONLY",s,i,j,side,ell,d,flush=True)
            continue
        assert ell<B**2 and modulus%ell==0
        e=F*s*ell
        k,rem=divmod(N,e)
        assert rem==0 and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        trace=g*k-13*H*e
        left=sigma-trace**2
        right=left+52*A
        def square(value):
            return value>=0 and isqrt(value)**2==value
        print("ACTUAL_SIGNED_TEST",s,i,j,side,ell,e,square(left),square(right),trace>0,flush=True)
        assert not (trace>0 and square(left) and square(right))
    return (s,i,j,side,n,D,sha256(format(acc,"x").encode()).hexdigest(),tuple(hits))

def digest(out):
    return sha256("".join(repr(row)+"\n" for row in out).encode()).hexdigest()

def check_group(label, rows, expected):
    with ThreadPoolExecutor(2) as workers:
        out=list(workers.map(check_lane,rows))
    result=(len(out),sum(x[4] for x in out),sum(len(x[-1]) for x in out),digest(out))
    assert result==expected,(label,result)
    print("QP2_CERTIFICATE",label,result,flush=True)
    return result[:2]

def expected_table(text):
    table={}
    for row in text.strip().splitlines():
        key,lanes,n,hits,digest=row.split()
        table[int(key)]=(int(lanes),int(n),int(hits),digest)
    return table

small_stock_expected=expected_table("""
4269313 44 2528557 0 df036cf958918fcb36a77c562a2ae166ea51582244e1a2b011c8b65898e43d46
5302369 34 1479075 0 ec51cc4966616ad06fbd2bffa33033f4ee587348a56d18e7bf07e2cd80433b03
5641553 13 1336668 0 90aa49c3d29acb5ddb07ebd52498b0bd7f8dd01b11340fab4ab88c2c356d7c82
23229617 33 3421811 0 15205e4edd711a79b90a320d52458c017935941eeba27c76386bb02c909b2df4
""")

unique_block_expected=expected_table("""
29 202 2374557719 0 ccc5c6e580e4b98cc1f7bc631071c919be481e3640fa667b57e29629da37fa87
30 235 2162046411 0 9d6afd88f017be0ccb1badd4288572e2379d43eeb33f4fd1f06ce4c8381cb35a
31 734 751631085 0 4ab8ef89767d41efe6a4a8ae7f50ba13ce98f49f19792059fe4c88aaefdb3b14
32 84 1882288034 0 a67037c8d53959f8d78333e990659865348b11c1786ba280838ab3b221efaf2c
33 104 502406822 0 fd92c43e7caa92a3d6cbc75cbf4b674e8323f412500c1764d67835350c12ff9b
35 142 433336538 0 78bd4fc1a39fa50610e635d15e56d598c05a5aa2933a3b9a277241608ca10141
""")

late_expected=expected_table("""
10 40 27786 0 fe8aedbc9a548f64c185488e23b233f4740fd9208521dd134494d15d67ef99f7
9 42 250093 0 19ba53cd1cacc404c784a364d20a4b62fe27f06c3a1bd46692dab6d49337975c
8 42 2250840 0 a323890b9516bea0f1c2008b0476d8c560eac95a27c18550b35394fac1714e3d
7 42 20257547 0 57e6d120594c8a5d1d2ab22bc7181f20ae4f378185c781ffaa7c680444ae43d3
6 42 182317937 0 330df5e3df081b81964fa904a389480d7c1d53f95a518f5ddb9bf889309efa3d
5 42 1640861438 0 0726844b6d63f7798c12acf6e89e4cdb606e248b0e28b2878bb7a58e0e631ceb
4 42 14767752956 0 f1b298fc597d22b0a9f2313539714f9216e05bd024506dbbe55eee5f09bb7df3
""")
grouped=[]
for p in stock:
    sset=[s for s in parts if s%p==0]
    assert len(sset)=={4269313:5,5302369:4,5641553:4,23229617:2}[p]
    rows=[x for s in sset for x in allrows[s]]
    assert all(unique(x[0],x[1]) for x in rows)
    grouped.append((("STOCK",p),rows,small_stock_expected[p]))
for i in orders:
    rows=sorted([x for s in parts if not stock_member(s) and unique(s,i)
                 for x in allrows[s] if x[1]==i],key=lambda x:x[:4])
    grouped.append((("PRIME_ONLY",i),rows,unique_block_expected[i]))
for j in range(10,3,-1):
    rows=sorted([x for s in parts for x in allrows[s] if x[2]==j and not unique(s,x[1])],
                key=lambda x:x[:4])
    grouped.append((("QUOTIENT",j),rows,late_expected[j]))

done=[x[:4] for _,rows,_ in grouped for x in rows]
rest=[x[:4] for x in unresolved]
assert len(done)==len(set(done))==1917
assert not set(done)&set(rest)
assert set(done)|set(rest)=={x[:4] for xs in allrows.values() for x in xs}
assert sum(x[-1] for _,rows,_ in grouped for x in rows)==24728751317
assert all((len(rows),sum(x[-1] for x in rows))==expected[:2]
           for _,rows,expected in grouped)
if "--controls-only" not in sys.argv:
    totals=[check_group(label,rows,expected) for label,rows,expected in grouped]
    assert (sum(x[0] for x in totals),sum(x[1] for x in totals))==(1917,24728751317)
    print("QP2_CLOSED_LOWER_PHASES",4,10,"KNOWN_PARTS_CLOSED",135,flush=True)
