#!/usr/bin/env python3
"""Materialize or check the frozen Git commits used by the X1 replay."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=HERE / '.work/repo.git')
    parser.add_argument('--inputs', type=Path, default=HERE / 'inputs.json.gz')
    args = parser.parse_args()
    with gzip.open(args.inputs, 'rt', encoding='utf-8') as stream:
        snapshot = json.load(stream)

    def git(*command, **kwargs):
        return subprocess.run(['git', '-C', str(args.repo), *command], **({'check': True} | kwargs))

    def commit_objects():
        output = git('cat-file', '--batch-all-objects', '--batch-check=%(objectname) %(objecttype)',
                     capture_output=True, text=True).stdout
        return {line.split()[0] for line in output.splitlines() if line.endswith(' commit')}

    if not (args.repo / 'HEAD').is_file() and not (args.repo / '.git').exists():
        args.repo.mkdir(parents=True, exist_ok=True)
        git('init', '--bare', '--initial-branch=main')
    all_pins = {snapshot['integration']}
    for row in snapshot['pull_requests']:
        all_pins.update((row['head_sha'], row['base_sha']))
    missing = all_pins - commit_objects()
    remote = snapshot['remote']
    if missing:
        try:
            git('fetch', '--quiet', '--no-tags', '--no-auto-gc', remote,
                '+refs/pull/*/head:refs/pull/*/head', '+refs/heads/main:refs/x1/replay-main')
        except subprocess.CalledProcessError as error:
            raise SystemExit(f'UNKNOWN: wildcard fetch failed with {len(missing)} frozen pins still missing') from error
        missing = sorted(all_pins - commit_objects())
        for start in range(0, len(missing), 100):
            batch = missing[start:start + 100]
            try:
                git('fetch', '--quiet', '--no-tags', '--no-auto-gc', remote,
                    *(f'{sha}:refs/x1/pins/{sha}' for sha in batch))
            except subprocess.CalledProcessError:
                for sha in batch:
                    git('fetch', '--quiet', '--no-tags', '--no-auto-gc', remote,
                        f'{sha}:refs/x1/pins/{sha}', check=False)
    missing = all_pins - commit_objects()
    if missing:
        raise RuntimeError(f'UNKNOWN: pinned commits unavailable: {sorted(missing)}')
    print(f'PASS: all {len(all_pins)} exact integration/base/head commit objects are present')


if __name__ == '__main__':
    main()
