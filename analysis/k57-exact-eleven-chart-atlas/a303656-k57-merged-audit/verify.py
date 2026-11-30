from pathlib import Path
from hashlib import sha256
import argparse,json,sys
base=Path(__file__).resolve().parent
parent=base.parent
pcli=argparse.ArgumentParser(add_help=False)
pcli.add_argument('--export-holes',type=Path)
opts,rest=pcli.parse_known_args()
sys.argv=[sys.argv[0],*rest]
f=parent/'a303656-ordinary-transport/verify.py'
assert sha256(f.read_bytes()).hexdigest()=='60531b716921d03fab73f0dbf7e14a970123bd8fce7ad5c0993dd05f275e8c84'
assert sha256((parent/'a303656-zero-transport/motion.py').read_bytes()).hexdigest()=='e3a07d3ee1603576a7196caacc02d42c21417307793031026e575545aa7598e0'
manifest=parent/'a303656-second-ordinary/frozen-1257/SHA256SUMS'
assert sha256(manifest.read_bytes()).hexdigest()=='62ce5406cdc213a9ad78229c3d61051fada914afc21ef84d31f9f4b472e56f63'
s=f.read_text()
s=s.replace('default=list(range(2,11))','default=list(range(11))').replace('set(range(2,11))','set(range(11))')
oldhash="8dda8c48ce0285034b9b4cd8dc185bb88d1d678088063caac01f132910491b1f"
newhash="9a41037421b03952dfbe00be0f20c6e4b0b00691939c2caa3ff82d743ab909fd"
patch="\ns=s.replace("+repr(oldhash)+","+repr(newhash)+")"
shim="code=code.replace('s0=s','s0=s'+"+repr(patch)+")\n"
s=s.replace('if args.atlas_only:',shim+'if args.atlas_only:')
s=s.replace('local=[]','local=[]\nfull=set()\nholes={}\nactual16=[]')
a=s.index('        return\n    outside=')
s=s[:a]+s[a:].replace('        return\n    outside=','    outside=',1)
s=s.replace('    if outside:\n        pivot=outside[0]','    if not (x or y):\n        image=displacement(cols)\n    elif outside:\n        pivot=outside[0]',1)
a=s.index('    check=ordinary_coefficients(v,x,y)')
b=s.index('\ndef ordinary_coefficients',a)
s=s[:a]+'''    ambient={physical(base,i,j) for i,j in product(range(p*p),range(p))}
    assert len(ambient)==1331 and reached<=ambient
    local.append((q,ab,(x,y),ambient,reached))
    if sum(1 for z in local if bool(any(z[2]))==bool(x or y))==1:
        print("RAW16",s,q,xy,v,physical(v),sha256(repr(node).encode()).hexdigest(),flush=True)
'''+s[b:]
a=s.index('    assert len(local)==20')
b=s.index('\ndef atlas',a)
s=s[:a]+'''    assert len(local)==21 and len({(q,ab) for q,ab,*_ in local})==21
    assert { (q,ab) for q,ab,*_ in local}=={(q,ab) for q,ab,*_ in top16}
    nums=[t[-1] for t in top16]
    assert Counter(nums)=={p**16:20,p**17:1}
    assert all(not any(L) if not any(factors(*ab)) else any(L) for _,ab,_,c,L,n in top16)
    zero=[a for a in local if not any(a[2])]
    assert len(zero)==1
    zh=zero[0][3]-zero[0][4]
    ok=set().union(*(r[4] for r in local if any(r[2])))
    ou=set().union(*(r[3] for r in local if any(r[2])))
    oh=ou-ok
    assert len(ou)==13310 and not(ou&zero[0][3])
    assert len(zh)==(90 if s==6 else 0) and len(oh)==(22 if s==6 else 0)
    reached=ok|zero[0][4]
    boxes=ou|zero[0][3]
    assert len(boxes)==14641 and not full&boxes and not cover&reached
    full.update(boxes)
    cover.update(reached)
    for name,drop in [('zero',zh),('ordinary',oh)]:
        holes[s,name]=drop
        if drop:
            print("HOLES",s,name,len(drop),min(drop),max(drop),sha256(repr(sorted(drop)).encode()).hexdigest(),
                  "other_actual",len(drop&reached),flush=True)
    ledger.append((s,len(ok),len(zero[0][4]),sha256(repr(sorted(reached)).encode()).hexdigest()))
    actual16.append(sum(nums)*p**23)
    print("CHART",ledger[-1],"ROOTS16",actual16[-1],r.digest(top16),flush=True)
    local.clear()
'''+s[b:]
s=s.replace('    print("UNION",len(cover),sha256(repr(sorted(cover)).encode()).hexdigest(),sorted(ledger),flush=True)',
'''    missing=full-cover
    assert missing==set().union(*holes.values())
    if 6 in args.charts:
        payload={label: sorted(holes[6,label]) for label in ("zero","ordinary")}
        assert sha256(repr(sorted(missing)).encode()).hexdigest()=="bb7a8da6be490f481cce2a35a993d751506edd61577394788094b8af35766cf9"
        encoded=json.dumps(payload,sort_keys=True,indent=2)+"\\n"
        if opts.export_holes:
            opts.export_holes.write_text(encoded)
        else:
            assert encoded==(base/"holes.json").read_text()
    if len(ledger)==11:
        assert sha256(repr(sorted(ledger)).encode()).hexdigest()=="6283496c9de161ab6a094d32bd8aef8ee0bc49345c27ba2e9f9a913a4592a520"
        assert len(full)==161051 and len(cover)==160939 and len(missing)==112
        assert sum(actual16)==341*p**39
    print("UNION",len(cover),sha256(repr(sorted(cover)).encode()).hexdigest(),len(missing),
          sha256(repr(sorted(missing)).encode()).hexdigest(),sum(actual16),sorted(ledger),flush=True)''')
sys.argv=[str(f),*sys.argv[1:]]
exec(compile(s,str(f),'exec'),{'__file__':str(f),'opts':opts,'base':base,'json':json})

