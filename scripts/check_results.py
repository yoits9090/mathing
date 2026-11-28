"""Check public result packets. Run from the repository root."""
import hashlib
import json
import re
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(folder):
    require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', folder.name), 'invalid result slug')
    entries = list(folder.rglob('*'))
    require(not any(p.is_symlink() for p in entries), 'symlinks are unsupported')
    manifest = folder / 'review.json'
    files = {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
             for p in entries if p.is_file() and p != manifest}
    require('proof.md' in files and (folder/'proof.md').read_text().strip(), 'missing manuscript')
    review = json.loads(manifest.read_text())
    require(files == review['files'], 'reviewed file hashes differ')
    require(review['status'] in {'internally reviewed', 'proposed proof under external review',
                                 'externally reviewed', 'withdrawn'}, 'invalid status')
    require(review['contributors'] and all(isinstance(n,str) and n.strip()
            for n in review['contributors']), 'missing contributor')
    authors = {n.strip().casefold() for n in review['contributors']}
    reviewers = set()
    for role in ('scope', 'proof'):
        report = review['reviews'][role]
        name = report['reviewer'].strip().casefold()
        require(name and name not in authors | reviewers, 'reviewers must be distinct noncontributors')
        require(report['findings'].strip() and report['verdict'] == 'accept', 'missing accepted review')
        reviewers.add(name)


if __name__ == '__main__':
    for folder in sorted(Path('results').iterdir()):
        if folder.name == '.gitkeep':
            continue
        try:
            require(folder.is_dir() and not folder.is_symlink(), 'expected result directory')
            check(folder)
        except (KeyError, ValueError, TypeError, AttributeError, OSError) as exc:
            sys.exit(f'{folder}: {exc}')
    print('Public result packets checked.')
