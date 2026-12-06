#!/usr/bin/env python3
"""Build the spine graph and per-route frontiers from the final ledger.

  python3 build_spine_graph.py ledger.jsonl --out-dir OUT
Writes spine.json, spine.dot, spine.mmd (Mermaid), spine_table.md (topological order), route_frontier.json.
"""
import argparse, collections, json
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L


def topo(nodes, edges):
    indeg = {n: 0 for n in nodes}
    for u in nodes:
        for v in edges.get(u, []):
            if v in indeg:
                indeg[u] += 1
    order, ready = [], sorted(n for n in nodes if indeg[n] == 0)
    rev = collections.defaultdict(list)
    for u in nodes:
        for v in edges.get(u, []):
            if v in indeg:
                rev[v].append(u)
    while ready:
        n = ready.pop(0); order.append(n)
        for u in sorted(rev[n]):
            indeg[u] -= 1
            if indeg[u] == 0:
                ready.append(u)
        ready.sort()
    return order + sorted(set(nodes) - set(order))


def esc(s):
    return s.replace('"', "'").replace('\n', ' ')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger'); ap.add_argument('--out-dir', required=True)
    a = ap.parse_args()
    rows = {r['pr']: r for r in L.load_jsonl(a.ledger)}
    spine = sorted(n for n, r in rows.items() if r['status'] == 'SPINE_CANDIDATE')
    edges = {n: [d for d in rows[n]['depends_on_prs'] if d in rows] for n in spine}
    outside = sorted({d for n in spine for d in edges[n] if d not in spine})
    nodes = []
    for n in spine + outside:
        r = rows[n]
        nodes.append({'pr': n, 'in_spine': n in spine, 'status': r['status'], 'route': r['route'], 'headline': r['headline'],
                      'claim_type': r['claim_type'], 'conditions': r['conditions'], 'key_numbers': r['key_numbers'],
                      'verification': r['verification'], 'verification_refs': r['verification_refs'],
                      'depends_on_prs': r['depends_on_prs'], 'depends_on_external': r['depends_on_external'],
                      'merged': r['merged'], 'head_sha': r['head_sha'], 'url': r['url']})
    json.dump({'spine': spine, 'outside_dependencies': outside, 'nodes': nodes}, open(f'{a.out_dir}/spine.json', 'w'), indent=1)
    color = {'PROVED': 'palegreen', 'CONDITIONAL': 'khaki', 'FINITE': 'lightblue'}
    with open(f'{a.out_dir}/spine.dot', 'w', encoding='utf-8') as f:
        f.write('digraph spine {\n  rankdir=BT; node [shape=box, style=filled, fontsize=10];\n')
        for x in nodes:
            fill = color.get(x['claim_type'], 'white') if x['in_spine'] else 'gray90'
            f.write(f'  p{x["pr"]} [label="#{x["pr"]} {x["claim_type"]}\\n{esc(x["headline"][:60])}", fillcolor={fill}];\n')
        for n in spine:
            for d in edges[n]:
                f.write(f'  p{n} -> p{d};\n')
        f.write('}\n')
    with open(f'{a.out_dir}/spine.mmd', 'w', encoding='utf-8') as f:
        f.write('flowchart BT\n')
        for x in nodes:
            f.write(f'  p{x["pr"]}["#{x["pr"]} {x["claim_type"]}<br/>{esc(x["headline"][:50])}"]\n')
        for n in spine:
            for d in edges[n]:
                f.write(f'  p{n} --> p{d}\n')
    order = topo(spine, edges)
    with open(f'{a.out_dir}/spine_table.md', 'w', encoding='utf-8') as f:
        f.write('| # | PR | route | claim | conditions | key numbers | verification | depends on |\n|---|---|---|---|---|---|---|---|\n')
        for i, n in enumerate(order, 1):
            r = rows[n]
            kn = '; '.join(f'{k["name"]}: {k["value"]}{(" " + k["unit"]) if k.get("unit") else ""}' for k in r['key_numbers'])
            f.write(f'| {i} | #{n} | {r["route"]} | {r["claim_type"]}: {esc(r["headline"])} | {"; ".join(r["conditions"])} | {kn} | '
                    f'{r["verification"]} {" ".join(map(str, r["verification_refs"]))} | {" ".join("#%d" % d for d in r["depends_on_prs"])} |\n')
    front = collections.defaultdict(list)
    for n, r in rows.items():
        if r['status'] in ('SPINE_CANDIDATE', 'SUPPORTING') and not r['superseded_by'] and r['claim_type'] in ('PROVED', 'CONDITIONAL', 'FINITE'):
            front[r['route']].append({'pr': n, 'created_at': r['created_at'], 'status': r['status'], 'claim_type': r['claim_type'],
                                      'polarity': r['polarity'], 'headline': r['headline']})
    json.dump({k: sorted(v, key=lambda x: x['created_at']) for k, v in sorted(front.items())},
              open(f'{a.out_dir}/route_frontier.json', 'w'), indent=1)
    print('spine', len(spine), 'outside deps', len(outside), 'routes with frontier', len(front))


if __name__ == '__main__':
    main()
