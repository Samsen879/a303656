"""Run published offline comparators on fresh extractions of pinned archives."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
from sys import executable, argv
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from independent_native import ARCHIVES,SRC


def call(path,*args):
    return check_output([executable,'-IB',str(path),*(str(x) for x in args)],timeout=40)


def run(archives):
    with TemporaryDirectory(prefix='wave356-reference-') as folder:
        root=Path(folder)
        bases={}
        files={}
        for pr,(name,h) in ARCHIVES.items():
            source=(archives/name).resolve()
            assert sha256(source.read_bytes()).hexdigest()==h
            target=root/pr
            with ZipFile(source) as z:
                z.extractall(target)
            bases[pr]=target
            files[pr]=source
        b=bases['2815']
        src=SRC/'2815'
        for omit in (None,1232):
            out=root/('whole' if omit is None else 'missing')
            call(src/'offline_fold.py','--base',src/'archive_driver.py','--evidence',b/'evidence',
                 '--out',out,*(() if omit is None else ('--omit',omit)))
            expected=src/'evidence'/('fold' if omit is None else 'omission1232')/'result.json'
            assert (out/'result.json').read_bytes()==expected.read_bytes()
            work=b/'evidence'
            if omit is not None:
                work=root/'sparse'
                work.mkdir()
                (work/'plan.json').symlink_to(b/'evidence/plan.json')
                for lane in (0,1):
                    d=work/f'worker-{lane}'
                    d.mkdir()
                    for f in (b/f'evidence/worker-{lane}').glob('*.json'):
                        if f.name != 'whole-17-17-01232.json':
                            (d/f.name).symlink_to(f)
            compact=call(src/'audit_sign17.py','--rank',b/'rank.json','--sample',b/'sampled_harness.zip',
                        '--prior-sign1',b/'prior_sign1.json','--spools',work,'--fold',out)
            right=src/'compact.json' if omit is None else expected.parent/'compact.json'
            assert compact==right.read_bytes()
            print('PASS #2815 published offline comparators',omit,sha256(compact).hexdigest())
        b=bases['2823']
        src=SRC/'2823'
        for omit in (None,2400):
            receipt=call(src/'audit_next.py','--rank',b/'rank.json','--sample',b/'sampled_harness.zip',
                         '--predecessor',files['2818'],'--spools',b/'evidence',
                         *(() if omit is None else ('--omit',omit)))
            expected=src/('range_certificate.json' if omit is None else 'evidence/omission2400.json')
            assert receipt==expected.read_bytes()
            print('PASS #2823 published offline comparator',omit,sha256(receipt).hexdigest())


if __name__=='__main__':
    assert __debug__ and len(argv)==2
    run(Path(argv[1]))

