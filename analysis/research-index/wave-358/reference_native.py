"""Cold replay of the original published fourth cumulative comparator."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import argv,executable
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
SRC=HERE/'sources/2831'
ROLES=('first','next','third','fourth')
PINS=('507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27',
      '2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e',
      'e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf',
      '5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10')

def run(parent):
    files=[(parent/f'D13_fixed_U_qp3_j10_s1_{role}_raw.zip').resolve() for role in ROLES]
    for path,h in zip(files,PINS,strict=True):
        assert sha256(path.read_bytes()).hexdigest()==h
    with TemporaryDirectory(prefix='wave358-reference-') as root:
        r=Path(root)
        with ZipFile(files[3]) as z:
            z.extractall(r)
        cmd=[executable,'-IB',str(SRC/'audit_fourth.py'),'--rank',str(r/'rank.json'),'--sample',str(r/'sampled_harness.zip'),
             '--first',str(files[0]),'--second',str(files[1]),'--prior',str(files[2]),'--spools',str(r/'evidence')]
        for omit,rel in ((None,'range_certificate.json'),(5312,'evidence/omission5312.json')):
            result=check_output(cmd+([] if omit is None else ['--omit',str(omit)]),timeout=75)
            assert result==(SRC/rel).read_bytes()
            print('PASS #2831 published offline comparator',omit,sha256(result).hexdigest())

if __name__=='__main__':
    assert __debug__ and len(argv)==2
    run(Path(argv[1]))

