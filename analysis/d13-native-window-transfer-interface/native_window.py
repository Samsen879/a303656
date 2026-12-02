#!/usr/bin/env python3
"""Read-only exact D13 window geometry, lane support and receipt binding."""
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
from json import dumps,loads
from math import gcd,isqrt,prod
from pathlib import Path
from zipfile import ZipFile
import argparse

PROJECTION_PIN="008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741"
J10_PIN="1e0fd451fb8047fe786066815058b35bd0460b83ab2aaad3f049df2d31b4cc1d"
J11_PIN="5a188d754dcd272a347e63705519f83515adcc6f12a2d66f795bfcf2fdbb81ab"
F=44207255603145529268429377537
Q=797493430081
P3=55432752090077377
EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705
WORD,EARLY,ALIGNED=323,1001,323323
NATIVE_CAP,VISIT_CAP=1<<39,1<<32
ORDERS={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
BLOCK31="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"


class Incompatible(ValueError):
    """A route, candidate or receipt does not match the phase contract."""


def need(ok,message):
    if not ok:
        raise Incompatible(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned_file(path,expected):
    with path.open("rb") as f:
        digestor=sha256()
        for chunk in iter(lambda:f.read(65536),b""):
            digestor.update(chunk)
    need(digestor.hexdigest()==expected,"archive SHA-256 mismatch")
    return ZipFile(path)


def member(z,name,expected):
    raw=z.read(name)
    need(digest(raw)==expected,f"member SHA-256 mismatch for {name}")
    return loads(raw)


def ceildiv(x,m):
    return -(-x//m)


def crt(a,m,b,n):
    need(gcd(m,n)==1,"CRT moduli must be coprime")
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)


def actual_quotient(N,e,lower,upper):
    need(e>0,"nonpositive original denominator")
    k,rem=divmod(N,e)
    need(rem==0 and lower<=k<=upper,"original quotient is nonintegral or outside its box")
    return k


@dataclass(frozen=True)
class Window:
    j: int
    s: int
    sign: int
    E: int
    physical: tuple
    a: int
    b: int
    n: int

    @classmethod
    def from_original(cls,j,s,sign,root,root_modulus):
        need(j>=1 and s>=1 and sign in (1,17),"invalid phase key")
        E=F*s
        m=3**(2*j+1)
        b=32*m
        need(root_modulus%m==0 and gcd(E,b)==1,"root precision or denominator unit test failed")
        e0=crt(root*(1+3**(2*j))%m,m,sign,32)
        low,high=ceildiv(EL,E),EU//E
        u0=e0*pow(E,-1,b)%b
        a=u0+b*ceildiv(low-u0,b)
        n=max(0,(high-a)//b+1)
        need(n>0 and a-b<low<=a<=a+b*(n-1)<=high<a+b*n,"native interval is empty or incorrectly clipped")
        return cls(j,s,sign,E,(low,high),a,b,n)

    @property
    def key(self):
        return [self.s,self.sign]

    @property
    def native(self):
        return [self.a,self.b,self.n]

    def contains_exponent(self,e):
        u,rem=divmod(e,self.E)
        return rem==0 and self.physical[0]<=u<=self.physical[1] and (u-self.a)%self.b==0

    def clip_count(self,width):
        need(width>0,"nonpositive clip width")
        return ceildiv(self.n,width)

    def clip(self,index,width):
        need(0<=index<self.clip_count(width),"clip ordinal is outside the authentic window")
        lo=index*width
        hi=min((index+1)*width,self.n)-1
        u=[self.a+self.b*lo,self.a+self.b*hi]
        return dict(index=[lo,hi],u=u,e=[self.E*t for t in u],positions=hi-lo+1)


@dataclass(frozen=True)
class GateProfile:
    denominator: int
    gates: dict

    def check(self,window):
        need(window.E==self.denominator,"gate profile has a different original denominator")
        want={7,11,13,17,19,23,31,37,41,47,61,79,89}
        need(set(self.gates)==want,"gate set differs from the original native contract")
        need(all(xs==sorted(set(xs)) and all(0<u<p for u in xs) for p,xs in self.gates.items()),
             "invalid or ambiguous physical gate residues")
        need(all(gcd(window.b,p)==1 for p in want),"quotient stride is not invertible at a gate prime")

    def order(self):
        extra=set(self.gates)-{7,11,13,17,19}
        return sorted(extra,key=lambda p:(Fraction(len(self.gates[p]),p),p))


def factors(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
    if n>1:
        out.append(n)
    return out


def order_stocks(hex_by_block):
    need(set(hex_by_block)==set(ORDERS),"residual stock labels differ")
    blocks={i:int(h,16) for i,h in hex_by_block.items()}
    all_blocks=prod(blocks.values())
    for i,m in blocks.items():
        order=ORDERS[i]
        need(m>1 and gcd(m,all_blocks//m)==1,"stock blocks must be pairwise coprime")
        need(pow(3,order,m)==1 and all(gcd(pow(3,order//p,m)-1,m)==1 for p in factors(order)),
             f"exact order is unverified at stock block {i}")
    return blocks


def rules():
    need(Q*P3==F,"factorization of the fixed numerator multiplier differs")
    bound=isqrt(isqrt(EU//Q))+1
    need(F*bound**3>EU,"the two-factor support cap is unavailable")
    floors={i:1+m*ceildiv(bound-1,m) for i,m in ORDERS.items()}
    rd={ (i,):(m,floors[i]) for i,m in ORDERS.items() }
    rd.update({(i,k):(gcd(ORDERS[i],ORDERS[k]),floors[i]*floors[k])
               for i,k in combinations_with_replacement(ORDERS,2)})
    six=[(29,),(30,),(31,),(29,30),(29,31),(30,31)]
    need(all(any(m%rd[r][0]==0 and h>=rd[r][1] for r in six) for m,h in rd.values()),
         "the six label mask no longer covers the 27 allocation rules")
    return rd,six


@dataclass(frozen=True)
class Lanes:
    tags: dict
    starts: tuple
    edges: tuple
    blocks: tuple
    modulus: int
    width: int

    def prefix_stats(self,lo,hi):
        visits=words=0
        last=None
        for x in self.starts:
            first=x+ALIGNED*max(0,ceildiv(lo-x,ALIGNED))
            if first<=hi:
                steps=(hi-first)//ALIGNED
                visits+=steps+1
                words+=steps//256+1
                last=max(last if last is not None else lo,first+steps*ALIGNED)
        return visits,words,last


def lane_plan(window,profile,stock):
    profile.check(window)
    rd,six=rules()
    # The compact protocol stores one tag per aligned lane. An onset
    # within the height interval requires splitting that protocol.
    need(all(h<=window.physical[0] and window.b*WORD%m==0 for m,h in rd.values()),
         "height onsets or allocation modulus require a split lane")
    tags={}
    promoted=[]
    edges=set()
    for r in range(WORD):
        u=window.a+window.b*r
        if any(u%p not in profile.gates[p] for p in (17,19)):
            continue
        mask=sum(1<<i for i,name in enumerate(six) if u%rd[name][0]==1)
        if mask and r<window.n:
            tags[r]=mask
            lanes=[x for x in range(r,min(window.n,ALIGNED),WORD)
                   if all((window.a+window.b*x)%p in profile.gates[p] for p in (7,11,13))]
            if lanes:
                promoted.extend(lanes)
                edges.update(edge for edge,(m,_) in rd.items() if u%m==1)
    need(bool(promoted),"the selected projection is empty")
    choices=(blocks for k in range(len(stock)+1) for blocks in combinations(sorted(stock),k)
             if all(set(blocks).intersection(edge) for edge in edges))
    cover=min(choices,key=lambda bs:(prod(stock[i] for i in bs),bs))
    width=min(NATIVE_CAP,ALIGNED*(VISIT_CAP//len(promoted)))
    need(width>0 and len(promoted)*ceildiv(width,ALIGNED)<=VISIT_CAP,"native visit cap exceeded")
    need(0<window.n<1<<64 and window.b*ALIGNED<1<<128,"native serialization width exceeded")
    need(all(gcd(window.b*ALIGNED,p)==1 for p in profile.order()),
         "packed stride is not invertible in an extra-gate wheel")
    return Lanes(tags,tuple(sorted(promoted)),tuple(sorted(edges)),cover,prod(stock[i] for i in cover),width)


def archived_projection(window,row):
    # One exact CRT column per archived state. This independently counts
    # the compressed 17/19 projection in the authentic signed height box.
    need([row["s"],row["phase"]]==window.key and row["physical"]==list(window.physical),"archived row is for another signed sector")
    m=3**(2*window.j+1)
    tally=0
    for r,u0,top,_,deep,alpha,gamma,counts in row["states"]:
        need(r==u0%WORD and top==(window.physical[1]-u0)//(32*WORD),"archived state has the wrong physical ceiling")
        low=deep[0]
        x0=(alpha+gamma*3**(2*window.j))%m
        first=x0+m*ceildiv(low-x0,m)
        subtotal=max(0,(top-first)//m+1)
        need(subtotal==counts[window.j-1],"archived state count disagrees with the CRT column")
        if subtotal:
            need(window.contains_exponent(window.E*(u0+32*WORD*first)),"archived state is outside the original signed phase")
        tally+=subtotal
    need(tally==row["counts"][window.j-1],"archived projection total disagrees")
    return tally


def check_receipt(window,lanes,plan_sha,clip,receipt,require_packed=False):
    # `plan_sha` is an authenticated plan binding, never supplied by the
    # receipt as authority. Old receipt keys omit j.
    need(receipt["plan_sha256"]==plan_sha and receipt["key"]==window.key
         and receipt["clip"]==clip,"receipt identity is for another plan or clip")
    need(receipt["cover"]==list(lanes.blocks),"block cover differs")
    need(all(window.contains_exponent(e) for e in receipt["e"]),
         "receipt exponent fails the signed phase congruence")
    geometry=window.clip(clip,lanes.width)
    need(all(receipt[k]==geometry[k] for k in ("index","u","e")),"receipt spans different original coordinates")
    hashes=receipt.get("stream_hashes",receipt.get("stream_sha256"))
    need(len(hashes)==2 and hashes[0]==hashes[1] and len(bytes.fromhex(hashes[0]))==32,
         "native stream commitments differ")
    atoms=receipt["atoms"]
    atom_hash=digest(canonical(atoms))
    need(receipt.get("atom_hashes",receipt.get("atom_sha256"))==[atom_hash]*2,
         "native per-mask commitments differ")
    tags=[t for t,_,_ in atoms]
    need(tags==sorted(set(tags)) and set(tags)<=set(lanes.tags.values()),"per-mask labels differ")
    need(all(c>0 and 0<=int(v,16)<lanes.modulus and format(int(v,16),"x")==v for _,c,v in atoms),
         "per-mask count or canonical residue is invalid")
    product=prod(int(v,16) for _,_,v in atoms)%lanes.modulus
    need(sum(c for _,c,_ in atoms)==receipt["terminal"] and int(receipt["product"],16)==product,
         "per-mask fold disagrees with the receipt")
    visits,words,_=lanes.prefix_stats(*geometry["index"])
    need((receipt["visits"][0],receipt["visits"][3])==(visits,words),"clipped prefix work disagrees")
    need(receipt.get("terminal_bytes",receipt.get("stream_bytes"))==9*receipt["terminal"],
         "terminal byte count differs")
    need(receipt["gcd"]==format(gcd(product,lanes.modulus),"x"),"receipt gcd disagrees")
    packed=receipt.get("packed_reference")
    if require_packed or packed is not None:
        need(packed==dict(stream_sha256=hashes[0],atom_sha256=atom_hash,
                          prime_words=words,terminal=receipt["terminal"]),
             "packed endpoint attestation is missing or disagrees")
    return atoms,product


def fold(window,lanes,plan_sha,receipts,expected_terminal,omit=None,packed_clips=()):
    """Fold ordered authenticated receipts, retaining null gcd on gaps."""
    last=previous=-1
    omitted=False
    missing=[]
    counts={}
    products={}
    seen=terminal=0
    for i,receipt in receipts:
        need(i>previous,"duplicate or out-of-order receipt")
        previous=i
        atoms,_=check_receipt(window,lanes,plan_sha,i,receipt,require_packed=i in packed_clips)
        if i==omit:
            omitted=True
            continue
        if i>last+1:
            missing.append([last+1,i])
        last=i
        seen+=1
        terminal+=receipt["terminal"]
        for tag,n,value in atoms:
            counts[tag]=counts.get(tag,0)+n
            products[tag]=products.get(tag,1)*int(value,16)%lanes.modulus
    if last+1<window.clip_count(lanes.width):
        missing.append([last+1,window.clip_count(lanes.width)])
    need(omit is None or omitted and any(lo<=omit<hi for lo,hi in missing),"omission failed")
    result=prod(products.values())%lanes.modulus
    enough=not missing
    if enough:
        need(expected_terminal is not None and terminal==expected_terminal,
             "complete geometric coverage still requires an independent terminal rank")
    return dict(clips=seen,terminal=terminal,missing=missing,
                covered_product=format(result,"x"),
                whole_gcd=format(gcd(result,lanes.modulus),"x") if enough else None,
                per_mask=[[t,counts[t],format(products[t],"x")] for t in sorted(counts)])


def controls(args):
    with pinned_file(args.projection,PROJECTION_PIN) as z:
        archive=member(z,"qp3_cross_phase_receipt.json",
                       "82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034")
    with pinned_file(args.j10,J10_PIN) as z:
        ledger=member(z,"evidence/j10_ledger.json","4cda3dcab46844a04c546561d07217f6b374c0a7da58c4cca45d93300c2f3db3")
        receipt10=member(z,"evidence/clips/whole-1-17-16000.json","9918720e3e3f1bbf4bc895d31a9c266a95edfc80178d057bb3c9d721e5cf7d15")
        plan10=member(z,"evidence/plan.json","632ff06475d8bdba9508d045e1170377a60240fe6d2d441918d145239fc97382")
        route=member(z,"evidence/signed_route.json","761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551")
        hx=dict(member(z,"evidence/stocks.json","4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))
    with pinned_file(args.j11,J11_PIN) as z:
        plan11=member(z,"s1.json","d1ce9d2799bf08099566708fb4e156ea6e99f9558d91d4892ba7a76c9cea0450")
        close11=member(z,"full_sign17.json","2b16428e43be731806ee280f139a92dc76e5123378ccdacce62f0c16ea209740")
        receipt11=member(z,"tail/spool/1-17-01777.clip.json","0268a45df7f566e2b0880897253ac32490d712f593b3c18f15f8ecabc79a92c5")
    need(ledger["phase"]==10 and ledger["phase_closed"] and not ledger["open_keys"],
         "the authentic j=10 ledger has open windows")
    need(close11["phase"]==11 and close11["key"]==[1,17] and close11["whole_sign_cover_gcd"]=="1"
         and close11["clips"]==[0,1778] and close11["whole_sign_cover_blocks"]==[31]
         and close11["scope_status"]=="excluded_in_full_original_residual_stock",
         "the j=11 control is not the authenticated excluded neighbor")
    need(archive["period"]==32*WORD and (archive["root"]["1"]+archive["root"]["17"])==archive["root_modulus"],
         "archived signs or signed projection period differ")
    wrow=next(r for r in archive["windows"] if (r["s"],r["phase"])==(1,17))
    prof=GateProfile(F,dict(route["gate_data"]))
    stock=order_stocks(hx)
    need(dict(plan11["stock"])==hx,"the two authenticated stock assignments differ")
    need(digest(hx[31].encode())==route["stock31_sha256"]==BLOCK31,"block 31 is not the pinned original")
    w={j:Window.from_original(j,1,17,archive["root"]["17"],archive["root_modulus"]) for j in (9,10,11)}
    plans={j:lane_plan(w[j],prof,stock) for j in w}
    need(w[10].native==route["native"] and list(w[10].physical)==route["physical"],"j=10 provenance cross-check failed")
    need(sorted(plans[10].tags.items())==[tuple(x) for x in route["tags"]] and len(plans[10].starts)==route["starts"]
         and digest(canonical(plans[10].starts))==route["starts_sha256"],"original j=10 prefix lanes differ")
    for j in w:
        projected=archived_projection(w[j],wrow)
        count=sum(1+(w[j].n-1-r)//WORD for r in plans[j].tags)
        need(count==projected,"independent native lanes and archived 17/19 projection disagree")
    jr=next(z for z in plan11["windows"] if z["key"]==[1,17])
    pin11=close11["plan_sha256"]
    need(jr["native"]==w[11].native and jr["clip_width"]==plans[11].width and jr["order"]==prof.order(),
         "neighboring j=11 native plan differs")
    need(digest(canonical(receipt11["receipt"]))==receipt11["receipt_sha256"],"j=11 receipt envelope mismatch")
    at11=receipt11["receipt"]
    part11=fold(w[11],plans[11],pin11,[(1777,at11)],None)
    need(part11["whole_gcd"] is None and part11["missing"]==[[0,1777]],"partial-coverage guard failed")
    at10=receipt10["receipt"]
    need(digest(canonical(at10))==receipt10["sha256"],"j=10 receipt envelope mismatch")
    row10=plan10["whole_windows"][0]
    need(row10["native"]==w[10].native and row10["clip_width"]==plans[10].width
         and row10["cover"]["blocks"]==list(plans[10].blocks) and row10["order"]==prof.order(),
         "j=10 archived native plan differs")
    check_receipt(w[10],plans[10],digest(canonical(plan10)),16000,at10,require_packed=True)
    ablated=fold(w[11],plans[11],pin11,[(1777,at11)],None,omit=1777)
    need(ablated["whole_gcd"] is None and ablated["clips"]==0 and ablated["missing"]==[[0,1778]],
         "omitting the archived endpoint did not remove exactly that receipt")
    try:
        fold(w[11],plans[11],pin11,[(1777,at11),(1777,at11)],None,omit=1777)
    except Incompatible as exc:
        need(str(exc)=="duplicate or out-of-order receipt","duplicate control failed at the wrong check")
    else:
        raise Incompatible("duplicate omitted receipt was accepted")

    # Rebind the old receipt to a new synthetic plan hash. It has the same
    # s, sign, mask and block, and 16000 is a legal j=9 clip ordinal.
    binding=digest(canonical(dict(j=9,key=w[9].key,native=w[9].native,width=plans[9].width)))
    moved=dict(at10,plan_sha256=binding)
    try:
        check_receipt(w[9],plans[9],binding,16000,moved)
    except Incompatible as exc:
        rejection=str(exc)
    else:
        raise Incompatible("cross-phase transplant was accepted")
    need(rejection=="receipt exponent fails the signed phase congruence","transplant failed at the wrong checkpoint")
    m9=3**19
    residue=archive["root"]["17"]*(1+3**18)%m9
    transplanted=at10["e"][-1]%m9
    need(transplanted!=residue,"negative control did not change the phase residue")

    report={}
    for j in w:
        win,lanes=w[j],plans[j]
        idx=win.clip_count(lanes.width)-1
        final=win.clip(idx,lanes.width)
        visits,words,last=lanes.prefix_stats(*final["index"])
        need(last is not None and win.contains_exponent(win.E*(win.a+win.b*last)),"last prefix address is outside its signed window")
        report[j]=dict(native=win.native,denominator=win.E,quotient_stride=win.b*ALIGNED,
                       clips=idx+1,clip_width=lanes.width,last_clip=idx,final_geometry=final,
                       projected_17_19=wrow["counts"][j-1],prefix_lanes=len(lanes.starts),
                       tags=sorted(set(lanes.tags.values())),allocation_edges=lanes.edges,
                       target_blocks=lanes.blocks,target_bits=lanes.modulus.bit_length(),
                       final_prefix_visits=visits,final_packed_words=words,
                       last_prefix_index=last,last_prefix_e=win.E*(win.a+win.b*last))
    return dict(windows=report,j9_scope="authenticated nonempty projection; no native terminal rank or closure in supplied seals",
                j11_archived_endpoint=dict(terminal=at11["terminal"],streams=at11["stream_sha256"],missing=part11["missing"],
                                           whole_gcd=part11["whole_gcd"]),
                transplant=dict(source_phase=10,target_phase=9,clip=16000,same_key_mask_and_cover=True,rejected=rejection,
                                modulus=m9,required_exponent_residue=residue,transplanted_exponent_residue=transplanted))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--projection",required=True,type=Path)
    p.add_argument("--j10",required=True,type=Path)
    p.add_argument("--j11",required=True,type=Path)
    args=p.parse_args()
    print(canonical(controls(args)).decode(),end="")
