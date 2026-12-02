"""Replay the positive-cover direct bound with the signed comparison pinned."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from sys import argv,path
import re

PIN="cfa6a027e02530ca808e95db0104928b2ebef79c6f3c9e36c3245acb607febc7"


def audit(workspace):
    root=workspace/"a303656-joint-signed-rows"
    manifest=(root/"SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()==PIN
    for line in manifest.decode().splitlines():
        digest,name=line.split("  ")
        assert sha256((root/name).read_bytes()).hexdigest()==digest,name
    path.insert(0,str(root))
    from verify_joint_rows import audit as previous
    previous(workspace)
    text=(root/"ROOT_REPLAY.txt").read_text()
    match=re.search(r"Joint positive boundary coefficients \[[^,]+, ([^\]]+)\] "
                    r"\[[^,]+, ([^\]]+)\]",text)
    a,b=tuple(F(x) for x in match.groups())
    assert "The strict finite comparison alone now clears the entire q=12 block." in text
    return a,b


def main():
    assert __debug__
    workspace=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parents[1]
    a,b=audit(workspace)
    from adaptive_input import interval
    from early_ledger import Ledger,first_geometry,near_linear
    from joint_rows import signed_prefix
    from positive_cover import harmonic_charge,marked_profile,native_checks,order_dominance
    from signed_tail import TYPES
    from verify_joint_rows import raw_limit

    obj=Ledger(workspace)
    score=obj.scores[2]
    assert all(x<0 for row in score for x in row)
    profiles={t:marked_profile(t,score) for t in TYPES}
    columns={t:marked_profile(t,score,columns=True) for t in TYPES}
    native_checks(score,profiles)

    original_orders=obj.orders[2]
    assert all(order_dominance(4096,8191,p,original_orders[t][0])
               for family in (profiles,columns) for t,p in family.items())
    cuts={t:v[3] for t,v in obj.plan(4096)[2].items()}
    print("The old limiting and finite order caps dominate both cover profiles throughout q=12.")
    print(f"Carried direct near cut exponents {[cuts[t] for t in TYPES]}.")

    signed_limit=raw_limit(obj)

    def test(B):
        assert 4096<=B<=8191
        before=obj.evaluate(B,direct_typed=True)
        old_terms={}
        for t in TYPES:
            slope,constant=near_linear(t,obj.rows[2][t],B)
            old_terms[t]=constant+slope*(cuts[t]-12)
        old=sum(old_terms.values())
        assert old==before.cost[2]["near"]
        new=tuple(sum(min(old_terms[t],harmonic_charge(B,cuts[t],t,p,obj.rows[2][t][1]))
                      for t,p in family.items()) for family in (columns,profiles))
        norm=60*first_geometry(B,obj.weights,obj.geometry)**2/(1+F(1,2**40))
        direct_old=norm/before.support
        support=tuple(norm/(direct_old-old+near) for near in new)
        room=tuple(before.support_room+old-near for near in new)

        # The pinned signed cost is replayed without any part of the new cover.
        signed=signed_prefix(B,obj,None,signed_limit,joint=False)
        assert sum(signed.values())==before.cost[0]["prefix"]
        carried=(signed["signed raw linear"]+signed["projected raw higher"]
                 +signed["positive equal shifts"]
                 +(1+F(5,B))**2*(a/B+b/B**2+F(1,2**80)))
        margin=before.margin+sum(signed.values())-carried
        return before,new,support,room,margin

    base,charges,support,room,margin=test(4096)
    positive=base.cost[2]
    assert positive["near"]>max(v for k,v in positive.items() if k!="near")
    assert base.support_room<0 and room[0]<0<room[1]
    assert F("0.000001818668111425")<=margin<F("0.000001818668111426")
    assert F("0.000002502641108658")<=room[1]<F("0.000002502641108659")
    for name,value in positive.items():
        print(f"B=4096 original direct {name} {interval(value)}.")
    print("Original direct room at 86.8%",interval(base.support_room))
    print("One-direction joint residue harmonic",interval(charges[0]))
    print("One-direction room at 86.8%",interval(room[0]))
    print("Two-direction positive cover harmonic",interval(charges[1]))
    print("Two-direction room at 86.8%",interval(room[1]))
    print("Direct gain from the two-direction cover",interval(positive["near"]-charges[1]))
    for B in (4096,6144,8191):
        _,_,s,w,m=test(B)
        assert w[1]>0 and m>0
        print(f"B={B}: direct support {interval(s[1])}, room {interval(w[1])}, pinned comparison {interval(m)}.")
    bridge=obj.evaluate(8192,direct_typed=True)
    assert bridge.support>support[1] and bridge.margin>0
    assert F("0.871549351650573942")>support[1]
    print(f"B=8192 inherited bridge: support {interval(bridge.support)}, comparison {interval(bridge.margin)}.")
    print("Both original cuts pass direct support and the strict finite comparison for every real X >= 2^4096.")
    print("The signed, far, repeat, prefix and order charges are carried. All stronger later floors are preserved.")


if __name__=="__main__":
    main()
