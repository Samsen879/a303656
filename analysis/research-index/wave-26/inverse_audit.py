#!/usr/bin/env python3
"""Replay the pinned inverse verifier using its four verified Git blobs."""
import json
from hashlib import sha1
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent


def main():
    index = json.loads((ROOT / 'source-map.json').read_bytes())
    pinned = {}
    for row in index['sources']:
        data = (ROOT / row['file']).read_bytes()
        if row['pr'] == 166 or row['file'] == 'sources/238/verify_228.py':
            if sha1(f'blob {len(data)}\0'.encode() + data).hexdigest() != row['blob']:
                raise ValueError(row['file'])
        if row['pr'] == 166:
            pinned[f"{row['commit']}:{row['path']}"] = data
    if len(pinned) != 4:
        raise ValueError('four inverse inputs required')
    inverse = runpy.run_path(str(ROOT / 'sources/238/verify_228.py'))['inverse']

    def read_git_blob(args):
        if len(args) != 5 or args[:4] != ['git', '-C', 'frozen', 'show']:
            raise ValueError(args)
        return pinned[args[-1]]

    inverse.__globals__['check_output'] = read_git_blob
    inverse('frozen')


if __name__ == '__main__':
    main()
