"""Replay the exact, hash-locked M1 ZIP in an isolated temporary directory."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import stat

here=Path(__file__).resolve().parent
args=ArgumentParser()
args.add_argument('--rebuild',action='store_true')
rebuild=args.parse_args().rebuild
archive=here/'M1-source.zip'
assert sha256(archive.read_bytes()).hexdigest()==(
    '02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee6ad55')
with TemporaryDirectory(prefix='wave-261-') as tmp:
    with ZipFile(archive) as z:
        for member in z.infolist():
            p=Path(member.filename)
            assert not p.is_absolute() and '..' not in p.parts
            assert p.parts[0]=='A303656_round3'
            assert not stat.S_ISLNK(member.external_attr>>16)
        z.extractall(tmp)
    root=Path(tmp)/'A303656_round3'
    manifest=(root/'MANIFEST.sha256').read_bytes()
    assert sha256(manifest).hexdigest()==(
        '816773f92636644272b14d55924856ed7be35d50bdd803a01bc27f2c5ada9042')
    rows=[line.split(None,1) for line in manifest.decode().splitlines()]
    assert len(rows)==136 and len({p for _,p in rows})==136
    assert {p for _,p in rows}|{'MANIFEST.sha256'}=={
        p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    for digest,p in rows:
        assert sha256((root/p).read_bytes()).hexdigest()==digest,p
    print('M1 archive: 136 manifest entries and exact inventory verified.',flush=True)
    if rebuild:
        for src in ('root_audit/cube_outcomes.cpp','agent_audit/physical_histogram.cpp'):
            out=Path(tmp)/'independent-rebuild'
            run(['g++','-O2','-std=c++17',src,'-o',str(out)],cwd=root,check=True)
            child=run([str(out)],cwd=root,capture_output=True,check=True)
            print(child.stdout.decode().strip(),flush=True)
        assert sha256((root/'agent_audit/physical_histogram.canonical').read_bytes()).hexdigest()==(
            '265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0')
        for digest,p in rows:
            if p in ('root_audit/cube_histograms.csv','agent_audit/physical_histogram.csv'):
                assert sha256((root/p).read_bytes()).hexdigest()==digest,p
    commands=[
        ('verify_m1_s70.py',True),
        ('agent_tail_new/verify_filtered_s70_candidate.py',True),
        ('root_audit/check_cube_and_physical.py',True),
        ('root_audit/verify_sixth_moment.py',True),
        ('agent_audit/verify_k11.py',False),
        ('agent_audit/verify_low_lifting_independent.py',True),
        ('root_weighted/verify_binned_inert_mass.py',True),
        ('root_weighted/verify_sparse_inert.py',True),
        ('agent_raw/verify_ap_main.py',True),
        ('agent_audit/source166/independent_extension35803_check.py',True),
    ]
    for p,isolated in commands:
        python=[executable,'-I','-B'] if isolated else [executable,'-B']
        res=run(python+[p],cwd=root,capture_output=True)
        if res.returncode:
            raise RuntimeError(p+': '+res.stdout.decode()+res.stderr.decode())
        print('PASS',p,flush=True)
        if 'independent_extension35803_check.py' in p:
            a=loads((root/'agent_audit/source166/independent_extension35803_check.json').read_text())
            assert a['all_rows_verified']==3802
            print('Verified actual order and geometry rows:',a['all_rows_verified'])
        elif 's70' in p or 'moment' in p or 'verify_k11' in p:
            print(res.stdout.decode().strip(),flush=True)
