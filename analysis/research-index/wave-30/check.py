"""Check frozen Wave 30 inputs, evidence edge types and the light replay."""
from hashlib import sha1,sha256
from pathlib import Path
import json
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parent


def require(ok,message):
    if not ok:
        raise SystemExit(message)


def raw(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(raw(path))


def graph_check(graph):
    nodes={x['pr']:x['head'] for x in graph['pr_nodes']}
    require(len(nodes)==len(graph['pr_nodes']) and
            all(re.fullmatch('[0-9a-f]{40}',h) for h in nodes.values()),'fixed PR nodes')
    local=load('receipts/local-git.json')
    compare=load('receipts/github-compare.json')
    direct={(p,x['head']) for n,x in local['objects'].items() for p in x['direct_parents']}
    direct.update((p,h) for h,x in local['additional_commits'].items() for p in x['direct_parents'])
    ancestry={(r['base'],r['head']) for r in compare if r['base']==r['merge_base'] and r['base']!=r['head']}
    for edge in graph['edges']:
        s,t,kind=(edge[k] for k in ('source','target','type'))
        if kind=='git_parent':
            require((s,t) in direct,edge)
        elif kind=='git_ancestor':
            require((s,t) in ancestry,edge)
        else:
            require(kind in ('mathematical','fixed_input','shared_data','comparison') and s in nodes and t in nodes,edge)
    for r in compare:
        require(nodes[r['head_pr']]==r['head'],r)
        if r['base_pr'] is None:
            continue
        require(nodes[r['base_pr']]==r['base'],r)
        require(r['status']=='diverged' and r['merge_base'] not in (r['base'],r['head']),r)
        require((r['base'],r['head']) not in direct|ancestry and (r['head'],r['base']) not in direct|ancestry,r)
    for r in local['pair_checks']:
        require(r['base_is_ancestor']==(r['base']==r['merge_base']) and
                r['head_is_ancestor']==(r['head']==r['merge_base']),r)
    return len(nodes),len(graph['edges'])


def main():
    manifest=load('manifest.json')
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}
    require(actual=={*manifest['sha256'],'manifest.json'},'bundle coverage')
    for path,expected in manifest['sha256'].items():
        require(sha256(raw(path)).hexdigest()==expected,path)
    for row in load('sources.json'):
        data=raw(row['file'])
        require(sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==row['blob'],row['file'])
    for row in load('receipts/snapshot-map.json'):
        require(sha256(raw(row['file'])).hexdigest()==row['sha256'],row['file'])
    require(sha256(raw('sources/1049/k50_979_pinned.py')).hexdigest()==
            '4c97e34f8507470e51d4851e471d414dd5ed0307e58105ece6cf78b91ae0b606','pinned #979 input')
    nodes,edges=graph_check(load('dependencies.json'))
    receipt=load('receipts/cross.json')
    require(receipt['exit_code']==0 and receipt['wall_seconds']>0,'cross execution')
    for kind in ('stdout','stderr'):
        require(sha256(raw('receipts/cross.'+kind)).hexdigest()==receipt[kind+'_sha256'],kind)
    got=subprocess.check_output([sys.executable,'-I','-S','-B',str(ROOT/'cross_check.py')])
    require(got==raw('receipts/cross.stdout'),'exact cross-check stdout')
    fresh=json.loads(got)
    progress=load('progress.json')
    pri={c['pr']:c for c in progress['priority']}
    require(sorted(c['pr'] for c in progress['original_765_to_774'])==list(range(765,775)),'ten historical scopes')
    require(pri[367]['numerators']==fresh['transfer'][0] and
            pri[356]['physical']==fresh['transfer'][1] and
            pri[693]['parents']==fresh['fixed_seed']['parents'],'priority numbers')
    require(pri[1040]['p14_total']==fresh['gram']['k9_p14'] and
            pri[1049]['p14_subtotal']==fresh['gram']['k5_key_0_p14_subtotal'] and
            pri[1051]['addresses']==fresh['rank7']['total_addresses'],'current best scoped numbers')
    print(f'PASS: {nodes} pinned PR heads, {edges} typed edges and exact cross-chain replay')


if __name__=='__main__':
    main()
