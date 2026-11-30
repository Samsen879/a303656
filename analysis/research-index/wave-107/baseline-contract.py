from functools import cache
from pathlib import Path
from runpy import run_path
import builtins
import sys

counts=[0,0,0,0]
floor_cache={}

def audit_profiles(out,cuts,more,oldrow,details,G):
    valid=G["np"].flatnonzero(out>=0)
    for r in valid:
        k=details[int(oldrow[r])][0]
        assert 1095<=k<=1575
        if k not in floor_cache:
            m=G["F"](k,1575)/G["d0"]
            floor_cache[k]=G["up_score"](G["envelope"](m,G["K5"]/m))
        bound=floor_cache[k]
        assert int(out[r])>=bound
        assert int(out[r])-int(cuts[r])-int(more[r])>=bound
    counts[0]+=len(valid)
    counts[1]+=1

def audit_quad(k,score,G):
    assert k in floor_cache and score>=floor_cache[k]
    counts[2]+=1

def audit_winner(best,j,kscores,np):
    minimum=int(np.maximum.reduce([kscores[i] for i in j]).min())
    assert minimum==int(best.min()) and minimum>=1095
    counts[3]+=1

def compile_hook(src,name,mode,*args,**kwargs):
    if name=="quad216":
        tail='exec(compile(src,"screen1440","exec"),{})'
        addon=r'''
from __main__ import audit_profiles,audit_quad,audit_winner
edit("    pick_quad(i,inv,old,T,back,oldrow,out,details,cuts,more,lat)",
     "    audit_profiles(out,cuts,more,oldrow,details,globals())\n"
     "    pick_quad(i,inv,old,T,back,oldrow,out,details,cuts,more,lat)")
edit("        quad_rows[i].append((u,rv,dec))",
     "        audit_quad(k,s4,globals())\n        quad_rows[i].append((u,rv,dec))")
edit("        assert best.min()>=1095",
     "        assert best.min()>=1095\n        audit_winner(best,j,kscores,np)")
exec(compile(src,"screen1440","exec"),{
    "audit_profiles":audit_profiles,"audit_quad":audit_quad,"audit_winner":audit_winner})
'''
        assert src.count(tail)==1
        src=src.replace(tail,addon)
    return builtins.compile(src,name,mode,*args,**kwargs)

if __name__=="__main__":
    path=sys.argv[1]
    sys.argv=sys.argv[1:]
    run_path(path,init_globals={"compile":compile_hook})
    assert counts[1:]==[36,156,114]
    print("All valid fallback/marker floors and selector lists",counts,"distinct k",len(floor_cache),
          "range",min(floor_cache),max(floor_cache))
