#!/usr/bin/env python3
"""Authenticate all three smaller-factor exclusions for the one signed window."""
from argparse import ArgumentParser
from hashlib import file_digest
from json import loads
from math import gcd
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import executable
from types import SimpleNamespace

from certificate import fold
from checkpoint import authenticate, canonical, digest, emit, need

FLOOR="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
BLOCK30="0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6"
BLOCK31="70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7"
BOUNDS="3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec"
B30_ARITHMETIC="7d05a375a1f4e9b33ad17b55c4d5660774b38eb4f3506fc4f0127028cf6837b6"


def pinned(path,sha):
    raw=path.read_bytes()
    need(digest(raw)==sha,f"wrong dependency {path.name}")
    return raw


def call(root,command, *, isolated=True):
    flags="-IB" if isolated else "-B"
    result=run([executable,flags,*command],cwd=root,capture_output=True)
    need(result.returncode==0,result.stderr.decode())
    return result.stdout


def scope(root,receipt):
    args=SimpleNamespace(prior=root/"D13_j9_factor33_six",
        round24=root/"D13_j9_factor33_round24",next32=root/"D13_j9_factor33_next32",
        after3001=root/"D13_j9_factor33_after3001",last=root/"D13_j9_factor33_from_0b741ed9",
        clipped=root/"D13_j9_factor33_from_6b6df01")
    old,state=authenticate(args)
    modulus,domain = state[3:5]
    b33=fold(old,state,[receipt])
    need(b33["whole_branch_gcd"]==1 and b33["remaining_addresses"]==0
         and all(row["gaps"]==[] for row in b33["lanes"].values()),"incomplete block 33")
    need(fold(old,state,[])["whole_branch_gcd"] is None,"missing last tile did not revoke closure")

    ancestor=args.prior/"ancestor"
    b30=loads(pinned(ancestor/"closed30.json",BLOCK30))
    b31=loads(pinned(ancestor/"closed31.json",BLOCK31))
    bounds=loads(pinned(ancestor/"bounds.json",BOUNDS))
    arith=loads(pinned(ancestor/"arithmetic.json","92a27a16c98a890324fc1fb7537c0d8356c547b98771676234fa2436f32fffb0"))
    need(domain["closed_smaller_factor_blocks"]==[30,31] and b30["remaining_smaller_factor_blocks"]==[33]
         and b31["other_smaller_factor_blocks"]==[30,33] and bounds["closed31_sha256"]==BLOCK31
         and arith["projection_sha256"]==b30_scope(root)["projection_sha256"],"wrong branch chain")

    # The signed endpoint verifier cold-folds block 31 before shrinking 30 and 33.
    source=root/"D13_j9_factor30_first/first.py"
    pinned(source,"2fdbee7b91a2ab896fcdb7d577c0acb80714826a98bdde1ea7a53dcbb92e631b")
    pinned(root/"D13_j9_factor_close/close.py","332ddcf97e1d2dd6f51217ea248957fe67ab821301b2351c109a4e49f932aad3")
    need((root/"D13_j9_factor_close/fold.json").read_bytes()==canonical(b31),"wrong old block-31 fold")
    projection=root/"D13_fixed_U_qp3_cross_phase_compression.zip"
    stock=root/"D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip"
    switches=["--close-zip","D13_j9_factor_close_source.zip","--close-dir","D13_j9_factor_close",
              "--six","D13_j9_factor_six_source.zip","--six-dir","D13_j9_factor_six",
              "--previous","D13_j9_factor_tiles_source.zip","--prev-dir","D13_j9_factor_tiles",
              "--calibration","D13_j9_factor_calibration_source.zip","--cal-dir","D13_j9_factor_calibration",
              "--predecessor","D13_j9_factor_min_source.zip","--prior","D13_j9_factor_min",
              "--projection",str(projection),"--stock-seal",str(stock)]
    need(call(root,[str(source),"bounds",*switches])==canonical(bounds),
         "signed interval and block-31 replay differ")

    source=root/"D13_j9_factor30_close/close.py"
    pinned(source,"fdc10e1581934eecfacdd1c12b5b9b2abad71346e5e5a41804ffbf889c2b8620")
    paths=sorted(source.parent.glob("tile-[0-9][0-9].json"))
    need(len(paths)==24 and call(root,[str(source),"fold","--receipts",*map(str,paths)],isolated=False)==canonical(b30),
         "block-30 dependency replay differs")

    # Rebuild the original phase and its order/exact-gate allocations with
    # the archived residual-prime floor as an authenticated proved premise.
    with (root/"D13_fixed_U_mixed_q_order_caps.zip").open("rb") as file:
        need(file_digest(file,"sha256").hexdigest()==FLOOR,"wrong residual-prime floor proof")
    alloc_source=root/"D13_j9_factor_min/factor_min.py"
    pinned(alloc_source,"1107c9ab2e6ecf0367e385df9640fc6ec4483c9272f2d92e1e41fdd6365bf12c")
    pinned(alloc_source.with_name("native_window.py"),"a9f119ed5441603d602bd3068de4d7ba80a4a6eb3dcaf1c3a9692ec76e144dce")
    alloc=SimpleNamespace(**run_path(str(alloc_source)))
    window,lane_plan,stocks=alloc.prepared(SimpleNamespace(projection=projection,stock_seal=stock))
    floor,_,choices=alloc.parameters(window)
    edges=[list(e) for e in lane_plan.edges]
    need((window.j,window.key,window.native)==(9,[1,17],arith["u_native"])
         and domain["u_signed_inclusive"]==[window.a,window.a+(window.n-1)*window.b]
         and domain["u_stride"]==window.b and window.E==arith["F"]==domain["F"]
         and window.physical==tuple(bounds["u_raw_inclusive"])
         and domain["e_inclusive"]==bounds["e_inclusive"]==arith["e_inclusive"],
         "original signed height or denominator differs")
    need(edges==arith["allocation_edges"]==[[30,31],[31,33]] and floor==296728550909
         and window.E*floor**3>bounds["e_inclusive"][1] and sorted(choices)==[30,31,33],
         "original support partition differs")
    target30=b30_scope(root)
    need(int(target30["modulus_hex"],16)==stocks[30] and int(arith["stock31_hex"],16)==stocks[31]
         and int(arith["stock33_hex"],16)==stocks[33]==modulus,"stock block differs")
    need(digest(format(stocks[31],"x").encode())==b31["block31_sha256"]
         and domain["original_N_sha256"]=="fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2",
         "original dividend or block-31 stock differs")
    for key in ("first","step","count"):
        need(target30[key]==bounds["factor_intervals"]["30"][key],"block-30 progression differs")
    need(b30["covered_count"]==target30["count"]==68287915804 and
         b31["covered_count"]==choices[31]["count"]==4016943376,"prior progression length differs")
    for branch in (b30,b31):
        need((branch["phase"],branch["key"])==(9,[1,17]) and branch["gaps"]==[]
             and branch["coverage"]==[[0,branch["covered_count"]]] and branch["whole_branch_gcd"]==1,
             "prior branch still open")
    need(gcd(int(b33["covered_product_hex"],16),modulus)==1,"block-33 product is nonunit")
    return dict(phase=9,key=[1,17],receiver_U_tag=1694572635,allocation_edges=edges,
                original_quotient="e divides N, e=F*x*y and k=N/e",
                original_N_sha256=domain["original_N_sha256"],e_inclusive=domain["e_inclusive"],
                u_native=window.native,denominator=window.E,prime_floor=floor,prime_floor_proof_sha256=FLOOR,
                signed_bounds_sha256=BOUNDS,sources_replayed=["allocation","block31 and tightened signed bounds","block30","block33"],
                blocks={30:dict(covered=b30["covered_count"],gaps=[],whole_gcd=1,fold_sha256=BLOCK30),
                        31:dict(covered=b31["covered_count"],gaps=[],whole_gcd=1,fold_sha256=BLOCK31),
                        33:dict(covered=b33["covered_count"],gaps=[],whole_gcd=1,fold_sha256=digest(canonical(b33)))},
                signed_window_excluded=True)


def b30_scope(root):
    return loads(pinned(root/"D13_j9_factor30_close/ancestor/arithmetic.json",
                         B30_ARITHMETIC))


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--workspace",type=lambda p:Path(p).resolve(),required=True)
    parser.add_argument("--receipt",type=lambda p:Path(p).resolve(),required=True)
    args=parser.parse_args()
    emit(scope(args.workspace,args.receipt))
