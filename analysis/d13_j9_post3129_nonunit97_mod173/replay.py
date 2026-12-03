#!/usr/bin/env python3
"""Exact signed stock continuation at the native nonunit 97 denominator."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path
import sys

HERE=Path(__file__).resolve().parent
LOCAL=HERE.parent/"D13_j9_post3124_stock"
PINS={
    "replay.py":"850a093fe1b959e272405a7972184a42818d9a1a9bdcee33c8b03f11e8888e44",
    "receipt.json":"ae5d2f5dbd222c2a7595348ef465e33584ec1e357b115f787624754c3aabb192",
    "projection_digests.json":"4d47e7e6d1738365a82bece1cb2e49fa5a79cd47691b24459297e3940c5e41c3",
}
HEAD="3ae033376562b42efa9d9826fa65db3a4591904d"
PAIR=((97,1),(97,17))
GATES=[29,53,43,59,67,71,73,97,223]
P=97


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(path,h):
    raw=path.read_bytes()
    need(digest(raw)==h,f"wrong input byte pin: {path}")
    return raw


def replace(source,old,new):
    need(source.count(old)==1,"pinned source splice moved: "+old[:70])
    return source.replace(old,new,1)


def make_native(root,receiver):
    scope_path=root/"scope-replay.py"
    read(scope_path,"811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    scope=run_path(str(scope_path))
    _,F,floor,*_=scope["authenticate"](root)
    read(receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    *native,anchors=run_path(str(receiver))["receiver"](root,scope)
    g,H,N,A,L=native
    U=L+52*A
    E=F*P
    q,r=divmod(N,E)
    need(r==0 and E%P==N%P==0 and E%P**2 and N%P**2 and floor>P,
         "unproved nonunit denominator or residual-unit premise")
    c,h=g*q%P,13*H*E%P
    lo,hi=L%P,U%P
    need((c,h,lo,hi)==(11,0,23,40),"wrong native receiver constants")
    squares={u*u%P for u in range(P)}
    direct={}
    cleared={}
    for u in range(1,P):
        t=(c*pow(u,-1,P)-h*u)%P
        pair=((lo-t*t)%P,(hi-t*t)%P)
        t_num=(c-h*u*u)%P
        clear=((lo*u*u-t_num*t_num)%P,(hi*u*u-t_num*t_num)%P)
        need(tuple(x*u*u%P for x in pair)==clear,"denominator clearing differs")
        direct[u]=pair
        cleared[u]=clear
    allowed={u for u,pair in direct.items() if all(r in squares for r in pair)}
    need(len(allowed)==20 and allowed=={u for u,pair in cleared.items() if all(r in squares for r in pair)}
         and 2 not in allowed,"incorrect native mod-97 table")
    return native,E,floor,anchors,direct,allowed


def signed_bridge(path):
    raw=read(path,"9a0625450697ade1fe708c28ad3192aeda6a4e95ef672f1529c9768b6f129357")
    text=raw.decode()
    text=replace(text,'any(x["E"]==E for x in control_log)',
                 'any(x["E"]==E and x["u_mod32"]==a%32 for x in control_log)')
    text=replace(text,'control_log.append(dict(E=E,r=band["r"],count=size,counts=small,',
                 'control_log.append(dict(E=E,r=band["r"],u_mod32=a%32,count=size,counts=small,')
    ns={"__file__":str(path),"__name__":"signed_census"}
    exec(compile(text,str(path),"exec"),ns)
    return ns


def projections(raw):
    result=loads(raw)
    fields=("source_commit","phase","original_height","original_N_sha256","stride","engine_source_sha256")
    sig={k:result[k] for k in fields}
    seal=digest(raw)
    sig.update(collective_receipt_sha256=seal,input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"])
    return dict(collective_receipt_sha256=seal,projections=[
        dict(key=w["key"],sha256=digest(canonical(dict(sig,window=w)))) for w in result["windows"]])


def main():
    p=ArgumentParser(add_help=False)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--prior-3038",type=Path,required=True)
    p.add_argument("--prior-3129",type=Path,default=LOCAL)
    a,tail=p.parse_known_args()
    sys.argv[1:]=["--inputs",str(a.inputs),"--prior-3038",str(a.prior_3038),*tail]
    local=a.prior_3129
    raw={name:read(local/name,h) for name,h in PINS.items()}
    seal=loads(raw["receipt.json"])
    closed=run_path(str(local/"replay.py"))
    need(canonical(closed["projections"](raw["receipt.json"]))==raw["projection_digests.json"] and
         seal["source_commit"]==closed["HEAD"] and seal["open_after"]==6 and
         seal["policy"]["translated_unit_gates"]==GATES,"wrong public six-key premise")
    native,E,floor,anchors,direct,allowed=make_native(a.inputs,a.prior_3038/"replay.py")
    audit=[]

    def extend(keep,prior,reducer):
        need(not audit and canonical(prior)==canonical(seal["ledger_fold"]),"detached #3129 ledger")
        final,delta=reducer(keep,seal,dict(before=8,after=6,retire=[[289,1],[769,1]]))
        retired=prior["retired"]+delta["retired"]
        spent=prior["cumulative_stock_tests"]+delta["prior_stock_tests"]
        need(tuple(tuple(w["key"]) for w in final[:2])==PAIR and
             delta["old_keys_sha256"]==prior["new_keys_sha256"] and len(retired)==len(set(retired))==32,
             "wrong original ordered frontier")
        step=dict(id="3129",commit=HEAD,predecessor=closed["HEAD"],receipt_sha256=PINS["receipt.json"],
                  transition=delta,cumulative_retires=len(retired),cumulative_stock_tests=spent)
        fold=dict(before=prior["before"],after=len(final),retired=retired,cumulative_retires=len(retired),
                  cumulative_stock_tests=spent,steps=prior["steps"]+[step],
                  old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=delta["new_keys_sha256"])
        audit.append((step,fold))
        return final

    def add97(sift):
        def wrap(band,plan,gates,extra,t17,s,E2,mods,ar,mixed):
            want=[p for p in GATES if p!=P]
            need(s==P and E2==E and mods==want,"nonunit route left its exact keys")
            need(P not in extra or extra[P]==allowed,"inconsistent nonunit table")
            extra[P]=allowed
            return sift(band,plan,gates,extra,t17,s,E2,GATES,ar,mixed)
        return wrap

    def depth_control(result,actual):
        need(actual==native and result["residual_floor"]==floor and result["receiver_tags"]==anchors,
             "independently authenticated native inputs differ")
        g,H,N,A,L=actual
        q,r=divmod(N,E)
        squares={u*u%17 for u in range(17)}
        want=[]
        for u in range(1,17):
            t=(g*q*pow(u,-1,17)-13*H*E*u)%17
            if all((C-t*t)%17 in squares for C in (L,L+52*A)):
                want.append(u)
        need(r==0 and E%17 and all(w["depth17"]==0 and w["allowed17"]==want
                                     for w in result["windows"]),"wrong signed mod-17 strata")
        result["policy"]["translated_unit_gates"]=GATES.copy()
        result["policy"]["nonunit_gates"]=[97]
        return dict(depth=0,allowed17=want)

    def bind(result):
        need(len(audit)==1 and result["initially_open"]==6 and
             result["source_commit"]==result["policy"]["source_commit"]==HEAD,
             "receipt left the authorized six-key scope")
        controls=result["native_census"]["python_controls"]
        need(len(controls)==2 and {E*x["u_mod32"]%32 for x in controls}=={1,17},
             "missing independent signed control")
        if "stock_tests" in result:
            need(result["stock_tests"]==result["gate_budget"]["candidates"]<=30000,
                 "stock test cap exceeded")
        w=result["windows"][0]
        b=w["live_bands"][0]
        stride=result["stride"]
        first=b["live"]["first"]
        i=(2-first)*pow(stride,-1,P)%P
        u=first+stride*i
        e=E*u
        el,eu=result["original_height"]
        sq={x*x%P for x in range(P)}
        need(u%P==2 and i<b["live"]["count"] and el<=e<=eu and
             (e%32,e%3**19)==tuple(w["e_phase"]) and any(x not in sq for x in direct[2]),
             "invalid signed nonunit control")
        # A unit-table transport is undefined for the actual denominator. A
        # literal cutoff u=2 from its old e-table would incorrectly pass.
        old_unit_t=(-32*2)%P
        old_unit_pair=tuple((C-old_unit_t*old_unit_t)%P for C in (23,40))
        need(all(x in sq for x in old_unit_pair),"missing false transfer control")
        result["ledger_3129"],result["ledger_fold"]=audit[0]
        result["policy"]["nonunit_gates"]=[97]
        result["nonunit97"]=dict(E=E,v97_E=1,v97_N=1,trace_constants=[11,0,23,40],
                                 allowed_u=sorted(allowed),
                                 negative=dict(key=w["key"],r=b["r"],index=i,u=u,e=e,
                                               exact_radicals=direct[2],wrong_unit_radicals=old_unit_pair,
                                               N_mod_e=native[2]%e))
        return result

    def adapt(source):
        source=replace(source,'result["initially_open"]==8 and','result["initially_open"]==6 and')
        source=replace(source,'initial_open=8,max_keys=2,','initial_open=6,max_keys=2,')
        source=replace(source,'source_commit=HEAD,initial_open=8,','source_commit=HEAD,initial_open=6,')
        source=replace(source,'source_commit=PUBLISHED,initial_open=8,','source_commit=PUBLISHED,initial_open=6,')
        source=replace(source,'translated_unit_gates=gates+[p,223])','translated_unit_gates=gates+[223])')
        source=replace(source,'        return wrapped\n','        return add97(wrapped)\n')
        source=replace(source,'key=(E,band["r"])','key=(E,band["live"]["first"])')
        source=replace(source,'old=candidates.pop((E,band["r"]))','old=candidates.pop((E,start))')
        source=replace(source,'    first=source.index("    need(len(audits)==1 and result")',
                       '    source=replace(source,"bridge = run_path(str(pathbridge))",'
                       '"bridge = signed_bridge(pathbridge)")\n'
                       '    first=source.index("    need(len(audits)==1 and result")')
        source=replace(source,'"PUBLISHED":HEAD3124}','"PUBLISHED":HEAD3124,"signed_bridge":signed_bridge}')
        left=source.index('        extra_cover=old73["cover_control"]')
        right=source.index('        source=paths["3048"]',left)
        source=source[:left]+'        depth_control=depth_zero(result,native)\n'+source[right:]
        source=replace(source,'depth_two_control=depth_control','mod17_control=depth_control')
        return source

    source=raw["replay.py"].decode()
    source=replace(source, "\nPAIR = ((289,1),(769,1))\n","\nPAIR = ((97,1),(97,17))\n")
    source=replace(source, 'tuple(tuple(w["key"]) for w in final[:2])==PAIR',
                    'tuple(tuple(w["key"]) for w in final[:2])==((289,1),(769,1))')
    source=replace(source, '        return final\n\n    def bind',
                    '        return extend3129(final,fold,reducer)\n\n    def bind')
    source=replace(source, 'result["source_commit"]==result["policy"]["source_commit"]==HEAD',
                    'result["source_commit"]==result["policy"]["source_commit"]==HEAD3129')
    source=replace(source, '             and result["initially_open"]==8 and tuple',
                    '             and result["initially_open"]==6 and tuple')
    source=replace(source, '    source=replace(source,\'PAIR = ((769,17),(289,17))\',\'PAIR = ((289,1),(769,1))\')',
                    '    source=replace(source,\'PAIR = ((769,17),(289,17))\',\'PAIR = ((97,1),(97,17))\')')
    source=replace(source, '    ns={"__file__":str(prior/"replay.py"),',
                    '    source=adapt(source)\n    ns={"__file__":str(prior/"replay.py"),')
    source=replace(source, '"HEAD3124":HEAD,"project3124":projections}',
                    '"HEAD3124":HEAD3129,"project3124":project3129,"add97":add97,"depth_zero":depth_zero,"signed_bridge":signed_bridge}')
    source=replace(source, '        return result\n\n    source=raw',
                    '        return bind3129(result)\n\n    source=raw')
    ns={"__file__":str(local/"replay.py"),"__name__":"pinned_3129_replay",
        "adapt":adapt,"extend3129":extend,"add97":add97,"depth_zero":depth_control,
        "bind3129":bind,"HEAD3129":HEAD,"project3129":projections,"signed_bridge":signed_bridge}
    exec(compile(source,str(local/"replay.py"),"exec"),ns)
    ns["main"]()


if __name__=="__main__":
    main()
