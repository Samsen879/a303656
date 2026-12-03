#!/usr/bin/env python3
"""Sound sharing of original A303656 pointwise residual certificates."""
from argparse import ArgumentParser
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from types import ModuleType

HERE = Path(__file__).resolve().parent
SCHEMA = "A303656-R8-05-DAG-v1"
FLAT = "A303656-R8-05-v1"
PIN = "fe72e8e6ca10aa3322e5e5975ab145f2c4a05c2e65268a2ac6b312e3cb3c6c4e"

def load_kernel():
    path = HERE/"certificate_verifier.py"
    raw = path.read_bytes()
    if sha256(raw).hexdigest()!=PIN:
        raise ValueError("Wrong #3449 pointwise kernel")
    mod = ModuleType("certificate_verifier")
    mod.__file__ = str(path)
    exec(compile(raw,str(path),"exec"),mod.__dict__)
    return mod

K = load_kernel()
Rejected = K.Rejected

def require(condition,message):
    if not condition:
        raise Rejected(message)

def fields(x,expected,message):
    require(isinstance(x,dict) and x.keys()==set(expected),message)

def natural(x):
    return K.natural(x,"DAG integer")

def object_pairs(pairs):
    result = {}
    for key,value in pairs:
        require(key not in result,"Duplicate JSON key")
        result[key] = value
    return result

def invalid_constant(_):
    raise Rejected("Noninteger JSON constant")

def read(path):
    return json.loads(path.read_bytes(),object_pairs_hook=object_pairs,parse_constant=invalid_constant)

@dataclass(frozen=True)
class Fact:
    m: int
    kind: str
    args: tuple
    period: int = 0
    parent: int = -1

    def row(self,c,d):
        if self.kind=="INERT_ODD":
            p,e = self.args
            return dict(c=c,d=d,kind=self.kind,p=str(p),e=e)
        if self.kind=="ODD_PART_3":
            return dict(c=c,d=d,kind=self.kind,v2=self.args[0])
        raise Rejected("Expected an obstruction fact")

def read_nodes(raw,pv):
    require(isinstance(raw,list) and raw,"Empty or malformed DAG")
    nodes = []
    for node in raw:
        require(isinstance(node,dict),"Malformed DAG node")
        kind,m = node.get("kind"),natural(node.get("m"))
        if kind=="SUM2":
            fields(node,("kind","m","a","b"),"Wrong SUM2 fields")
            a,b = natural(node["a"]),natural(node["b"])
            require(a*a+b*b==m,"Wrong square witnesses")
            fact = Fact(m,kind,(a,b))
        elif kind in ("INERT_ODD","ODD_PART_3"):
            if kind=="INERT_ODD":
                fields(node,("kind","m","p","e"),"Wrong inert leaf fields")
                args = natural(node["p"]),natural(node["e"])
            else:
                fields(node,("kind","m","v2"),"Wrong odd-part leaf fields")
                args = (natural(node["v2"]),)
            # The real residual of label (0,0) at height m+2 is m.
            fact = Fact(m,kind,args)
            K.check_row(m+2,fact.row(0,0),pv)
            period = args[0]**(args[1]+1) if kind=="INERT_ODD" else 2**(args[0]+2)
            fact = Fact(m,kind,args,period)
        elif kind=="CONGRUENT_NO":
            fields(node,("kind","m","from"),"Wrong transport fields")
            parent = natural(node["from"])
            require(parent<len(nodes),"A transport must refer to an earlier node")
            prior = nodes[parent]
            require(m>0 and prior.period>0,"Transport requires a positive failure residual")
            require((m-prior.m)%prior.period==0,"Transport misses the certified period")
            fact = Fact(m,prior.kind,prior.args,prior.period,parent)
        else:
            raise Rejected("Unknown DAG node kind")
        nodes.append(fact)
    return nodes

def label(x):
    require(isinstance(x,list) and len(x)==2,"Malformed original exponent pair")
    return natural(x[0]),natural(x[1])

def goal_key(x):
    require(isinstance(x,dict),"Malformed goal")
    claim,n = x.get("claim"),natural(x.get("n"))
    require(n>1,"Original problem requires n > 1")
    if claim=="ORIGINAL_COUNTEREXAMPLE":
        fields(x,("claim","n"),"Wrong complete goal fields")
        return claim,n,()
    if claim=="REPRESENTATION":
        fields(x,("claim","n","label"),"Wrong representation goal fields")
        return claim,n,(label(x["label"]),)
    if claim=="RESTRICTED_NO":
        fields(x,("claim","n","declared_labels"),"Wrong restricted goal fields")
        raw = x["declared_labels"]
        require(isinstance(raw,list) and raw,"Empty or malformed restricted scope")
        labels = [label(x) for x in raw]
        require(len(set(labels))==len(labels),"Duplicate declared label")
        return claim,n,tuple(sorted(labels))
    raise Rejected("Unknown claim")

def prime_slice(rows,proofs):
    pending = [natural(row["p"]) for row in rows if row["kind"]=="INERT_ODD"]
    slice_ = {}
    while pending:
        p = pending.pop()
        key = str(p)
        if p==2 or key in slice_:
            continue
        slice_[key] = proofs[key]
        pending.extend(natural(q) for q,_ in proofs[key]["factors"])
    return slice_

def root_fact(root,nodes,proofs,used,menu_cache,materialize):
    fields(root,("goal","bindings"),"Malformed root")
    claim,n,scope = goal_key(root["goal"])
    if n not in menu_cache:
        menu_cache[n] = {(c,d):shift for c,d,shift in K.original_menu(n)}
    menu = menu_cache[n]
    needed = set(menu) if claim=="ORIGINAL_COUNTEREXAMPLE" else set(scope)
    require(needed<=menu.keys(),"Goal contains an inactive label")
    bindings = root["bindings"]
    require(isinstance(bindings,list),"Malformed bindings")
    seen,rows = set(),[]
    flat = dict(schema=FLAT,claim=claim,n=str(n)) if materialize else None
    for entry in bindings:
        require(isinstance(entry,list) and len(entry)==3,"Malformed binding")
        c,d = label(entry[:2])
        i = natural(entry[2])
        require((c,d) in needed and (c,d) not in seen,"Wrong or duplicate original label")
        require(i<len(nodes),"Unknown proof index")
        v = nodes[i]
        require(v.m==n-menu[(c,d)],"Node residual does not match original context")
        seen.add((c,d))
        used.add(i)
        if claim=="REPRESENTATION":
            require(v.kind=="SUM2","Wrong proof polarity")
            if materialize:
                a,b = v.args
                flat.update(c=c,d=d,a=str(a),b=str(b))
        else:
            require(v.m>0 and v.period>0,"Zero or a representation cannot fail")
            if materialize:
                rows.append(v.row(c,d))
    require(seen==needed,"Incomplete original label coverage")
    if materialize and claim!="REPRESENTATION":
        flat.update(rows=rows,prime_proofs=prime_slice(rows,proofs))
        if claim=="RESTRICTED_NO":
            flat["declared_labels"]=[list(x) for x in scope]
    return flat

def analyze(cert,expected_goals=None,*,audit_v1=False,expand=False):
    fields(cert,("schema","prime_proofs","nodes","roots"),"Malformed DAG envelope")
    require(cert["schema"]==SCHEMA,"Wrong DAG schema")
    proofs = cert["prime_proofs"]
    pv = K.LucasVerifier(proofs)
    nodes = read_nodes(cert["nodes"],pv)
    roots = cert["roots"]
    require(isinstance(roots,list) and roots,"Empty or malformed roots")
    used,menus = set(),{}
    flattened = []
    keys = []
    for root in roots:
        flat = root_fact(root,nodes,proofs,used,menus,audit_v1 or expand)
        if flat is not None:
            flattened.append(flat)
        keys.append(goal_key(root["goal"]))
    if expected_goals is not None:
        require(isinstance(expected_goals,list),"Malformed external goal list")
        require(keys==[goal_key(x) for x in expected_goals],"External goal identity mismatch")
    # Every declared node must contribute to some goal, directly or via transport.
    for i in range(len(nodes)-1,-1,-1):
        if i in used and nodes[i].parent>=0:
            used.add(nodes[i].parent)
    require(len(used)==len(nodes),"Unreachable DAG node")
    require(set(proofs)==pv.used,"Unused or noncanonical prime proof")
    if audit_v1:
        for flat in flattened:
            K.verify(flat)
    return dict(verdict="ACCEPTED_DAG",roots=len(roots),nodes=len(nodes),
                bindings=sum(len(x["bindings"]) for x in roots),
                transports=sum(x.parent>=0 for x in nodes),
                lucas_nodes=len(pv.used),
                claims=[dict(claim=x[0],n=str(x[1]),labels=len(x[2])
                             if x[0]!="ORIGINAL_COUNTEREXAMPLE" else len(menus[x[1]]))
                        for x in keys]),flattened

def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("certificate",type=Path)
    p.add_argument("--goals",type=Path,help="expected exact ordered goal statements")
    p.add_argument("--audit-v1",action="store_true",help="verify the expanded v1 claims")
    args = p.parse_args()
    try:
        result,_ = analyze(read(args.certificate),read(args.goals) if args.goals else None,
                           audit_v1=args.audit_v1)
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        print(json.dumps(dict(verdict="REJECTED",reason=str(exc)),sort_keys=True))
        return 1
    print(json.dumps(result,sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
