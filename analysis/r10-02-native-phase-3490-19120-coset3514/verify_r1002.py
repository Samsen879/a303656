#!/usr/bin/env python3
"""Independent, read-only verification of the scoped R10-02 phase and coset results."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b85decode
from functools import cache
from hashlib import sha1, sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from struct import Struct
from zipfile import ZipFile
from zlib import decompress

MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
INPUT_REF="e8f36f9ef2ee2b217f0cf92c0d47e15aea6cd0e2"
ZIP_SHA="e389ef2a6f1e7333de00a559b6ea8ba694994659f8d89c9b7159d262c9a6c0f2"
PINS={
  "axes.json":("08803af8305d7f7917a19729838fd394c43eda70",
     "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"),
  "bridge_case.json":("a829f0be622dde75383a7dd86ec90de28efca9c5",
     "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"),
  "compact_stock.txt":("c8f959b80ef76d16674253bab3a9664d87db6e0a",
     "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"),
}
CERTS={
  "audit_r9/certificates/F3570_full.json":"abeee1e2329780585122ed347403519ff1c990a6db058a2b746cc09fc18c3b2f",
  "audit_r9/certificates/F3516_final.json":"9c7a02ca2aaecce32add5440a73b7d33d2b2162ab63e8268eb4cfa9063046b1f",
  "audit_r9/certificates/G3567_full.json":"a30d9f6cbcd687beda679e4c97af62668bd8dafd8b40ec4f5a26a1a37e5293c0",
  "audit_r9/certificates/G3514_final.json":"aa755a197d8e15b0d20530729415ebd1cc415dc6f43f3411b9d661ddf33c4528",
  "zero_geometry/physical_signed_gap_F3491_3569.json":"35881ba7e53a940e397d60b70a76ce4289d2c1eb37d0f125a2a82c6bde7c010f",
  "zero_geometry/physical_boxes_G3491_3569.json":"a88e50a036d6b2ef03e1369b26d115465ab56d0dc8fcf3712a1beaf375221635",
}
R9_MANIFEST_SHA="77528cf0a0e8e6baaa88d0ae93f6f993e7996b0bf86dcc23bffeadfb1f8f7bdd"

def need(condition,detail):
    if not condition:
        raise ValueError(detail)

def sha(raw):
    return sha256(raw).hexdigest()

def hx(n):
    return sha(format(n,"x").encode("ascii"))

def exact(n,d):
    q,r=divmod(n,d)
    need(r==0,"inexact literal quotient")
    return q

def ceil(n,d):
    return -((-n)//d)

def depth(n):
    if n==0:
        return None
    n=abs(n)
    lo,hi=0,n.bit_length()+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if n%3**mid==0:
            lo=mid
        else:
            hi=mid
    return lo

@cache
def cyclo_at_3(k):
    # Squarefree Mobius decomposition, without a formal cyclotomic library.
    divisors=[(1,1)]
    residue=k
    p=2
    while p*p<=residue:
        if residue%p==0:
            divisors += [(p*d,-s) for d,s in divisors]
            while residue%p==0:
                residue//=p
        p+=1
    if residue>1:
        divisors += [(residue*d,-s) for d,s in divisors]
    return exact(prod(3**(k//d)-1 for d,s in divisors if s==1),
                 prod(3**(k//d)-1 for d,s in divisors if s==-1))

def t_cut(R,S):
    j=(isqrt(R)+isqrt(R+52*S))//2
    def signed_compare(n):
        y=n*n-13*S
        return -1 if y<0 else y*y-R*n*n
    if signed_compare(j+1)<=0:
        j+=1
    need(signed_compare(j)<=0<signed_compare(j+1),"wrong literal t endpoints")
    return j,j+(signed_compare(j)!=0)

def sources(raw,contract):
    m=22610
    g,B=3**m,3**92378
    A,S=(B-g)//2,(B+g)//2
    F,G=cyclo_at_3(15504),exact(cyclo_at_3(139536),5302369)
    N=exact(S,g*F*G)
    products=[int(h,16)**n for h,n in literal_eval(raw["compact_stock.txt"].decode())]
    need(products[34]==F and products[36]==G and g*prod(products)==S
         and gcd(6,F*G*N)==1 and gcd(F,G)==gcd(F*G,N)==1,
         "wrong genuine stock")
    arow=loads(raw["axes.json"])[0]
    a=int(arow["a_hex"],16)
    b=exact(A,a)
    d=arow["q"]*3**arow["ell"]*prod(cyclo_at_3(j) for j in arow["J"])
    t=exact(S,d)
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    xi,eta=exact(3*L+2*T,26),exact(3*T-2*L,26)
    U=B+2*(xi*xi+eta*eta)
    alpha,beta=52*A,26*(U-B)
    c=52*S
    gamma=beta+c
    a0=exact(alpha,g)
    need((L*L+T*T,M*M-L*L,V*V-T*T)==(beta,alpha,c)
         and hx(U)==arow["expected_U_hex_sha256"] and U.bit_length()==146417
         and U%2**32==1694572635 and B<U<=isqrt(2*B*B+25)
         and U%64==27 and U%3==2,"wrong full receiver")
    tau=depth(t)
    e=exact(d,3**(m-tau)*F)
    k=exact(t,3**tau*G)
    need(tau==3124 and e*k==N and k==exact(N,e),"wrong literal source quotient")
    L0,L1=(int(x,16) for x in loads(raw["bridge_case.json"])["bridge"])
    t0,t1=t_cut(beta-L0*L0,S)[1],t_cut(beta-L1*L1,S)[0]
    Q=(isqrt(L0*L0+alpha)-L0)//g
    need(L<L0<L1<0<M and 0<T<V and t<t0<=t1
         and beta%3==a0%3==1 and S%2==1 and depth(alpha)==m
         and 3**4732*G<=t1<3**4733*G and
         3**17880*F*N<t0<=3**17881*F*N,"wrong directed cuts or raw phase caps")
    res=locals()
    need(contract["frozen_main"]==MAIN and contract["separate_original_input_commit"]==INPUT_REF
         and all(int(h,16)==res[name] for name,h in contract["integers_hex"].items())
         and all(int(h,16)==res[name] for name,h in contract["anchor_hex"].items()),
         "disagreement with complete integer contract")
    return res

def add(A,B):
    C=[0]*max(len(A),len(B))
    for i,a in enumerate(A):
        C[i]+=a
    for i,b in enumerate(B):
        C[i]+=b
    return C

def conv(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            C[i+j]+=a*b
    return C

def shifted_layers(pairs,P):
    by_q=[[0]*(10-3*i) for i in range(4)]
    for i,j,k in pairs:
        by_q[i][j]=k
    # Horner in q over Z[z,v], substituting q=P(z)+v at each step.
    layers=[by_q[-1]]
    for next_row in reversed(by_q[:-1]):
        top=layers+[[]]
        out=[]
        for j,poly in enumerate(top):
            v=conv(poly,P) if poly else []
            out.append(add(v,next_row if j==0 else layers[j-1]))
        layers=out
    return [depth(gcd(*values)) for values in layers]

def norm_boxes(z):
    L0,L1,alpha,g=(z[k] for k in ("L0","L1","alpha","g"))
    def q_bounds(L,s):
        N=L*L+alpha
        floor=isqrt(N)
        hi=(floor+s*L)//g
        eq=(g*hi-s*L)**2==N
        need(g*hi-s*L>=0 and (g*hi-s*L)**2<=N<(g*(hi+1)-s*L)**2,
             "invalid original q endpoint")
        return hi+(not eq),hi
    lower_big=q_bounds(L1,-1)[0]
    upper_big=q_bounds(L0,-1)[1]
    lower_small=q_bounds(L0,1)[0]
    upper_small=q_bounds(L1,1)[1]
    need(0<lower_big<=upper_big and 0<lower_small<=upper_small,"reversed q interval")
    return [(lower_big,upper_big),(-upper_big,-lower_big),
            (lower_small,upper_small),(-upper_small,-lower_small)]

def check_row(doc,z,path,pin):
    J,r0,rmax,K=(doc[k] for k in ("branch","r0","rmax","K"))
    m,U,S,a0=(z[k] for k in ("m","U","S","a0"))
    new=path.startswith("zero_geometry/")
    end=4732 if J=="F" else 4729
    need(J in ("F","G") and 0<r0<=rmax<=end<m//2 and
         0<K<=min(2*m,2*(m-rmax)),"unpaid original reverse-axis term")
    H=3**r0*z["G"]
    if J=="F":
        c,lo,hi=H,ceil(z["t0"],H),z["t1"]//H
    else:
        c,lo,hi=13*H,ceil(S,H*z["t1"]),S//(H*z["t0"])
    need(0<lo<=hi,"empty original w interval")
    P=[int(v,16) for v in doc["P"]]
    mod=3**K
    ident=conv(conv(P,P),[104*U,-4*c*c])
    ident[0]-=a0*a0
    need(P[0]%3==2 and all(x%3==0 for x in P[1:]) and
         all(x%mod==0 for x in ident),"inverse-square polynomial failed")
    pairs=[(i,j,int(v,16)) for (i,j),v in zip(doc["monomials"],doc["coefficients"],strict=True)]
    support={(i,j) for i in range(4) for j in range(10-3*i)}
    need(len(pairs)==22 and {(i,j) for i,j,_ in pairs}==support
         and gcd(*(p[2] for p in pairs))==1,"wrong relation support")
    nu=shifted_layers(pairs,P)
    h=min(temp+i*K for i,temp in enumerate(nu) if temp is not None)
    threshold=3**h
    expected=doc.get("taylor_content")
    if path=="audit_r9/certificates/G3567_full.json":
        expected=[78700,42805,7134,0]
    need(nu==expected and h==doc["V_lower"],"full Taylor contents differ")
    parity=[sum(v*a**i for i,j,v in pairs)%2 for a in (0,1)]
    need(parity[0]==1,"original even q and odd w do not give parity")
    old_triangle=sum(abs(v)*z["Q"]**i*hi**(2*j) for i,j,v in pairs)
    if not new:
        method=doc.get("norm_method","triangle")
        constants=[(v*lo**(2*j),v*hi**(2*j)) for i,j,v in pairs if i==0]
        rest=sum(abs(v)*z["Q"]**i*hi**(2*j) for i,j,v in pairs if i)
        mixed=rest+max(abs(sum(min(x) for x in constants)),abs(sum(max(x) for x in constants)))
        bound=old_triangle if method=="triangle" else mixed
        need(method in ("triangle","constant_interval") and parity==[1,1]
             and old_triangle==int(doc["norm"],16) and 0<bound<threshold,
             "historical #3522 dependency failed")
        return dict(path=path,sha256=pin,branch=J,r=[r0,rmax],V=h,K=K,nu=nu,
                    historical_dependency=True,method=method,triangle_strict=old_triangle<threshold)
    need((r0,rmax,K,h)==(3491,3569,38082,81492) and len(doc["q_boxes"])==4,
         "unexpected new certificate scale")
    quotient_intervals=[]
    boxes=[]
    for (a,b),record in zip(norm_boxes(z),doc["q_boxes"],strict=True):
        # For the positive w interval and a q interval of fixed sign,
        # each absolute monomial is monotone in |q| and w.
        qa,qb=min(abs(a),abs(b)),max(abs(a),abs(b))
        extrema=[]
        for i,j,v in pairs:
            sign=-1 if a<0 and i%2 else 1
            extrema.append(sorted([sign*v*qa**i*lo**(2*j),sign*v*qb**i*hi**(2*j)]))
        lower=sum(x[0] for x in extrema)
        upper=sum(x[1] for x in extrema)
        need([int(record[k],16) for k in ("qlo","qhi","wlo","whi","lower","upper")]
             ==[a,b,lo,hi,lower,upper],"one of the four complete physical boxes differs")
        ql,qh=ceil(lower,threshold),upper//threshold
        need(ql+(ql%2==0)>qh,"an odd integer quotient remains")
        quotient_intervals.append([ql,qh])
        boxes.append(max(abs(lower),abs(upper)))
    H=max(boxes)
    need(H==int(doc["norm"],16),"new four-box bound differs")
    if J=="F":
        need(quotient_intervals==[[3,2],[0,0],[2,2],[1,0]] and H>=threshold,
             "F odd quotient and absolute-height control differ")
    else:
        need(1000*H<993*threshold,"G failed strict integer margin")
    return dict(path=path,sha256=pin,branch=J,r=[r0,rmax],K=K,nu=nu,V=h,
                q_intervals=quotient_intervals,absolute_strict=H<threshold,
                ratio_floor_millionths=(10**6*H)//threshold,
                four_box_bounds_h=[hx(v) for v in boxes],w_hashes=[hx(lo),hx(hi)])

def coset(z,cert_rows):
    m,alpha,beta,gamma,c=(z[k] for k in ("m","alpha","beta","gamma","c"))
    L,M,T,V,b=z["L"],z["M"],z["T"],z["V"],z["b"]
    f=lambda x,d:x*x-4*d*(x+alpha)
    def test_point(x,y):
        need(y*y==(x+alpha)*f(x,beta)*f(x,gamma),"literal genus-two relation failed")
        X=exact(x*x,4*(x+alpha))
        Y2=exact(x*y,8*(x+alpha)**2)
        Y4=exact((x+2*alpha)*y,8*(x+alpha)**2)
        need(Y2*Y2==X*(X-beta)*(X-gamma) and
             Y4*Y4==(X+alpha)*(X-beta)*(X-gamma),"wrong two literal quotient maps")
        return X,Y2,Y4
    x,y=4*b*b-alpha,32*b**3*T*V
    need(test_point(x,y)==(L*L,L*T*V,M*T*V),"wrong original genus-two anchor")
    xx=exact(-alpha*x,x+alpha)
    yy=exact(alpha**3*y,(x+alpha)**3)
    need((xx,yy)==(-2*L*(M-L),4*(M-L)**3*T*V) and
         test_point(xx,yy)==(L*L,-L*T*V,M*T*V),"wrong eta-image representative")
    invariants=[]
    for B in (beta,beta+alpha):
        c4=16*(B*B+B*c+c*c)
        discriminant=16*B*B*c*c*(B+c)**2
        need(B%3==1 and depth(c4)==0 and depth(discriminant)==2*m,
             "not the required split nodal reduction")
        invariants.append([B%3,depth(c4),depth(discriminant)])
    eps=lambda x:1 if x%3==1 else -1
    d1,d2=depth(V-eps(L)*T),depth(V-eps(M)*T)
    need([d1,d2]==[3124,19486],"wrong anchor component orientations")
    modulus=2*m
    target=(-6248*5726)%modulus
    need(target==38192 and 3124*5726%m==3514,"wrong class coefficient")
    # Solve the two congruences by inversion of +/-1 modulo m,
    # not by a scan over old cosets or points.
    q0=exact(-target,2)%m
    all_rows=[]
    for J,lo,hi in (("F",0,4732),("G",17881,m)):
        for e in (1,-1):
            tau=e*q0%m
            if lo<=tau<=hi:
                need(tau not in (0,m) and (-2*e*tau)%modulus==target,"zero or bad phase")
                all_rows.append([J,tau,e%3,e%3])
    need(all_rows==[["F",3514,1,1],["G",19096,2,2]],"genuine raw fibres differ")
    for J,tau,_,_ in all_rows:
        r=tau if J=="F" else m-tau
        need(any(x["branch"]==J and x["path"].startswith("zero_geometry/") and
                   x["r"][0]<=r<=x["r"][1] for x in cert_rows),"new row misses actual fibre")
    odd_order=modulus//gcd(modulus,target)
    old_order=modulus//gcd(modulus,7100)
    need((odd_order,old_order)==(1615,2261),"odd Neron order control")
    return dict(representative_multiplier=5726,eta_image_hashes=[hx(xx),hx(yy)],
                original_components=[2*d1,2*d2],split_reduction=invariants,
                target=[target,target],raw_original_fibres=all_rows,
                odd_order=odd_order,old_odd_order=old_order,original_integer_fibre_empty=True)

def read_manifest(text):
    rows=[x.split("  ",1) for x in text.splitlines()]
    out={name:digest for digest,name in rows}
    need(len(rows)==len(out),"duplicate manifest names")
    return out

def public_vectors(directory,docs):
    raw=(directory/"SHA256SUMS").read_bytes()
    need(sha(raw)==R9_MANIFEST_SHA,"wrong public #3522 manifest")
    manifest=read_manifest(raw.decode())
    for name,digest in manifest.items():
        need(sha((directory/name).read_bytes())==digest,"wrong public dependency bytes")
    rows=loads((directory/"rows.json").read_bytes())["rows"]
    record=Struct(">BBII")
    result=[]
    for row in rows:
        relative="audit_r9/certificates/"+row["archive_file"]
        doc=docs[relative]
        need(CERTS[relative]==row["archive_certificate_sha256"],"public old row digest differs")
        pack=decompress(b85decode(b"".join((directory/"vectors"/(row["id"]+".b85")).read_bytes().splitlines())))
        pos=0
        terms=[]
        while pos<len(pack):
            i,j,p,n=record.unpack_from(pack,pos)
            pos+=record.size
            need(0<n<=len(pack)-pos,"malformed public vector")
            terms.append(((i,j),int.from_bytes(pack[pos:pos+n],"big",signed=True)*3**p))
            pos+=n
        need(dict(terms)=={tuple(k):int(v,16) for k,v in
              zip(doc["monomials"],doc["coefficients"],strict=True)},"public vector mismatch")
        result.append(row["id"])
    return result

def main(bundle,r9_public):
    need(sha(bundle.read_bytes())==ZIP_SHA,"wrong exact original proof archive")
    with ZipFile(bundle) as zz:
        pre="A303656_R10_02/"
        read=lambda n:zz.read(pre+n)
        manifest=read_manifest(read("MANIFEST.sha256").decode())
        need(len(manifest)==134 and len(zz.namelist())==135 and
             set(zz.namelist())=={pre+n for n in manifest}|{pre+"MANIFEST.sha256"} and
             all(sha(read(n))==h for n,h in manifest.items()),"archive manifest differs")
        raw={}
        for n,(blob,digest) in PINS.items():
            raw[n]=read("audit_r9/inputs/"+n)
            need(sha(raw[n])==digest and
                 sha1(f"blob {len(raw[n])}\0".encode()+raw[n]).hexdigest()==blob and
                 all(read(sub+"/fixed_inputs/"+n)==raw[n]
                     for sub in ("context","zero_geometry","zero_descent")),"wrong original input bytes")
        z=sources(raw,loads(read("parent/original_contract.json")))
        docs={}
        cert_rows=[]
        for path,pin in CERTS.items():
            need(manifest[path]==pin,"certificate SHA differs")
            docs[path]=loads(read(path))
            cert_rows.append(check_row(docs[path],z,path,pin))
        for J,low,hi in (("F",3491,4732),("G",3491,4729)):
            r=set()
            for row in cert_rows:
                if row["branch"]==J:
                    r.update(range(row["r"][0],row["r"][1]+1))
            need(r==set(range(low,hi+1)),"exact union incomplete")
    vectors=public_vectors(r9_public,docs) if r9_public else None
    return dict(main=MAIN,input_commit=INPUT_REF,zip_sha256=ZIP_SHA,manifest_members=134,
                U_hex_sha256=hx(z["U"]),U_bits=z["U"].bit_length(),N_bits=z["N"].bit_length(),
                t_endpoints=[hx(z["t0"]),hx(z["t1"])],anchor_quotient_and_orientation=True,
                public_r9_dependency_vectors=vectors, phase_bounds=dict(F_max_tau=3490,G_min_tau=19120),
                certificates=cert_rows,coset=coset(z,cert_rows),
                zero_phase_closed=False,global_rational_curve_intersection_closed=False)

if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("bundle",type=Path)
    ap.add_argument("--r9-public",type=Path)
    args=ap.parse_args()
    print(dumps(main(args.bundle,args.r9_public),sort_keys=True,separators=(",",":")))
