from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import executable
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
SOURCES=ROOT/'sources'


def replay(sample,whole):
    with TemporaryDirectory(prefix='wave355-raw-') as raw:
        work=Path(raw)
        if sample:
            with ZipFile(sample) as z:
                base=work/'sample'
                z.extractall(base)
            args=[executable,'-IB',str(SOURCES/'2808/audit_streams.py'),
                  '--rank',str(base/'rank.json'),'--evidence',str(base/'evidence')]
            print(check_output(args,timeout=45,text=True).strip())
            projection=check_output([executable,'-IB',str(SOURCES/'2808/projection.py'),str(base/'evidence')],timeout=15)
            assert projection==(SOURCES/'2808/evidence/projection.json').read_bytes()
            print('PASS pinned #2808 projection bytes (timing estimate only)')
        if whole:
            with ZipFile(whole) as z:
                base=work/'whole'
                z.extractall(base)
            for label,omit in [('complete',False),('omission1232',True)]:
                out=work/label
                options=['--omit','1232'] if omit else []
                check_output([executable,'-IB',str(SOURCES/'2811/offline_fold.py'),'--base',
                       str(SOURCES/'2811/archive_driver.py'),'--evidence',str(base/'evidence'),'--out',str(out),
                       *options], timeout=30)
                results=SOURCES/'2811/evidence'/('omission1232' if omit else 'fold')
                expected=(results/'result.json').read_bytes()
                assert (out/'result.json').read_bytes()==expected
                # Build an omission view from the reference fold's single spool.
                folder=base/'evidence'
                if omit:
                    folder=work/'filtered'
                    folder.mkdir()
                    (folder/'plan.json').symlink_to(base/'evidence/plan.json')
                    for i in (0,1):
                        lane=folder/f'worker-{i}'
                        lane.mkdir()
                        for file in (base/f'evidence/worker-{i}').glob('*.json'):
                            if file.name!='whole-17-1-01232.json':
                                (lane/file.name).symlink_to(file)
                compact=check_output([executable,'-IB',str(SOURCES/'2811/audit_sign1.py'),'--rank',
                        str(base/'rank.json'),'--sample',str(base/'sampled_harness.zip'),
                        '--spools',str(folder),'--fold',str(out)],timeout=30)
                selected=results/'compact.json' if omit else SOURCES/'2811/compact.json'
                assert compact==selected.read_bytes()
                print('PASS pinned #2811 reference',label,sha256(expected).hexdigest(),sha256(compact).hexdigest())


if __name__=='__main__':
    assert __debug__
    p=ArgumentParser()
    p.add_argument('--sample',type=Path)
    p.add_argument('--whole',type=Path)
    a=p.parse_args()
    replay(a.sample,a.whole)

