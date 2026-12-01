#!/usr/bin/env python3
"""Deterministic integral Bezout SLP on the actual frozen mixed order m=1003.
Only moderate integer seeds are expanded.  T_g remains a Pell carry circuit.
Every circuit quotient is certified by an exact local integer equality.
No factorization, probabilistic primality, or modular fingerprint is used.
"""
from math import gcd
from hashlib import sha256
from pathlib import Path
import argparse, json, time

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)
F=(49284,356,1)
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'

# R=Z[T]/(T^2+356T+49284).
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def sub(x,y):return(x[0]-y[0],x[1]-y[1])
def scale(k,x):return(k*x[0],k*x[1])
def rmul(x,y):
 a,b=x;c,d=y
 return(a*c-49284*b*d,a*d+b*c-356*b*d)
def conj(x):return(x[0]-356*x[1],-x[1])
def dickson(n):
 # Simultaneously D_k,D_(k+1), with a binary addition chain.
 a,b=(2,0),(0,1)
 for bit in bin(n)[2:]:
  ev=sub(rmul(a,a),(2,0));od=sub(rmul(a,b),(0,1))
  a,b=(od,sub(rmul(b,b),(2,0))) if bit=='1' else(ev,od)
 return a

def pmul(x,y):
 a,b=x;c,d=y
 return(a*c+250*b*d,a*d+b*c)
def egcd(a,b):
 old_r,r=a,b;old_s,s=1,0;old_t,t=0,1
 while r:
  q=old_r//r
  old_r,r=r,old_r-q*r;old_s,s=s,old_s-q*s;old_t,t=t,old_t-q*t
 if old_r<0:old_r,old_s,old_t=-old_r,-old_s,-old_t
 return old_r,old_s,old_t

def carry_pell(exponent,M):
 # Node denotes BASE**e = residue + M*Q in Z[sqrt(250)].
 # Q is defined as a division-free integer pair circuit.  For multiplication:
 # Q_new = residue_l*Q_r+residue_r*Q_l+M*Q_l*Q_r+carry.
 nodes=[{'kind':'one','e':0,'r':(1,0)},
        {'kind':'base','e':1,'r':BASE}]
 assert all(0<=v<M for v in BASE)
 acc=0;power=1;n=exponent
 def multiply(i,j):
  value=pmul(nodes[i]['r'],nodes[j]['r'])
  residue=tuple(v%M for v in value)
  carry=tuple((v-r)//M for v,r in zip(value,residue))
  nodes.append({'kind':'multiply','i':i,'j':j,
                'e':nodes[i]['e']+nodes[j]['e'],'r':residue,'carry':carry})
  return len(nodes)-1
 while n:
  if n&1:acc=multiply(acc,power)
  n//=2
  if n:power=multiply(power,power)
 assert nodes[acc]['e']==exponent
 # T_g=2 X_(2g) = r_tau + M*q.  q=2 Q_root.x+tau_carry.
 twice=2*nodes[acc]['r'][0]
 r_tau=twice%M;tau_carry=(twice-r_tau)//M
 return {'nodes':nodes,'root':acc,'exponent':exponent,
         'r_tau':r_tau,'tau_carry':tau_carry}

def construct(m=1003):
 g=gcd(E,S);assert g==600836544 and S//g%m==0 and m%2
 inv=pow(E//g,-1,m);basis=((m,0),(inv,g))
 assert abs(basis[0][0]*basis[1][1]-basis[0][1]*basis[1][0])==g*m
 assert all((a*E-b)%(g*m)==0 for a,b in basis)
 f0=sub(dickson(m),(2,0));M=rmul(f0,conj(f0))[0]
 assert rmul(f0,conj(f0))==(M,0) and M>0
 pell=carry_pell(2*g,M);tau=pell['r_tau']
 # Actual f1=r1-M*q, f2=r2-M*q.  f0=r0 exactly.
 residues=[f0,sub(dickson(inv),(tau,0)),sub(dickson(m+inv),(tau,0))]
 columns=[]
 for row in residues:columns += [row,rmul((0,1),row)]
 # Maintain C=t*M+sum_j weights[j]*column_j as an exact scalar in R.
 C=M;t=1;weights=[0]*6;steps=[]
 for i in range(6):
  for j in range(i):
   d=columns[i][0]*columns[j][1]-columns[i][1]*columns[j][0]
   newC,u,v=egcd(C,d)
   if newC!=C:
    t*=u;weights=[u*w for w in weights]
    weights[i]+=v*columns[j][1];weights[j]-=v*columns[i][1]
    steps.append({'i':i,'j':j,'g_before':C,'g_after':newC,'u':u,'v':v})
    C=newC
 s=[(weights[2*i],weights[2*i+1]) for i in range(3)]
 assert add((t*M,0),add(add(rmul(s[0],residues[0]),rmul(s[1],residues[1])),rmul(s[2],residues[2])))==(C,0)
 c0_const=add(s[0],scale(t,conj(f0)))
 c0_q=rmul(conj(f0),add(s[1],s[2]))
 cert={'format':'H91-integral-Bezout-carry-v1','main':MAIN,
       'E':E,'S':S,'g':g,'m':m,'basis':basis,'M':M,'C':C,
       'f0':f0,'residues':residues,'t':t,'s':s,'gcd_steps':steps,
       'coefficients':{'c0_const':c0_const,'c0_q':c0_q,'c1':s[1],'c2':s[2]},
       'pell_carry':pell}
 return cert

def verify(c):
 assert c['E']==E and c['S']==S and c['main']==MAIN
 m,g,M,C=c['m'],c['g'],c['M'],c['C'];basis=c['basis']
 assert all(type(x) is int for x in (m,g,M,C)) and m==1003 and m>0 and m%2==1 and M>0
 assert g==gcd(E,S) and S//g%m==0
 assert tuple(map(tuple,basis))==((m,0),(pow(E//g,-1,m),g))
 assert abs(basis[0][0]*basis[1][1]-basis[0][1]*basis[1][0])==g*m
 assert all((a*E-b)%(g*m)==0 for a,b in basis)
 f0=tuple(c['f0']);assert rmul(f0,conj(f0))==(M,0)
 p=c['pell_carry'];nodes=p['nodes']
 assert type(nodes) is list and len(nodes)>=2
 assert type(p['root']) is int and 0<=p['root']<len(nodes)
 for node in nodes:
  assert type(node['e']) is int and node['e']>=0
  assert len(node['r'])==2 and all(type(x) is int and 0<=x<M for x in node['r'])
 assert nodes[0]['kind']=='one' and nodes[0]['e']==0 and tuple(nodes[0]['r'])==(1,0)
 assert nodes[1]['kind']=='base' and nodes[1]['e']==1 and tuple(nodes[1]['r'])==BASE
 # This verifies an exact inductive decomposition, including each carry,
 # not merely the root congruence.  The Q circuit is specified by the
 # multiply rule in carry_pell and has integer constants throughout.
 for k,node in enumerate(nodes[2:],2):
  assert node['kind']=='multiply' and type(node['i']) is int and type(node['j']) is int and 0<=node['i']<k and 0<=node['j']<k
  assert len(node['carry'])==2 and all(type(x) is int for x in node['carry'])
  a,b=nodes[node['i']],nodes[node['j']]
  assert node['e']==a['e']+b['e']
  prod=pmul(a['r'],b['r'])
  assert all(0<=x<M for x in node['r'])
  assert prod==tuple(r+M*q for r,q in zip(node['r'],node['carry']))
 root=nodes[p['root']]
 assert root['e']==p['exponent']==2*g
 assert 2*root['r'][0]==p['r_tau']+M*p['tau_carry'] and 0<=p['r_tau']<M
 tau=p['r_tau'];a=basis[1][0]
 expected=[sub(dickson(m),(2,0)),sub(dickson(a),(tau,0)),sub(dickson(m+a),(tau,0))]
 assert list(map(tuple,c['residues']))==expected and f0==expected[0]
 co=c['coefficients'];a0,b0,c1,c2=map(tuple,[co['c0_const'],co['c0_q'],co['c1'],co['c2']])
 # Identity in R[q], q an indeterminate; hence valid at the actual
 # unexpanded integer q=(T_g-r_tau)/M supplied by the carry circuit.
 constant=add(add(rmul(a0,f0),rmul(c1,expected[1])),rmul(c2,expected[2]))
 qterm=sub(rmul(b0,f0),scale(M,add(c1,c2)))
 assert constant==(C,0) and qterm==(0,0)
 # Exact index formula from O5; this specific certificate has the minimal
 # bad scalar, so it excludes ALL primes, rather than just a test panel.
 assert C==2000*(5 if m%5==0 else 1)
 return {'status':'PASS','m':m,'factorization':[17,59],
         'g':g,'basis':basis,'target':C,'H_m':1,'seed_bits':M.bit_length(),
         'pell_carry_nodes':len(nodes),'pell_root_exponent':root['e'],
         'gcd_reductions':len(c['gcd_steps']),
         'coefficient_constant_max_bits':max(abs(x).bit_length() for pair in (a0,b0,c1,c2) for x in pair)}

def encode(x):
 if isinstance(x,int):return {'hex':hex(x)}
 if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [encode(v) for v in x]
 return x

def decode(x):
 if isinstance(x,dict):
  if list(x)==['hex']:return int(x['hex'],16)
  return {k:decode(v) for k,v in x.items()}
 if isinstance(x,list):return [decode(v) for v in x]
 return x

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--output');ap.add_argument('--verify');args=ap.parse_args()
 begin=time.monotonic()
 c=decode(json.loads(Path(args.verify).read_text())) if args.verify else construct()
 result=verify(c)
 if args.output:
  raw=json.dumps(encode(c),sort_keys=True,separators=(',',':')).encode()
  Path(args.output).write_bytes(raw)
  result.update(certificate_sha256=sha256(raw).hexdigest(),certificate_bytes=len(raw))
 result['elapsed_seconds']=time.monotonic()-begin
 print(json.dumps(result,sort_keys=True))
