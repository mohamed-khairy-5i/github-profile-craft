#!/usr/bin/env python3
"""Offline structural verification for a generated profile package.

This checks what a machine can check without a network: that both deliverables
exist and are named right, that frontmatter parses, that every relative link
and image points at a file inside the package, that images carry alt text, that
risky claims and third-party widgets are surfaced, and that the plan's evidence
ledger gives every claim a level.

It does not check facts, rendering, approval, or whether the profile is any
good. A clean run is a structural result, not a quality result.

Standard library only. No network, no subprocess, no writes.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

README = 'PROFILE-README.md'
PLAN = 'PROFILE-PLAN.md'
REQUIRED_FILES = (README, PLAN)

ERROR = 'error'
WARNING = 'warning'

SCOPE = ('offline structural checks only; facts, rendering, approval and '
         'quality still need review')

# Claims that need a source before they belong in public copy. Each pattern is
# matched case-insensitively, and a negation in front of it ("no guarantee") is
# ignored rather than reported.
RISKY_CLAIMS = (
    ('production-ready', re.compile(r'\bproduction[-\s]?ready\b', re.I)),
    ('100% accuracy claim', re.compile(
        r'\b100\s*%\s*(?:accurate|reliable|uptime|coverage|correct'
        r'|bug[-\s]free)\b', re.I)),
    ('user or download count', re.compile(
        r'\b(?:\d[\d,.]*\s*[kKmM]?\+?|thousands|millions|hundreds of thousands'
        r'|tens of thousands)\s+(?:of\s+)?'
        r'(?:users|developers|customers|downloads|installs|stars|followers)\b',
        re.I)),
    ('guarantee', re.compile(r'\bguarantee(?:d|s)?\b', re.I)),
    ('best in class', re.compile(r'\bbest[-\s]in[-\s]class\b', re.I)),
    ('world-class', re.compile(r'\bworld[-\s]class\b', re.I)),
    ('industry-leading', re.compile(r'\bindustry[-\s]leading\b', re.I)),
    ('battle-tested', re.compile(r'\bbattle[-\s]tested\b', re.I)),
    ('zero-cost', re.compile(r'\bzero[-\s]cost\b', re.I)),
    ('enterprise-grade', re.compile(r'\benterprise[-\s]grade\b', re.I)),
)
NEGATION = re.compile(r'\b(?:no|not|never|without|free of)\s+$', re.I)

# Image services that fetch something on every profile view. Substring match on
# the host, so mirrors and subdomains count.
WIDGET_HOSTS = (
    'shields.io',
    'badgen.net',
    'github-readme-stats',
    'github-readme-streak-stats',
    'github-readme-activity-graph',
    'github-profile-trophy',
    'profile-summary-for-github',
    'capsule-render',
    'readme-typing-svg',
    'spotify-github-profile',
    'star-history.com',
    'hits.sh',
    'visitor-badge',
    'wakatime.com',
    'simpleicons.org',
)

LEVEL_RE = re.compile(r'\b(observed|owner[-\s]?stated|unverified)\b', re.I)
HEADING = re.compile(r'^(#{1,6})\s+(.*)$')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
INLINE_CODE = re.compile(r'`[^`\n]*`')
INLINE_LINK = re.compile(
    r'(!?)\[([^\[\]]*)\]\(\s*(<[^<>]*>|[^()\s]+)'
    r'(?:\s+(?:"[^"]*"|\'[^\']*\'))?\s*\)')
REF_DEFINITION = re.compile(r'^ {0,3}\[([^\]]+)\]:\s*(\S+)')
REF_USE = re.compile(r'(!?)\[([^\[\]]*)\]\[([^\[\]]*)\]')
IMG_TAG = re.compile(r'<img\b([^>]*)>', re.I)
SOURCE_TAG = re.compile(r'<source\b([^>]*)>', re.I)
ATTR = re.compile(r'([A-Za-z-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))')
SEPARATOR = re.compile(r'^:?-{2,}:?$')
EXTERNAL = re.compile(r'^(?:[A-Za-z][A-Za-z0-9+.-]*:|//)')


class UsageError(ValueError):
    """The directory argument cannot be verified at all."""


def root_error(root):
    """Explain why the directory argument is unusable, or return None."""
    if not root.exists():
        return f'{root}: no such file or directory'
    if not root.is_dir():
        return f'{root}: not a directory'
    return None


def finding(name, line, severity, check, message):
    return {'file': name, 'line': line, 'severity': severity,
            'check': check, 'message': message}


def prose_lines(text):
    """Yield (line number, line) for lines outside fenced code blocks."""
    opened = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if opened is None:
            if not match:
                yield number, line
                continue
            marker, rest = match.groups()
            if marker[0] == '`' and '`' in rest:
                yield number, line
                continue
            opened = marker
        else:
            if match:
                marker, rest = match.groups()
                if (marker[0] == opened[0] and len(marker) >= len(opened)
                        and not rest.strip()):
                    opened = None


def attributes(raw):
    found = {}
    for match in ATTR.finditer(raw):
        name = match.group(1).lower()
        value = next((g for g in match.groups()[1:] if g is not None), '')
        found.setdefault(name, value)
    return found


def scan_targets(text):
    """Collect every link and image destination with its line number."""
    targets = []
    definitions = {}
    uses = []
    for number, line in prose_lines(text):
        clean = INLINE_CODE.sub(' ', line)
        for match in INLINE_LINK.finditer(clean):
            bang, label, destination = match.groups()
            targets.append({'line': number, 'dest': destination.strip('<>'),
                            'image': bool(bang), 'alt': label, 'kind': 'markdown'})
        for match in REF_DEFINITION.finditer(clean):
            identifier = match.group(1).strip().lower()
            definitions.setdefault(identifier, match.group(2).strip('<>'))
        for match in REF_USE.finditer(clean):
            bang, label, identifier = match.groups()
            uses.append((number, bool(bang), label, identifier))
        for match in IMG_TAG.finditer(line):
            attrs = attributes(match.group(1))
            targets.append({'line': number, 'dest': attrs.get('src', ''),
                            'image': True, 'alt': attrs.get('alt'),
                            'kind': 'html-img', 'has_alt': 'alt' in attrs})
        for match in SOURCE_TAG.finditer(line):
            attrs = attributes(match.group(1))
            for candidate in attrs.get('srcset', '').split(','):
                url = candidate.strip().split(' ')[0]
                if url:
                    targets.append({'line': number, 'dest': url, 'image': True,
                                    'alt': None, 'kind': 'html-source'})
    for number, is_image, label, identifier in uses:
        key = (identifier or label).strip().lower()
        if key in definitions:
            targets.append({'line': number, 'dest': definitions[key],
                            'image': is_image, 'alt': label, 'kind': 'reference'})
        else:
            targets.append({'line': number, 'dest': None, 'image': is_image,
                            'alt': label, 'kind': 'reference-missing',
                            'missing': key})
    return targets


def target_kind(destination):
    if destination is None:
        return 'unresolved'
    if not destination.strip():
        return 'empty'
    if destination.startswith('#'):
        return 'anchor'
    if EXTERNAL.match(destination):
        return 'external'
    if destination.startswith('/'):
        return 'root-relative'
    return 'relative'


def widget_host(destination):
    if not destination:
        return None
    url = ('https:' + destination
           if destination.startswith('//') else destination)
    host = urlsplit(url).netloc.lower()
    if not host:
        return None
    for known in WIDGET_HOSTS:
        if known in host:
            return host
    return None


def check_targets(root, name, text):
    """Resolve relative destinations and check alt text."""
    findings = []
    links = images = widgets = 0
    widget_list = []
    for item in scan_targets(text):
        kind = target_kind(item['dest'])
        line = item['line']
        if item['image']:
            images += 1
            if item['kind'] == 'html-img':
                if not item.get('has_alt'):
                    findings.append(finding(
                        name, line, ERROR, 'alt-text',
                        'html image has no alt attribute'))
                elif not (item['alt'] or '').strip():
                    findings.append(finding(
                        name, line, ERROR, 'alt-text',
                        'html image has empty alt text'))
            elif item['kind'] != 'html-source':
                if not (item['alt'] or '').strip():
                    findings.append(finding(
                        name, line, ERROR, 'alt-text',
                        'image has empty alt text'))
            host = widget_host(item['dest'])
            if host:
                widgets += 1
                widget_list.append((line, host, item['alt'] or ''))
        else:
            links += 1
        if kind == 'unresolved':
            findings.append(finding(
                name, line, ERROR, 'links',
                f'reference link has no definition: [{item["missing"]}]'))
            continue
        if kind == 'empty':
            label = 'image' if item['image'] else 'link'
            findings.append(finding(
                name, line, ERROR, 'links',
                f'{label} has an empty destination'))
            continue
        if kind in ('external', 'anchor'):
            continue
        if kind == 'root-relative':
            findings.append(finding(
                name, line, WARNING, 'links',
                'root-relative path does not resolve on GitHub: '
                f'{item["dest"]}'))
            continue
        path = unquote(item['dest'].split('#', 1)[0].split('?', 1)[0])
        if not path:
            continue
        candidate = root / path
        if not candidate.exists():
            label = 'image' if item['image'] else 'link'
            findings.append(finding(
                name, line, ERROR, 'links',
                f'relative {label} target not found: {item["dest"]}'))
            continue
        resolved = candidate.resolve()
        root_resolved = root.resolve()
        if root_resolved not in resolved.parents and resolved != root_resolved:
            label = 'image' if item['image'] else 'link'
            findings.append(finding(
                name, line, ERROR, 'links',
                f'relative {label} resolves outside the package: '
                f'{item["dest"]}'))
    return findings, {'links': links, 'images': images,
                      'widgets': widgets, 'widget_list': widget_list}


def check_claims(name, text):
    findings = []
    count = 0
    for number, line in prose_lines(text):
        for label, pattern in RISKY_CLAIMS:
            for match in pattern.finditer(line):
                if NEGATION.search(line[:match.start()]):
                    continue
                count += 1
                phrase = match.group(0).strip()
                detail = '' if label.lower() == phrase.lower() else f' ({label})'
                findings.append(finding(
                    name, number, WARNING, 'claims',
                    f'unverified claim "{phrase}"{detail}; add a source to '
                    f'the ledger or remove it'))
    return findings, count


def check_widgets(name, widget_list, plan_text):
    """Report widget density and widgets the plan never accounts for."""
    findings = []
    if len(widget_list) > 1:
        findings.append(finding(
            name, widget_list[0][0], WARNING, 'widgets',
            f'{len(widget_list)} third-party widgets; the skill allows '
            f'at most one, with a reason in {PLAN}'))
    plan = (plan_text or '').lower()
    for line, host, alt in widget_list:
        named = host in plan or (len(alt.strip()) >= 3
                                 and alt.strip().lower() in plan)
        if not named:
            findings.append(finding(
                name, line, WARNING, 'widgets',
                f'widget from {host} is not named in {PLAN} with its reason'))
    return findings


def check_ledger(plan_text):
    """Every claim row in the ledger needs an evidence level."""
    if plan_text is None:
        return [], 0
    lines = list(prose_lines(plan_text))
    start = None
    level = 0
    for index, (_, line) in enumerate(lines):
        match = HEADING.match(line)
        if match and 'evidence ledger' in match.group(2).lower():
            start = index
            level = len(match.group(1))
            break
    if start is None:
        return [finding(PLAN, None, ERROR, 'ledger',
                        'no evidence ledger section; every claim needs a '
                        'level')], 0
    table_rows = []
    bullet_rows = []
    for index in range(start + 1, len(lines)):
        number, line = lines[index]
        match = HEADING.match(line)
        if match and len(match.group(1)) <= level:
            break
        stripped = line.strip()
        if stripped.startswith('|'):
            cells = [cell.strip() for cell in stripped.strip('|').split('|')]
            following = (lines[index + 1][1].strip()
                         if index + 1 < len(lines) else '')
            if following.startswith('|') and all(
                    not cell or SEPARATOR.match(cell) for cell in
                    [c.strip() for c in following.strip('|').split('|')]):
                continue  # header row, the separator follows it
            if all(not cell or SEPARATOR.match(cell) for cell in cells):
                continue
            table_rows.append((number, stripped))
        elif (stripped.startswith(('- ', '* '))
              and not line.startswith((' ', '\t'))):
            body = stripped[2:].strip()
            if body and not body.startswith(('http://', 'https://')):
                bullet_rows.append((number, stripped))
    # A table plus a source list under it is common; the bullets there are not
    # claims. Only fall back to bullets when the ledger has no table at all.
    rows = table_rows or bullet_rows
    if not rows:
        return [finding(PLAN, lines[start][0], ERROR, 'ledger',
                        'evidence ledger has no claim rows')], 0
    findings = []
    for number, raw in rows:
        if not LEVEL_RE.search(raw):
            findings.append(finding(
                PLAN, number, ERROR, 'ledger',
                'ledger row has no evidence level '
                '(observed / owner-stated / unverified)'))
    return findings, len(rows)


def check_frontmatter(name, text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        return []
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() in ('---', '...'):
            end = index
            break
    if end is None:
        return [finding(name, 1, ERROR, 'frontmatter',
                        'frontmatter has no closing --- line')]
    body = [(index + 1, lines[index]) for index in range(1, end)
            if lines[index].strip()]
    if not body:
        return [finding(name, 1, ERROR, 'frontmatter', 'frontmatter is empty')]
    findings = []
    seen = {}
    for number, line in body:
        if line.startswith((' ', '\t')) or line.lstrip().startswith('- '):
            continue  # continuation of a block value or a list
        match = re.match(r'^([A-Za-z0-9_.-]+)\s*:\s*(.*)$', line)
        if not match:
            findings.append(finding(
                name, number, ERROR, 'frontmatter',
                'frontmatter line is not a key: value pair'))
            continue
        key = match.group(1)
        if key in seen:
            findings.append(finding(
                name, number, ERROR, 'frontmatter',
                f'duplicate frontmatter key: {key}'))
        seen[key] = number
    return findings


def verify(root):
    """Run every check against one output package and return a result dict."""
    root = Path(root)
    problem = root_error(root)
    if problem:
        raise UsageError(problem)
    findings = []
    stats = {'files': 0, 'links': 0, 'images': 0, 'widgets': 0,
             'claims': 0, 'ledger_rows': 0}
    texts = {}
    readme_widgets = []
    for name in REQUIRED_FILES:
        path = root / name
        if not path.is_file():
            findings.append(finding(name, None, ERROR, 'files',
                                    f'{name} is missing'))
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            findings.append(finding(name, None, ERROR, 'files',
                                    f'{name} is not valid UTF-8'))
            continue
        if not text.strip():
            findings.append(finding(name, None, ERROR, 'files',
                                    f'{name} is empty'))
            continue
        texts[name] = text
        stats['files'] += 1

    for name in REQUIRED_FILES:
        text = texts.get(name)
        if text is None:
            continue
        found, counted = check_targets(root, name, text)
        findings.extend(found)
        stats['links'] += counted['links']
        stats['images'] += counted['images']
        stats['widgets'] += counted['widgets']
        if name == README:
            readme_widgets = counted['widget_list']
        found, counted = check_claims(name, text)
        findings.extend(found)
        stats['claims'] += counted
        findings.extend(check_frontmatter(name, text))

    plan_text = texts.get(PLAN)
    if plan_text is not None:
        findings.extend(check_widgets(README, readme_widgets, plan_text))
        found, rows = check_ledger(plan_text)
        findings.extend(found)
        stats['ledger_rows'] = rows
    elif readme_widgets:
        findings.extend(check_widgets(README, readme_widgets, ''))

    order = {README: 0, PLAN: 1}
    findings.sort(key=lambda item: (order.get(item['file'], 9),
                                    item['line'] or 0, item['check'],
                                    item['message']))
    errors = sum(1 for item in findings if item['severity'] == ERROR)
    warnings = sum(1 for item in findings if item['severity'] == WARNING)
    return {'passed': not findings, 'root': str(root), 'findings': findings,
            'counts': {'error': errors, 'warning': warnings},
            'stats': stats, 'scope': SCOPE}


def format_finding(item):
    if item['line'] is None:
        where = item['file']
    else:
        where = f'{item["file"]}:{item["line"]}'
    return f'{where}: {item["severity"]}: {item["message"]}'


def plural(count, singular, plural_form=None):
    word = singular if count == 1 else (plural_form or singular + 's')
    return f'{count} {word}'


def summary_line(result):
    stats = result['stats']
    counts = result['counts']
    checked = ', '.join((
        plural(stats['files'], 'file'),
        plural(stats['links'], 'link'),
        plural(stats['images'], 'image'),
        plural(stats['widgets'], 'widget'),
        plural(stats['claims'], 'unverified claim'),
        plural(stats['ledger_rows'], 'ledger row')))
    if result['passed']:
        return f'passed: {checked} in {result["root"]}'
    return (f'failed: {counts["error"]} errors, {counts["warning"]} warnings; '
            f'checked {checked} in {result["root"]}')


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog='Exit codes: 0 no findings, 1 findings in the package, '
               '2 the directory argument is unusable.')
    parser.add_argument('directory', type=Path,
                        help='folder that contains PROFILE-README.md and '
                             'PROFILE-PLAN.md')
    parser.add_argument('--json', action='store_true',
                        help='print the result as JSON instead of lines')
    args = parser.parse_args(argv)
    try:
        result = verify(args.directory)
    except UsageError as exc:
        print(f'error: {exc}', file=sys.stderr)
        print('Pass the output folder itself, for example: '
              'python scripts/verify_profile.py out/noor', file=sys.stderr)
        raise SystemExit(2)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for item in result['findings']:
            print(format_finding(item))
        print(summary_line(result))
    raise SystemExit(0 if result['passed'] else 1)


if __name__ == '__main__':
    main()
