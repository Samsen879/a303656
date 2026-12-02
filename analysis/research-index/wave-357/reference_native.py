"""Cold comparison with the exact published third-range fold."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import argv,executable
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
SRC=HERE/'sources/2827'
NAMES=('first','next','third')
HASHES=('507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27',
        '2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e',
        'e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf')

def run(archive_dir):
    files=[(archive_dir/f'D13_fixed_U_qp3_j10_s1_{name}_raw.zip').resolve() for name in NAMES]
    for path,digest in zip(files,HASHES,strict=True):
        assert sha256(path.read_bytes()).hexdigest()==digest
    with TemporaryDirectory(prefix='wave357-native-reference-') as root:
        d=Path(root)
        with ZipFile(files[2]) as z:
            z.extractall(d)
        args=[executable,'-IB',str(SRC/'audit_third.py'),'--rank',str(d/'rank.json'),
              '--sample',str(d/'sampled_harness.zip'),'--first',str(files[0]),
              '--predecessor',str(files[1]),'--spools',str(d/'evidence')]
        for omit,name in ((None,'range_certificate.json'),(5280,'evidence/omission5280.json')):
            result=check_output(args+([] if omit is None else ['--omit',str(omit)]),timeout=60)
            assert result==(SRC/name).read_bytes()
            print('PASS #2827 archived independent comparator',omit,sha256(result).hexdigest())

if __name__=='__main__':
    assert __debug__ and len(argv)==2
    run(Path(argv[1]))

