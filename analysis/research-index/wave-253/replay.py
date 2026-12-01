"""Re-run the pinned N4 or N6 sources with stable receipts."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
import os
import runpy
import sys
from zipfile import ZipFile

here = Path(__file__).resolve().parent
mode,archive = sys.argv[1:]
archive = Path(archive).resolve()
if mode == 'N4':
    zpath = here/'sources/2142/N4-short-window-controls.zip'
    assert sha256(zpath.read_bytes()).hexdigest() == (
        '4b4d3498d24c045590dcff4eea9ab5506467401cf3bdd7e530da847bd86bc593')
    with ZipFile(zpath) as z:
        manifest = z.read('SHA256SUMS')
        assert (archive/'SHA256SUMS').read_bytes() == manifest
        entries = [x.split(maxsplit=1) for x in manifest.decode().splitlines()]
        assert len(entries) == 4
        for digest,name in entries:
            raw = (archive/name).read_bytes()
            assert raw == z.read(name)
            assert sha256(raw).hexdigest() == digest
    os.chdir(archive)
    for script in ('replay_slice_cluster.py','replay_short_window.py'):
        with redirect_stdout(StringIO()) as out:
            runpy.run_path(str(archive/'research/independent_audit'/script),run_name='__main__')
        assert 'VERIFIED' in out.getvalue(),script
        print(script,'PASS')
else:
    assert mode == 'N6'
    manifest = (archive/'SHA256SUMS.txt').read_bytes()
    assert sha256(manifest).hexdigest() == (
        '9ca3d70468cb01d6914eb3ed42e2d30f3a2d15fc5c05c25b6594c0941ee8e7f9')
    entries = [x.split(maxsplit=1) for x in manifest.decode().splitlines()]
    assert len(entries) == 107
    for digest,name in entries:
        assert sha256((archive/name).read_bytes()).hexdigest() == digest,name
    os.chdir(archive)
    with redirect_stdout(StringIO()) as out:
        runpy.run_path(str(here/'sources/2147/verify.py'),run_name='__main__')
    import ast
    result = ast.literal_eval(out.getvalue().splitlines()[-1])
    assert tuple(result[k] for k in ('envelope','endpoints','words','classes','height_words')) == (
        267677,62,112,224,8)
    print('verified all 107 N6 archive entries and the full split-family census',result)
