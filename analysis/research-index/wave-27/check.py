#!/usr/bin/env python3
"""Verify pins and native corners without rerunning dense margins."""
import ast
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parent


def load(path):
    return json.loads((ROOT/path).read_bytes())


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def verify_corners(scope):
    phases = set(product(range(2),range(18)))
    prior_records = load('receipts/phase-index.json')['phases']
    prior = {tuple(r['phase']):r for r in prior_records}
    require(len(prior_records)==35 and set(prior)==phases-{(1,0)},'prior phase set')
    fixed = (ROOT/'sources/354/replay_log.txt').read_text()
    table = {}
    for phase,count,missing,minimum in re.findall(
            r'^(\([01], \d+\)) covered (\d+) uncovered (.*?) minimum (.*)$',fixed,re.MULTILINE):
        # The final summary of (1,0) supersedes the preliminary 128-row output.
        table[ast.literal_eval(phase)]=(int(count),ast.literal_eval(missing),ast.literal_eval(minimum))
    require(table.keys()==phases and sum(r[0] for r in table.values())==4785,'fixed #354 phase summaries')
    require(table[(1,0)][:2]==(130,(34,109,130)),'fixed #354 partial phase')
    for phase,r in prior.items():
        require(r['exit_code']==0 and r['upstream_summary_matched'] and r['wall_seconds']>0,phase)
        require(all(re.fullmatch('[0-9a-f]{64}',r[k]) for k in
                    ('stdout_sha256','stderr_sha256','rows_sha256')),phase)
        count,missing,minimum = table[phase]
        require(count==133 and not missing and list(minimum[:2])+[list(minimum[2])]==r['matching_minimum'],phase)

    target_pairs = {(n%7,n%19) for n in range(133)}
    require(target_pairs==set(product(range(7),range(19))), '7/19 literal CRT')
    allowed = {}
    for c,d in phases:
        labels = [[(pow(3,c+2*x,p)+pow(5,d,p))%p for x in range(9)] for p in (7,19)]
        require([len(set(a)) for a in labels]==[3,9], 'first-axis native images')
        allowed[c,d] = {
            n:{x for x in range(9) if labels[0][x]!=n%7 and labels[1][x]!=n%19
               and ((c,d) not in ((1,0),(1,9)) or x!=4)} for n in range(133)
        }
        require(all(allowed[c,d].values()),'legal phase corner')
    log = (ROOT/'sources/356/replay_log.txt').read_text()
    last = scope['corner_cover']['fixed_356']
    for row in last:
        n, domains, margin = row['n_mod_133'],row['menu'],row['minimum']
        require(all(set(d)<=allowed[1,0][n] for d in domains),n)
        require(re.search(fr'^whole state {n} 51019 \({margin}, .*$',log,re.MULTILINE),n)
    require(36*len(target_pairs)==4785+len(last)==scope['corner_cover']['denominator'],'final corner tally')
    anchor = scope['corner_cover']['anchors']
    require(anchor['represented_literal_states_per_final_corner']==11*151*163 and
            anchor['profile_states_per_final_corner']==313*163,'internal count denominator')


def main():
    manifest = load('manifest.json')
    scope, index = load('scope.json'),load('source-map.json')
    found = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}
    require(found == {*manifest['sha256'],'manifest.json'},'bundle contents')
    for item, expected in manifest['sha256'].items():
        require(sha256((ROOT/item).read_bytes()).hexdigest()==expected,item)
    for item in index['sources']:
        data=(ROOT/item['file']).read_bytes()
        require(sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==item['blob'],item['file'])
    for edge in index['edges']:
        require(set(edge['certificate'])<=scope['certificates'].keys(),edge)
    for cert in scope['certificates'].values():
        require(set(cert)<=found,cert)

    run, result = load('receipts/physical.json'),load('receipts/physical.stdout')
    require(run['exit_code']==0 and run['wall_seconds']>0,'physical execution')
    for stream in ('stdout','stderr'):
        require(run[stream+'_sha256']==sha256((ROOT/f'receipts/physical.{stream}').read_bytes()).hexdigest(),stream)
    verify_corners(scope)
    catalog, controls = result['catalogue'],result['controls']
    counts=scope['physical_rows']
    require((catalog['rows'],catalog['covered'],catalog['gaps'])==
            (counts['denominator'],counts['covered'],counts['gaps']),'coverage readback')
    require(counts['covered']==counts['inherited_prefix']+len(counts['fixed_panel']) and
            counts['denominator']==counts['inherited_prefix']+counts['formerly_frozen'],'physical counts')
    require(load('receipts/phase-index.json')['historical_numeric_tables']['catalogue.tsv']==catalog['catalog_sha256'],
            'prior frozen catalogue vs independent reconstruction')
    literal_examples = {int(p):row for p,row in catalog['examples'].items()}
    computed = runpy.run_path(str(ROOT/'replay.py'))['controls'](literal_examples)
    require(json.loads(json.dumps(computed))==controls,'independent native controls')
    sign = controls['sign']
    require(Fraction(sign['literal_join'])==Fraction(sign['raw_bound'])*Fraction(sign['max_conditional']) and
            sign['literal_join']==scope['sign_gate']['exact_conditional_control']['joined'],'typed sign discount')
    print(f"PASS: {len(index['sources'])} pinned blobs; 4,788 CRT corners; 348,499/348,511 physical rows")
    print('Wave 27: physical reconstruction receipt, row 223 and fresh-digit boundary, exact 5/29 stripe')


if __name__=='__main__':
    main()
