#!/usr/bin/env python3
"""Check that the staged vectors equal the rows in the immutable source ZIP."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

from verify import ROOT, canonical_vector, load_vector, sha

ARCHIVE_SHA = "49163f6d67b893a63cbaf3abe982bfe61303f12c06b4f08dd6050be596fd24a3"
PREFIX = "A303656_R9_02/"


def main():
    if not __debug__:
        raise SystemExit("Run the audit without Python -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    archive = parser.parse_args().archive
    assert sha(archive.read_bytes()) == ARCHIVE_SHA
    manifest = json.loads((ROOT / "rows.json").read_bytes())
    assert manifest["source_archive_sha256"] == ARCHIVE_SHA
    with ZipFile(archive) as source:
        for row in manifest["rows"]:
            original = source.read(PREFIX + "certificates/" + row["archive_file"])
            assert sha(original) == row["archive_certificate_sha256"]
            original = json.loads(original)
            terms = [(i, j, int(v, 16)) for (i, j), v in
                     zip(original["monomials"], original["coefficients"], strict=True)]
            assert load_vector(row) == terms
            assert sha(canonical_vector(terms)) == row["vector_sha256"]
            assert all(row[k] == original[k] for k in ("branch", "r0", "rmax", "K"))
            assert row["P_degree"] == len(original["P"]) - 1
            assert row["height"] == original.get("norm_method", "triangle")
            print(f'{row["id"]} exact archive vector {row["vector_sha256"]}')


if __name__ == "__main__":
    main()
