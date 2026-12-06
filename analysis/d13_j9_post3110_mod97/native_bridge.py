"""Exact sparse CRT count bridge. The historical geometry and stock engine stay in Python."""
from json import loads
from subprocess import run


def accelerated_sift(engine,binary,control_log,negative_log):
    original = engine["sift"]
    D = engine["D"]
    need = engine["need"]
    canonical,digest = (engine[n] for n in ("canonical","digest"))

    def sift(band,plan,gates,extra,t17,s,E,mods,ar,mixed):
        a,n = (band["live"][k] for k in ("first","count"))
        need(a%17 in t17 and s*a%19 in gates[19],"wrong native fixed gate")
        orders = [7,13]+list(mods)
        allowed = [{u for u in range(p) if s*u%p in gates[p]} for p in (7,13)]
        allowed.extend(extra[p] for p in mods)

        def count(start,length):
            m,X,q,Y = mixed["shift_wheels"](plan,start)
            header = f"{m} {q} {length} {pow(m,-1,q)} {pow(q,-1,m)} {len(X)} {len(Y)} {len(orders)}\n"
            rows = [header]
            for p,keep in zip(orders,allowed):
                mask = "".join("1" if u in keep else "0" for u in range(p))
                rows.append(f"{p} {start%p} {D%p} {mask}\n")
            rows.extend((" ".join(map(str,X))+"\n"," ".join(map(str,Y))+"\n"))
            output = run([str(binary)],input="".join(rows),text=True,check=True,capture_output=True)
            native,raw_hist,ids,neg = loads(output.stdout)
            need(len(native)==len(orders)+1 and native[0]==mixed["count_join"](m,X,q,Y,length)
                 and len(ids)==native[-1] and len(raw_hist)==len(mods),
                 "native join differs from prior exact CRT count")
            two = [native[0]]+native[2:]
            hist = {p:[(i,x) for i,x in enumerate(row) if x] for p,row in zip(mods,raw_hist)}
            for j,p in enumerate(mods):
                need(sum(raw_hist[j])==two[j+1] and
                     sum(raw_hist[j][r] for r in extra[p])==two[j+2],"native exact histogram differs")
            return two,hist,ids,neg

        counts,hist,ids,neg = count(a,n)
        controls=[]
        windows = ((0,min(n,128)),(max(0,n-128),n))
        if ids:
            windows = (windows[0],(max(0,ids[0]-128),min(n,ids[0]+128)),windows[1])
        for lo,hi in windows:
            direct=[i for i in range(lo,hi) if
                    all((a+D*i)%p in keep for p,keep in zip(orders,allowed))
                    and (a+D*i)%17 in t17
                    and all(s*(a+D*i)%p in rs for p,rs in gates.items() if p!=17)]
            need(direct==[i for i in ids if lo<=i<hi],"direct native control differs")
            controls.append(dict(indices=[lo,hi],passing=direct))

        # Replay full counts and surviving IDs on one short genuine subwindow per key.
        if not any(x["E"]==E for x in control_log):
            size=min(n,50_000_000)
            clip=dict(live=dict(first=a,count=size))
            original(clip,plan,gates,extra,t17,s,E,mods,ar,mixed)
            small,small_hist,small_ids,_ = count(a,size)
            need(small==clip["counts"] and small_hist==clip["residue_histograms"] and
                 digest(canonical(small_ids))==clip["index_sha256"],"Python/C++ complete clip differs")
            control_log.append(dict(E=E,r=band["r"],count=size,counts=small,
                                    index_sha256=clip["index_sha256"]))
        if neg is not None and not negative_log:
            u=a+D*neg
            need(0<=neg<n and u%orders[-1]!=0 and u%orders[-1] not in allowed[-1]
                 and all(u%p in keep for p,keep in zip(orders[:-1],allowed[:-1]))
                 and all(s*u%p in rs for p,rs in gates.items() if p!=17)
                 and u%17 in t17,"wrong independently checked first rejection")
            negative_log.append(dict(E=E,r=band["r"],index=neg,u=u))
        band.update(counts=counts,index_sha256=digest(canonical(ids)),
                    direct_controls=controls,residue_histograms=hist)
        return [(i,a+D*i) for i in ids]
    return sift
