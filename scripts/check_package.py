#!/usr/bin/env python3
"""Offline, dependency-free package lint. Not a factual or visual validator."""
import argparse
import json
from pathlib import Path
import re
import sys


def root_error(root):
    """Explain why the directory argument cannot be linted, or return None."""
    if not root.exists():
        return f'{root}: no such file or directory'
    if not root.is_dir():
        return f'{root}: not a directory'
    return None


def unclosed_fence(text):
    """Track CommonMark-style fenced blocks, not inline backticks."""
    opened = None
    for line in text.splitlines():
        match = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if not match:
            continue
        marker, rest = match.groups()
        if opened is None:
            if marker[0] == '`' and '`' in rest:
                continue
            opened = (marker[0], len(marker))
        elif marker[0] == opened[0] and len(marker) >= opened[1] and not rest.strip():
            opened = None
    return opened is not None


def check(root):
    problem = root_error(root)
    if problem:
        raise ValueError(problem)
    errors = []
    for name in ('PROFILE-README.md', 'PROFILE-PLAN.md'):
        path = root / name
        if not path.is_file() or not path.read_text(encoding='utf-8').strip():
            errors.append(f'{name}: missing or empty')
    for name in ('PROFILE-README.md', 'PROFILE-PLAN.md'):
        path = root / name
        if path.is_file() and unclosed_fence(path.read_text(encoding='utf-8')):
            errors.append(f'{name}: unclosed fenced code block')
    readme = root / 'PROFILE-README.md'
    if readme.is_file():
        text = readme.read_text(encoding='utf-8')
        if re.search(r'\b(TODO|YOUR_USERNAME|YOUR_NAME|lorem ipsum)\b', text, re.I):
            errors.append('README: unfinished placeholder marker')
        if re.search(r'<\s*(script|iframe)\b', text, re.I):
            errors.append('README: unsupported script or iframe')
        if re.search(r'!\[\s*\]\(', text):
            errors.append('README: image missing alt text')
        if re.search(r'\]\(\s*\)', text):
            errors.append('README: empty link destination')
    return {'passed': not errors, 'errors': errors,
            'scope': 'offline lint only; facts, links, rendering, consent and quality require review'}


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog='Exit codes: 0 passed, 1 lint errors in the package, '
               '2 the directory argument is unusable.')
    parser.add_argument('directory', type=Path,
                        help='folder that contains PROFILE-README.md and PROFILE-PLAN.md')
    args = parser.parse_args()
    try:
        result = check(args.directory)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        print('Pass the output folder itself, for example: '
              'python scripts/check_package.py out/noor', file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['passed'] else 1)


if __name__ == '__main__':
    main()
