"""Root-only independent Hensel replay of supplied finite residue tuples.
The input inventory may be partial. This script certifies only its frozen list.
"""
from pathlib import Path
from itertools import product
import json,time,hashlib,sys
from ramified import residual,rref,solve,k
ij=list(product(range(4),range(1,9)))

def plain(y,m):return residual(y,m,twist=1)
def linear_system(J):
 n=len(J[0]);h=len(J);R,piv=rref([row+[int(i==j) for j in range(h)] for i,row in enumerate(J)],n)
 def lin(rhs):
  bb=[sum(row[n+j]*rhs[j] for j in range(h))%11 for row in R]
  if any(bb[len(piv):]):return None
  ans=[0]*n
  for i,j in enumerate(piv):ans[j]=bb[i]
  return ans
 _,ker=solve(J,[0]*h)
 return lin,ker,[row[n:] for row in R[len(piv):]]

def jac(y,norm):
 f=plain(y,121);cols=[]
 for i,j in ij:
  z=[row[:] for row in y];z[i][j]+=11;g=plain(z,121)
  cols.append([((u-v)//11)%11 for u,v in zip(g,f)])
 J=[list(x) for x in zip(*cols)];J.append([int(pos==norm) for pos in ij])
 return J

paths=sys.argv[1:] or ['gram_audit/census_comparison/cpp_canonical.json','gram_audit/census_comparison/flint_canonical.json']
output_path='seed_lifting/final_finite_hensel_batch_results.json' if len(sys.argv)>1 else 'seed_lifting/finite_hensel_batch_results.json'
unique={}
for path in paths:
 for entry in json.loads(Path(path).read_text()):unique[json.dumps(entry,separators=(',',':'))]=entry
entries=[unique[s] for s in sorted(unique)]
records=[];hist={};start=time.perf_counter()
for idx,(rows,matrix) in enumerate(entries):
 rootid=hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()
 norm=next(((i,j) for i,j in ij if rows[i][j]%11),None)
 if norm is None:continue
 y=[r[:] for r in rows]
 for i in range(4):y[i][0]=k[i]
 f,abcd=residual(y,11,twist=1,full=True);assert not any(f)
 assert [list(q) for q in abcd[:3]]==matrix
 J=jac(y,norm);lin,ker,left=linear_system(J);f=plain(y,121);rhs=[-x//11 for x in f]+[0];base=lin(rhs)
 record={'index':idx,'root_sha256':rootid,'roots':rows,'normalization_slot':norm,'kernel_dim':len(ker),'root_degree':max(j for i,j in ij if rows[i][j]),'status':None}
 if base is None:
  ell=next(w for w in left if sum(c*v for c,v in zip(w,rhs))%11)
  record.update(status='NO_LIFT_121',left=ell,left_value=sum(c*v for c,v in zip(ell,rhs))%11)
 elif len(ker)>3:
  record.update(status='LIFT_121_LARGE_KERNEL',base=base,kernel=ker)
 else:
  count=0;survive=[];cert=[]
  for cs in product(range(11),repeat=len(ker)):
   inc=[(base[h]+sum(c*v[h] for c,v in zip(cs,ker)))%11 for h in range(32)]
   z=[row[:] for row in y]
   for (i,j),c in zip(ij,inc):z[i][j]+=11*c
   f=plain(z,1331);assert not any(x%121 for x in f)
   rhs=[-x//121 for x in f]+[0];v=lin(rhs);count+=1
   if v is not None:survive.append({'free':cs,'y121':z,'next_increment':v})
   else:
    l=next(j for j,w in enumerate(left) if sum(c*v for c,v in zip(w,rhs))%11)
    cert.append([list(cs),l,sum(c*v for c,v in zip(left[l],rhs))%11])
  record.update(status='NO_LIFT_1331' if not survive else 'LIFT_1331',mod121_count=count,mod1331_survivors=survive,left_basis=left,all_inconsistencies=cert)
 hist[record['status']]=hist.get(record['status'],0)+1;records.append(record)
 print(idx,'degree',record['root_degree'],'kernel',len(ker),record['status'],flush=True)
 Path(output_path).write_text(json.dumps({'input_paths':paths,'frozen_entries':len(entries),'processed':len(records),'histogram':hist,'records':records},indent=2))
print('FROZEN INPUT',len(entries),'SUMMARY',hist,'seconds',time.perf_counter()-start,flush=True)
