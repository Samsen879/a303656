"""Single streaming receipt fold over nineteen immutable original (1,17) slices."""
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

HERE=Path(__file__).resolve()
assert sha256(HERE.with_name("sign17.py").read_bytes()).hexdigest()==(
    "918d85ad53cc2ac5fb9c0b77933c95bffa73366aaae10522b91f0ea0843fb056")
P=run_path(str(HERE.with_name("sign17.py")))
canonical,decode,sha=(P[key] for key in ("canonical","decode","sha"))
START=15704
SEAM="15ff7038e795010eb6ec7237ab26f1b1842c599064dea2c7207cc16507f98b15"
AUDIT="9c80e2debfaa64c2d63d396d932ecc2d35b3b9849c144c178e1fa65b998b03eb"
PINS={
 "prior":("54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76",
          "5b85406a983edb7b9f10d803687e193524f2019e91d297daf872ca5aeef24f95"),
 "second":("c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9",
           "6ff04fde950745938cd6612b8390a05f84964df3da513a703901a0ca105d6cb2"),
 "third":("dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316",
          "06882cbe34eabca0f1462ad70fda1637eef91b24ec071d63e19611dfbdc8f75b"),
 "fourth":("af2a059f8081094fe9f4c6e418f00639287e5f469d49193a844495b71c9449cc",
           "3b7779dd41fb37e4698ba9f25fd64dccedfd009dc780b256f08b8e0cc79c735c"),
 "fifth":("e697665f32bc81d7a4db773e9552aac9dc22d658085c62dae411f926f180cb30",
          "41db70276ea96f601642e8aa1a1671db3bd7507e968b7b3e52c1e445448b044c"),
 "sixth":("fa3743964308af4f35e3ff38af36f7800c268a3161eb3089986b36a420c5f058",
          "080c93dc2853e57da9cfd950497dc1e094fc4d8c530d90f0854ce98c159f8b8f"),
 "seventh":("4148341e794f12c1bfd028adffd80f0fe2a2026876ec5926448c2fca9177398f",
          "fb79c1517fdccb453499b76e35097038229b4a7e71c7e91f73960a23b663d2bf"),
 "eighth":("de593480b7168d7fc179b4cc0e6abc1e7115646011a16d563e9b293d16cd6722",
          "2ef5faeeea52b73f742a30b5b973ae5b140509b30669941d9df1e5578a591ef7"),
 "ninth":("88ee6e10eddeb1d4054294925c22db2e869823b1617017217df72ae366021a90",
          "18c8de53dfd444e5c9d8a50e10080fea2cd4b04945f65d75346a2459080ddf90"),
 "tenth":("9c22f0f29c679e0a0be06fd14c26894b19c7e91cdbcc37cbf4b9a477189bd065",
          "968f9cfb109f0e14f1292e11be6ef5d119a8271901d4b90f36fb3fd81e842e3c"),
 "eleventh":("895c9d9949dd7b936b04d035aec32e956edcfd14145212d193cf0b633b0f9394",
             "bdc0e4d3520d38231cca2f9cd9c51b83b04d9fc20341f65f128a5bb2d8c67749"),
 "twelfth":("1f520e828e69682c87fafa22809e04ba28cda6f34a06e529cf1e8d149c559553",
            "9d7c1573d88537857a95a64094a47da44a26d1f33d710ee06e5777807237965e"),
 "thirteenth":("1d14c83f5a7bd1154278105889a4bf685c7a6cadfbfc00d614b9c218df3dd1db",
               "5516a369d2c5b73afc19adb9320729524ed95e3b832aaae7f02fc2f49aa7a528"),
 "fourteenth":("a492158b649612a8fcd10ce2c97bba1af65755e2b1aa63c62082d1361a05a671",
                "e6cae1054d0d736b8395c0bd38c40e9b6fe6cc9b9f844e666a674930dce085c8"),
 "fifteenth":("4a20ba2f9850dd4c1a1d52c886ade59f8cdaa0c6bcc8c7540e787946a10a5221",
               "77344505581ea03108f0715712d28f5eb99ef675fffc478f4295057b0ed1efe3"),
 "sixteenth":("806d4099f1015760f662c7bcc710e1cb111483b13eef417e99d00b7b6f9610f4",
               "c0df3e46031d93dead2687aa107a858141db6e3e6d242c33730f6307efe73bbf"),
}
THIRD,CERT=PINS["sixteenth"]
ADJACENT="d36ba3534b7194a9811a12580c926861b1b684019e2749c5d9946f3cbab0df34"
SLICES={
 "prior":(("evidence",0,960),),
 "second":(("evidence/main",960,1000),("evidence/main",1000,1040),("evidence/main",1040,2336)),
 "third":(("evidence/tail",2336,2400),("evidence/next",2400,3440)),
 "fourth":(("evidence",3440,4800),),
 "fifth":(("evidence",4800,5360),),
 "sixth":(("evidence",5360,6392),),
 "seventh":(("evidence",6392,7320),),
 "eighth":(("evidence",7320,8240),),
 "ninth":(("evidence",8240,9232),),
 "tenth":(("evidence",9232,10144),),
 "eleventh":(("evidence",10144,10984),),
 "twelfth":(("evidence",10984,11888),),
 "thirteenth":(("evidence",11888,12872),),
 "fourteenth":(("evidence",12872,13720),),
 "fifteenth":(("evidence",13720,14720),),
 "sixteenth":(("evidence",14720,15704),),
}


def digest(source):
    h=sha256()
    while data:=source.read(1<<16):
        h.update(data)
    return h.hexdigest()


def file_sha(path):
    with path.open("rb") as source:
        return digest(source)


def member(folder,i):
    return f"{folder}/clips/whole-1-17-{i:05d}.json"


def anchor(raw,q,name):
    return {k:q[k] for k in ("clip","index","u","e")} | dict(member=name,receipt_file_sha256=sha(raw))


def cold_helpers(z):
    source=z.read("audit_sign17.py")
    assert sha(source)==AUDIT
    scope={"__name__":"trusted_original_sign_audit",
           "__file__":str(HERE.with_name("audit_sign17.py"))}
    exec(compile(source,"<pinned original signed audit>", "exec"),scope)
    return scope


def prefix(route,base,block):
    row=base["whole_windows"][0]
    assert (route["route"],route["physical"],route["native"],route["prefix_visits"])==(
        base["route"],row["physical"],row["native"],row["visits"][0])
    assert sha(format(block,"x").encode())==route["stock31_sha256"]
    tags=dict(route["tags"])
    assert tags and len(tags)==len(route["tags"]) and all(0<=x<323 and v==32 for x,v in tags.items())
    all_gates=dict(route["gate_data"])
    assert len(all_gates)==len(route["gate_data"])
    assert all(rs==sorted(set(rs)) and all(0<=r<p for r in rs) for p,rs in all_gates.items())
    assert set(row["order"]) | {7,11,13,17,19} <= all_gates.keys()
    gates={p:set(all_gates[p]) for p in (7,11,13,17,19)}
    a,b,n=row["native"]
    word=P["WORD"]
    starts=[x for x in range(word) if x%323 in tags and all((a+b*x)%p in rs for p,rs in gates.items())]
    assert len(starts)==route["starts"]==2304 and sha(canonical(starts))==route["starts_sha256"]
    assert sum(1+(n-1-x)//word for x in starts)==route["prefix_visits"]
    return starts


def report_for(label,total,count,pieces,sources,manifests,fold_hash,route,cert):
    measurements=cert["stage"]["metrics"]
    measured=measurements["batch_us"]
    last=pieces[-1]
    lo,hi=last["range"]
    assert hi==count and len(measured)*(P["BATCH"])==hi-lo==measurements["verified"]
    assert measurements["max_batch_us"]==max(measured) and measurements["stop"]=="finished"
    assert cert["stage"]["packed_reference_clips"]==[lo,hi-1]
    assert cert["stage"]["end_control"]["receipt_sha256"]==last["last"]["receipt_file_sha256"]
    ah,ch=PINS[label]
    return dict(archive_sha256=ah,certificate_sha256=ch,range=[0,count],terminal=total,
                sources=dict(sources),manifests_sha256=dict(manifests),authenticated_plans=list(pieces),
                ordered_receipts_sha256=fold_hash.hexdigest(),seam_index_sha256=SEAM,
                stock31_sha256=route["stock31_sha256"],method="sequential ZIP and receipt fold",
                measured=dict(batches=len(measured),max_batch_us=max(measured),
                              timings_sha256=sha(canonical(measured)),clip_range=[lo,hi]))


def check(a):
    assert file_sha(a.sample)==P["SAMPLE"]
    assert file_sha(HERE.with_name("native_compare.py"))==P["COMPARE"]
    with ZipFile(a.sample) as sample:
        sample_plan=sample.read("evidence/plan.json")
    canonical_base=P["build_plan"](a.rank.read_bytes(),sample_plan,a.ledger.read_bytes())
    row=canonical_base["whole_windows"][0]
    assert P["named_bounds"](row,16000)["positions"]==213650946234
    word=P["WORD"]
    stride=canonical_base["route"]["exponent_stride"]
    ledger=decode(a.ledger.read_bytes())["after"]
    fold_hash=sha256()
    pieces=[]
    manifests={}
    sources={}
    product=1
    count=total=0
    packed=[]
    previous=None
    for label,slices in SLICES.items():
        path=getattr(a,label)
        ah,ch=PINS[label]
        assert file_sha(path)==ah
        with ZipFile(path) as z:
            cert_raw=z.read("range_certificate.json")
            assert sha(cert_raw)==ch
            cert=decode(cert_raw)
            manifest=z.read("SHA256SUMS")
            manifests[label]=sha(manifest)
            pairs=[x.split("  ",1) for x in manifest.decode().splitlines()]
            sums={name:pin for pin,name in pairs}
            assert len(sums)==len(pairs) and sorted(z.namelist())==sorted([*sums,"SHA256SUMS"])
            required={member(folder,i) for folder,lo,hi in slices for i in range(lo,hi)}
            aliases={member("evidence_probe/main",i):member("evidence/main",i)
                     for i in range(960,1000)} if label=="second" else {}
            receipt_names={n for n in sums if n.rsplit("/",1)[-1].startswith("whole-")}
            assert receipt_names==required|aliases.keys()
            assert all(sums[src]==sums[dst] for src,dst in aliases.items())
            for name,pin in sums.items():
                if name not in required:
                    with z.open(name) as asset:
                        assert digest(asset)==pin
            for name,path in (("rank.json",a.rank),("sampled_harness.zip",a.sample),
                              ("baseline_ledger.json",a.ledger)):
                if name in sums:
                    assert sums[name]==file_sha(path)
            if label=="prior":
                assert sha(z.read("sign17.py"))==file_sha(HERE.with_name("sign17.py"))
                helper=cold_helpers(z)
                stock,route=(decode(z.read(f"evidence/{k}.json")) for k in ("stocks","signed_route"))
                block=helper["verify_stock"](stock,canonical_base["stock_blocks"])[31]
                starts=prefix(route,canonical_base,block)
            elif label in ("fourth","fifth","sixth","seventh","eighth","ninth","tenth","eleventh","twelfth","thirteenth","fourteenth","fifteenth","sixteenth"):
                assert [decode(z.read(f"evidence/{k}.json")) for k in ("stocks","signed_route")]==[stock,route]
            if label=="fifth":
                raw_seam=z.read("seam_index.json")
                assert sha(raw_seam)==SEAM
            sources[label]=dict(archive_sha256=ah,certificate_sha256=ch)
            archive_terms,archive_product=0,1
            archive_fold=sha256()
            for folder,lo,hi in slices:
                assert lo==count<hi
                raw_plan=z.read(f"{folder}/plan.json")
                covered_plan=decode(raw_plan)
                ph=sha(raw_plan)
                for k in ("whole_windows","stock_blocks","route","anchors","literal_control","phase","rank_sha256","engine_source_sha256"):
                    assert covered_plan[k]==canonical_base[k]
                if count==0:
                    assert covered_plan==canonical_base
                plan_span=[a for a,b in covered_plan["clip_ranges"] if a<=lo and hi<=b]
                assert len(plan_span)==1
                terms=0
                commitment=sha256()
                for i in range(lo,hi):
                    name=member(folder,i)
                    raw=z.read(name)
                    rn=sha(raw)
                    assert rn==sums[name]
                    box=decode(raw)
                    q=box["receipt"]
                    assert box["sha256"]==sha(canonical(q))
                    t,v=helper["verify_receipt"](row,covered_plan,ph,block,q,i)
                    l,u=q["index"]
                    visits=words=0
                    for s in starts:
                        j=l+(s-l)%word
                        if j<=u:
                            hits=1+(u-j)//word
                            visits+=hits
                            words+=(hits+255)//256
                    assert (visits,words)==(q["visits"][0],q["visits"][3])
                    if previous:
                        assert previous["index"][1]+1==l and previous["e"][1]+stride==q["e"][0]
                    previous=q
                    if q["packed_reference"]:
                        packed.append(i)
                    terms+=t
                    archive_product=archive_product*v%block
                    token=bytes.fromhex(rn)
                    commitment.update(token)
                    archive_fold.update(token)
                    fold_hash.update(token)
                    if i==lo:
                        first=anchor(raw,q,name)
                pieces.append(dict(archive=label,range=[lo,hi],plan_sha256=ph,terminal=terms,
                                   receipts_sha256=commitment.hexdigest(),first=first,last=anchor(raw,q,name)))
                archive_terms+=terms
                count=hi
            total+=archive_terms
            product=product*archive_product%block
            assert (cert["key"],cert["phase"],cert["sealed_ranges"],cert["verified_clips"],
                    cert["verified_terminal"],cert["packed_reference_clips"],cert["last_included"],
                    cert["covered_product"],cert["covered_product_gcd"],cert["per_mask_products"])==(
                        [1,17],10,[[0,count]],count,total,packed,P["named_bounds"](row,count-1),
                        format(product,"x"),format(gcd(product,block),"x"),[[32,total,format(product,"x")]])
            assert (cert["whole_status"],cert["whole_gcd"],cert["whole_clips"],cert["whole_excluded"],
                    cert["whole_missing_ranges"],cert["route"],cert["j10_ledger"],cert["omitted_control_clip"])==(
                        "open",None,16001,False,[[count,16001]],canonical_base["route"],ledger,None)
            if label in ("prior","second","fourth","fifth","sixth","seventh","eighth","ninth","tenth","eleventh","twelfth","thirteenth","fourteenth","fifteenth","sixteenth"):
                stage={"prior":cert,"second":cert.get("main"),"fourth":cert.get("stage"),"fifth":cert.get("stage"),"sixth":cert.get("stage"),"seventh":cert.get("stage"),"eighth":cert.get("stage"),"ninth":cert.get("stage"),"tenth":cert.get("stage"),"eleventh":cert.get("stage"),"twelfth":cert.get("stage"),"thirteenth":cert.get("stage"),"fourteenth":cert.get("stage"),"fifteenth":cert.get("stage"),"sixteenth":cert.get("stage")}[label]
                assert archive_fold.hexdigest()==stage["receipts_sha256"]
                assert archive_terms==stage["verified_terminal"]
                if label in ("fourth","fifth","sixth","seventh","eighth","ninth","tenth","eleventh","twelfth","thirteenth","fourteenth","fifteenth","sixteenth"):
                    assert stage["covered_product"]==format(archive_product,"x")
            if label=="fifth":
                indexed=decode(raw_seam)
                compare_sources={key:src for key,src in sources.items() if key!="fifth"}
                compare_sources["current"]={"certificate_sha256":PINS["fifth"][1]}
                assert indexed==dict(key=[1,17],range=[0,5360],stock31_sha256=route["stock31_sha256"],
                    exponent_stride=stride,sources=compare_sources,
                    segments=[p|{"archive":"current" if p["archive"]=="fifth" else p["archive"]} for p in pieces])
                earlier=report_for(label,total,count,pieces,sources,manifests,fold_hash,route,cert)
            if label in ("sixth","seventh","eighth","ninth","tenth","eleventh","twelfth","thirteenth","fourteenth","fifteenth","sixteenth"):
                assert cert["archive_authentication"]==earlier
                assert decode(z.read("evidence/archive_authentication.json"))==earlier
                earlier=report_for(label,total,count,pieces,sources,manifests,fold_hash,route,cert)
        # The ZIP closes here. Only its summaries survive to the following archive.
    assert (count,total,ph)==(START,2746077588,ADJACENT)
    report=earlier
    return cert,covered_plan,stock,route,report
