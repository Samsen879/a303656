#!/usr/bin/env python3
"""Replay the original D13 singleton stock-order and capacity certificate."""
from ctypes import CDLL, Structure, POINTER, byref, c_int,c_ulong,c_char_p,c_void_p, create_string_buffer
from math import gcd,isqrt
from ctypes.util import find_library
class GmpInteger(Structure):
    _fields_=[('alloc',c_int),('size',c_int),('limbs',POINTER(c_ulong))]
PTR=POINTER(GmpInteger)
lib=CDLL(find_library('gmp'))
def bind(name,args,out=None):
    op=getattr(lib,'__gmpz_'+name)
    op.argtypes=args
    op.restype=out
    return op
init=bind('init',[PTR]); clear=bind('clear',[PTR]); parse=bind('set_str',[PTR,c_char_p,c_int],c_int)
get=bind('get_str',[c_void_p,c_int,PTR],c_void_p)
powm=bind('powm',[PTR,PTR,PTR,PTR]); mul=bind('mul',[PTR,PTR,PTR]);mod=bind('mod',[PTR,PTR,PTR]); sub=bind('sub_ui',[PTR,PTR,c_ulong])
def make(n):
    z=GmpInteger()
    init(z)
    need(parse(z,format(n,'x').encode(),16)==0,'invalid GMP integer')
    return z
def number(z,M):
    b=create_string_buffer((M.bit_length()+3)//4+8)
    get(b,16,z)
    return int(b.value,16)
def power(a,k,M):
    n,base,ex,res=[make(v) for v in (M,a,k,0)]
    try:
        powm(res,base,ex,n)
        return number(res,M)
    finally:
        for z in (n,base,ex,res):clear(z)
def trace(k,M):
    refs=[make(v) for v in (M,2,4,0,0)]
    n,a,b,c,d=refs
    try:
        for v in f'{k:b}':
            mul(c,a,b)
            sub(c,c,4)
            mod(c,c,n)
            x=a if v=='0' else b
            mul(d,x,x)
            sub(d,d,2)
            mod(d,d,n)
            a,b,c,d=(d,c,a,b) if v=='0' else (c,d,a,b)
        return number(a,M)
    finally:
        for z in refs:clear(z)
def prime_basis(cap):
    a=bytearray(b'\1')*(cap+1)
    a[:2]=b'\0\0'
    for p in range(2,isqrt(cap)+1):
        if a[p]:a[p*p::p]=b'\0'*((cap-p*p)//p+1)
    return [p for p in range(5,cap+1) if a[p]]
def combine(v):
    if len(v)==1:return v[0]
    n=len(v)//2
    return combine(v[:n])*combine(v[n:])
def prime_power(q,W):
    s=q
    while s<=W//q:s*=q
    return s
from ctypes import c_size_t
imp=bind('import',[PTR,c_size_t,c_int,c_size_t,c_int,c_size_t,c_void_p])
exp=bind('export',[c_void_p,POINTER(c_size_t),c_int,c_size_t,c_int,c_size_t,PTR],c_void_p)
from hashlib import sha256
def polymul(a,b,M):
    outn=len(a)+len(b)-1
    stride=(2*M.bit_length()+(min(len(a),len(b))-1).bit_length()+7)//8
    refs=[make(0),make(0),make(0)]
    x,y,w=refs
    try:
        for k,seq in zip((x,y),(a,b)):
            packed=b''.join(v.to_bytes(stride,'little') for v in seq)
            imp(k,len(packed),-1,1,0,0,packed)
        mul(w,x,y)
        buf=create_string_buffer(outn*stride)
        size=c_size_t()
        exp(buf,byref(size),-1,1,0,0,w)
        need(size.value<=len(buf),'packed product did not fit')
        view=memoryview(buf).cast('B')
        return [int.from_bytes(view[i:i+stride],'little')%M for i in range(0,len(buf),stride)]
    finally:
        for z in refs:clear(z)
def polynomial(b,a,M):
    n=1
    v=[1,(-a)%M]
    while n<b:
        need(2*n<=b,'polynomial degree is not a power of two')
        x=pow(a,n,M)
        power=1
        w=[]
        for z in v:
            w.append(z*power%M)
            power=power*x%M
        v=polymul(v,w,M)
        n*=2
    return v
def chirp(q,n,M):
    x=1
    t=1
    out=[]
    for _ in range(n):
        out.append(x)
        x=x*t%M
        t=t*q%M
    return out
def band_prod(a,lo,step,n,b,M):
    Q=pow(a,step,M)
    W=pow(a,lo,M)
    seed=W*pow(Q,-1,M)%M
    c,tail=divmod(n,b)
    if c:
        P=polynomial(b,Q,M)
        fq=pow(Q,b,M)
        ic=chirp(pow(fq,-1,M),max(b+1,c),M)
        fc=chirp(fq,b+c,M)
        power_value=1
        weights=[]
        for v,chi in zip(P,ic):
            weights.append(v*chi*power_value%M)
            power_value=power_value*seed%M
        conv=polymul(weights[::-1],fc,M)
        vals=[x*y%M for x,y in zip(conv[b:b+c],ic)]
        for j in sorted({0,c//2,c-1}):
            w=pow(a,lo+j*b*step,M)
            p=1
            for _ in range(b):
                p=p*(1-w)%M
                w=w*Q%M
            need(p==vals[j],'geometric seam mismatch')
        accum=1
        for v in vals:accum=accum*v%M
    else:
        accum=1
    w=pow(a,lo+c*b*step,M)
    end=1
    for _ in range(tail):
        end=end*(1-w)%M
        w=w*Q%M
    need(w==pow(a,lo+n*step,M),'shortened geometric block endpoint mismatch')
    return accum*end%M,tail

from pathlib import Path
from runpy import run_path
from json import dumps, loads
import sys

PAIR="d13-j1-state1-pair-stock/receipt.json"
PAIR_SHA="0f17368bec98feee0d67fb2b9002921f6b69ab99a39f491d465aa873ec2d7bcf"
EST="d13-j1-111361-17-cross-owner-order.py"
EST_SHA="63da0f66901482121db6b03b020d758260c7e66e4cd7a7dc176ff7184c7cc04a"
STOCK_SHA="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
D=279072
K=2**28
LIMIT=350000
KEYS=((443713,17),(633313,17))


def need(ok,why):
    if not ok:
        raise ValueError(why)


def dig(n):
    return sha256(format(n,'x').encode()).hexdigest()


def pin(p,h):
    x=p.read_bytes()
    need(sha256(x).hexdigest()==h,f"wrong pinned input {p}")
    return x


def ceil(a,b):
    return -(-a//b)


def normalized(n,m):
    q,r=divmod(n,m)
    need(r==0,"original integer denominator fails")
    return q


def exact_band(a,lo,step,n,b,c,M):
    x,t1=band_prod(a,lo,step,n,b,M)
    y,t2=band_prod(a,lo,step,n,c,M)
    need(x==y,"dual geometric parent product mismatch")
    g=gcd(x,M)
    # If nonunit, the caller must split the progression and test the literal
    # candidate cofactor or original quotient before using the certificate.
    need(g==1,("authentic nonunit",lo,step,n,g))
    return dict(first=lo,last=lo+step*(n-1),step=step,terms=n,tiles=[b,c],
                                                    tails=[t1,t2],gcd=g,product_hex=format(x,'x'),product_sha256=dig(x))


def verify_toy():
    modulus=1009*1013
    a=7
    # Test the same nonlinear polynomial packing across uneven tails and starts.
    for start,step,length in ((1,1,33),(53,7,135),(206,54,265)):
        z=1
        for i in range(length):
            z=z*(1-pow(a,start+i*step,modulus))%modulus
        for b in (4,8,16):
            got,tail=band_prod(a,start,step,length,b,modulus)
            need(got==z and tail==length%b,"geometric multipoint scalar control")


def Fermat_cofactor_control(p):
    # A literal order-5168 prime of the unreduced stock. Derive the
    # first two digits of (3^2584+1)/p from the Fermat quotient of 3.
    m=p*p
    h=normalized(p-1,2584)
    q=normalized(pow(3,p-1,p*m)-1,p)
    ih=pow(h,-1,m)
    u=(-q*ih)%m
    t=(u+p*ih*(h*(h-1)//2)*u*u)%m
    t_direct=normalized(3**2584+1,p)%m
    need(t==t_direct and t%p==2584*q%p and t%p!=0,"raw cyclotomic cofactor control")
    return dict(order=5168,p=p,F_over_p_mod_p2=t,Fermat_quotient_mod_p2=q)


def verify_candidate(native,E,p,L,U,r,M):
    # Only a certified prime may use this singleton branch. The example call
    # below supplies a proved projected prime from the predecessor receipt.
    g,H,N,A,C,_=native
    e=E*p
    need(L<=p<=U and p%D==r and e%32==17 and (C-(13*H*e)**2)%27==9,
                        "candidate leaves original heights or signed phase")
    k,rem=divmod(N,e)
    if rem:
        return dict(p=p,e=e,N_mod_e=rem,stock_gcd=gcd(p,M))
    T=g*k-13*H*e
    rr=[c-T*T for c in (C,C+52*A)]
    return dict(p=p,e=e,k=k,stock_gcd=gcd(p,M),
                                                    squares=[x>=0 and isqrt(x)**2==x for x in rr],
                                                    radicands=rr)


def run(root):
    verify_toy()
    parent=loads(pin(root/PAIR,PAIR_SHA))
    need(parent["signed_keys_open"]==44 and parent["both_keys_remain_open"] and
                        parent["j"]==parent["state"]==1,"wrong incoming singleton ledger")
    pin(root/EST,EST_SHA)
    atlas=run_path(str(root/EST))
    inputs=root/"D13_j9_mixed1268081_sparse_work"
    base=root/"D13_qp3_lower_phase_transfer"
    floor=root/"d13-owner33-global-floor-pub/PROOF.md"
    native=atlas["native_receiver"](inputs,root/"D13_j9_951473_two_gates/replay.py")
    g,H,N,A,C,tags=native
    stock,source,*_=atlas["recover"](inputs,base,floor,KEYS[0])
    F,B=source["original_denominator"],source["source_floor"]
    EL,EU=source["original_height"]
    M=stock[31]
    need(tags==parent["anchors"]==[1694572635,337744603] and
                        dig(M)==STOCK_SHA and M.bit_length()==3635 and F*B**3>EU and
                        pow(3,2584,M)==M-1 and
                        all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19)) and
                        g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2,
                        "original owner or receiver differs")
    Kraw=normalized((3**152+1)*(3**136+1),3**8+1)
    removed=149873
    raw=normalized(3**2584+1,Kraw)
    need(raw==M*removed and gcd(M,removed)==1 and
                        all(removed%d for d in range(3,isqrt(removed)+1,2)) and
                        pow(3,2584,removed)==removed-1 and
                        all(pow(3,5168//p,removed)!=1 for p in (2,17,19)),
                        "removed stock factor control did not reproduce")
    rows=[]
    for key,row in zip(KEYS,parent["singleton_remaining"],strict=True):
        need(tuple(row["key"])==key and row["owner"]==31,"wrong original singleton order")
        live=atlas["recover"](inputs,base,floor,key)[3]
        control=[(L,U,d) for z,role,L,U,d in live if z==1 and role==(31,)]
        L,U,r=row["L"],row["U"],row["r"]
        E=F*key[0]
        need(control==[(L,U,D)] and L%D==U%D==r and r%32==17 and r%323==1 and
                            ceil(EL,E)<=L<=U<=EU//E and normalized(N,E)%M==0 and
                            (E*L)%32==key[1] and (C-(13*H*E*L)**2)%27==9,
                            "archived singleton leaves original chart")
        d3=9 if r%27==17 else 3
        need((r+1)%d3==0 and (r+1)%(3*d3)!=0,"wrong exact 3-adic exponent for p+1")
        rows.append([L,U,r,d3])
    (L1,U1,r1,_),(L2,_,_,_)=rows
    wm=max((U-1)//5168 for _,U,_,_ in rows)
    wp=max((U+1)//(2*d3) for _,U,_,d3 in rows)
    primes=prime_basis(LIMIT)
    h1=2584*combine([prime_power(p,wm) for p in primes])
    h2=9*combine([prime_power(p,wp) for p in primes])
    a=power(2,h1,M)
    plus=trace(h2,M)
    need(gcd(M,a-1)==gcd(M,plus+2)==1 and gcd(a,M)==1,
                        "a bounded smooth group actually meets the reduced stock")
    need(pow(2,h1%(removed-1),removed)==1 and
                        trace(h2%(removed+1),removed)==removed-2,
                        "raw-stock positive control lost expected factors")
    short=Fermat_cofactor_control(removed)
    # The smooth-stock identities above eliminate only whole smooth groups.
    # This further polynomial eliminates all low orders of the powered unit.
    length=K//4
    cap_tiles=[exact_band(a,1+i*length,1,length,4096,8192,M) for i in range(4)]
    need([(t["first"],t["last"]) for t in cap_tiles]==
         [(1+i*length,(i+1)*length) for i in range(4)],"order tiles are not a partition")
    value=1
    for t in cap_tiles:
        value=value*int(t["product_hex"],16)%M
    cap=dict(terms=K,gcd=gcd(value,M),tiles=cap_tiles,product_sha256=dig(value))
    need(cap["gcd"]==1 and cap["product_sha256"]=="93844fa82ae029069e4fc1ece91544ed8df095d7cfa55bf9368ea03717f9768d",
                        "native full-order fold differs")
    pure46_lo=ceil(M,U1**46)
    pure46_hi=M//L1**46
    r=(M*pow(r1,-46,D))%D
    need(pure46_lo>1 and pure46_hi<B**2 and M<L1**47 and
                        r==25841 and r%32==17 and r%3==2 and r%5168==1,
                        "pure occupancy cofactor hypotheses")
    mm=(pure46_hi-1)//5168
    need(mm<(LIMIT+1)**2 and mm<=wm,"more than one exceptional prime can occur")
    smax=mm//(K+1)
    expected=[1,5,7,11,13,17,19,23,25]
    need(smax==28 and [s for s in range(1,smax+1) if gcd(s,6)==1]==expected,
                        "unexpected pure occupancy packet")
    jobs=[]
    for s in expected:
        v=((r-1)//5168)*pow(s,-1,54)%54
        lo=max(K+1,ceil(pure46_lo-1,5168*s))
        hi=(pure46_hi-1)//(5168*s)
        lo+=(v-lo)%54
        hi-=(hi-v)%54
        n=(hi-lo)//54+1
        need(n>0,"unexpected empty order interval")
        b=min(8192,1<<isqrt(n).bit_length())
        piece=exact_band(a,lo,54,n,b,b//2,M)
        piece.update(s=s,residue=v)
        jobs.append(piece)
    pin_products = [
        "a39c6dd8ba46ef977c3646cc3dec2e5906470fc4bdbd827c5c51271970812ca9",
        "46ac5ee58d8428c7138f4b760bb4f94283f5d78f4c36a514f7a40a1ad403846e",
        "9c0a312597738755b69f003781f6e18db40d19daa3867f2ad8537f4d1b28bc78",
        "42d412440952d520acc38008b5ff3a88150fb9f725f0d57e610ef7b581f7758d",
        "234e87ccfc16d818fedd7a7c9b3e8cd3c206582715ac1338c7626dd224648037",
        "89c54842819f55b1fc79736698f9511d0e6bda549d900cac5caca0aa3b99ec1e",
        "badb627fe281d6e3f12086b7c044feb3a8c08d91626f8aa2ae6561adcff3d60f",
        "1fbe8caccb2a1d9968e0fb85b1194c6504b8b800400604f9278ab9be37ab4346",
        "f8ae57cae98c6fc36937a801161cfdb85dc62352c077f2f8ee5a08f4d0dc8568",
    ]
    need([j["product_sha256"] for j in jobs]==pin_products,"native cofactor roots changed")
    omitted=[j["s"] for j in jobs if j["s"]!=1]
    need(sorted(set(expected)-set(omitted))==[1],"missing-packet scope control")
    need(sum(j["terms"] for j in jobs)==142550480 and M<L2**47 and
                        [(j["s"],j["tails"]) for j in jobs]==
                        [(s,[j["terms"]%b for b in j["tiles"]]) for s,j in zip(expected,jobs,strict=True)],
                        "packet arithmetic does not cover native endpoints")
    # Do not rerun the predecessor local lift or descent. Its prime adverse
    # is byte-pinned and a fresh literal quotient check is cheap.
    adverse=parent["singleton_adverse"]["p"]
    check=verify_candidate(native,F*KEYS[0][0],adverse,L1,U1,r1,M)
    need(check["N_mod_e"]==parent["singleton_adverse"]["N_mod_e"] and
                        check["stock_gcd"]==1 and check["N_mod_e"]>0,
                        "literal nondivisor adverse mismatch")
    return dict(receiver=tags[0],anchors=tags,j=1,state=1,signed_keys_open=44,
                                                    residual_keys=KEYS,singleton_ranges=rows,stock_sha256=STOCK_SHA,
                                                    literal_height=[EL,EU],F=F,prime_floor=B,
                                                    smooth=dict(B=LIMIT,test_primes=len(primes),minus_bits=h1.bit_length(),
                                                                                                    plus_bits=h2.bit_length(),minus_gcd=1,plus_gcd=1,
                                                                                                    minus_power_sha256=dig(a),plus_trace_sha256=dig(plus),
                                                                                                    both_raw_gcds=removed,raw_cofactor_control=short),
                                                    powered_order_fold=cap,
                                                    excluded_cofactor_lane=dict(first=pure46_lo+(r-pure46_lo)%D,
                                                                    last=pure46_hi-(pure46_hi-r)%D,raw=[pure46_lo,pure46_hi],
                                                                    D=D,r=r,max_s=smax,jobs=jobs,all_unit=True,
                                                                    omission=dict(s=1,terms=jobs[0]['terms'],whole_gcd=None)),
                                                    max_distinct_stock_primes_443713=45,max_distinct_stock_primes_633313=46,
                                                    combined_capacity=46,literal_projected_adverse=check)


if __name__=="__main__":
    need(len(sys.argv)==2,"usage: replay.py PINNED_DEPENDENCY_DIRECTORY")
    sys.stdout.write(dumps(run(Path(sys.argv[1]).resolve()),sort_keys=True,separators=(",",":"))+"\n")
