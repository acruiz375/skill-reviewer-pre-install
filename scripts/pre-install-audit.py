#!/usr/bin/env python3
"""
pre-install-audit.py — Structural audit for skill-reviewer-pre-install.

Validates SKILL.md presence, YAML frontmatter, word count, broken references,
Gotchas section presence, and railroading patterns.

Exit codes:
  0 = pass (no Criticals, no Warnings)
  1 = warnings present (no Criticals)
  2 = Critical failure detected

Usage:
  python pre-install-audit.py /path/to/skill
  python pre-install-audit.py --source github owner/repo@skill-name
  python pre-install-audit.py --stdin < skill.tar.gz
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

# ── Patterns ──────────────────────────────────────────────────────────────────

REF_RE = re.compile(
    r'(references/[^\s)`]+|examples/[^\s)`]+|scripts/[^\s)`]+|assets/[^\s)`]+)'
)

GOTCHAS_HEADING_RE = re.compile(
    r'^#{1,3}\s+(Gotchas?|Common Pitfalls?|Known Issues?)',
    re.IGNORECASE | re.MULTILINE,
)

RAILROADING_RE = re.compile(
    r'(you must follow these steps exactly'
    r'|never skip'
    r'|do not deviate from'
    r'|always do \w+'
    r'|step \w+ is mandatory'
    r'|do not modify this workflow)',
    re.IGNORECASE,
)

FRONTMATTER_RE = re.compile(r'^---\s*\n(.*?)\n---', re.DOTALL)

# ── Finding classes ────────────────────────────────────────────────────────────


class Finding:
    def __init__(self, severity: str, title: str, detail: str, fix: str = ''):
        self.severity = severity  # 'critical' | 'warning' | 'optimization'
        self.title = title
        self.detail = detail
        self.fix = fix

    def __str__(self) -> str:
        icon = {'critical': '🔴 CRITICAL', 'warning': '🟡 WARNING', 'optimization': '⚪ OPTIMIZATION'}
        label = icon.get(self.severity, self.severity.upper())
        lines = [f'{label} — {self.title}', f'  {self.detail}']
        if self.fix:
            lines.append(f'  Fix: {self.fix}')
        return '\n'.join(lines)


# ── Source resolution ──────────────────────────────────────────────────────────


def resolve_local(path_str: str) -> Path:
    p = Path(path_str).expanduser().resolve()
    if not p.is_dir():
        print(f'ERROR: {path_str} is not a directory', file=sys.stderr)
        sys.exit(2)
    return p


def resolve_github(ref: str) -> Path:
    """Clone only the skill subtree via sparse-checkout into a temp dir."""
    if '@' not in ref:
        print('ERROR: GitHub ref must be owner/repo@skill-name', file=sys.stderr)
        sys.exit(2)

    repo_part, skill_name = ref.rsplit('@', 1)
    repo_url = f'https://github.com/{repo_part}.git'
    tmp = Path(tempfile.mkdtemp(prefix=f'skill-review-{uuid.uuid4().hex[:8]}-'))

    try:
        subprocess.run(['git', 'init', str(tmp)], check=True, capture_output=True)
        subprocess.run(
            ['git', '-C', str(tmp), 'remote', 'add', 'origin', repo_url],
            check=True, capture_output=True,
        )
        subprocess.run(
            ['git', '-C', str(tmp), 'config', 'core.sparseCheckout', 'true'],
            check=True, capture_output=True,
        )
        sparse_file = tmp / '.git' / 'info' / 'sparse-checkout'
        sparse_file.write_text(f'skills/{skill_name}/\n{skill_name}/\n')
        subprocess.run(
            ['git', '-C', str(tmp), 'fetch', '--depth=1', 'origin', 'HEAD'],
            check=True, capture_output=True,
        )
        subprocess.run(
            ['git', '-C', str(tmp), 'checkout', 'FETCH_HEAD'],
            check=True, capture_output=True,
        )
    except subprocess.CalledProcessError as exc:
        print(f'ERROR: git operation failed: {exc}', file=sys.stderr)
        sys.exit(2)

    # Find SKILL.md in either nested or root layout
    for candidate in [tmp / 'skills' / skill_name, tmp / skill_name]:
        if (candidate / 'SKILL.md').exists():
            return candidate

    print(f'ERROR: SKILL.md not found for skill "{skill_name}" in {repo_url}', file=sys.stderr)
    sys.exit(2)


# ── Audit logic ────────────────────────────────────────────────────────────────


def audit(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    skill_md = root / 'SKILL.md'

    # ── Critical: SKILL.md missing ──
    if not skill_md.exists():
        findings.append(Finding(
            'critical', 'SKILL.md absent',
            f'Expected at {skill_md}',
            'Create SKILL.md at the skill root directory',
        ))
        return findings  # Cannot continue without SKILL.md

    text = skill_md.read_text(encoding='utf-8')
    words = len(re.findall(r'\w+', text))

    # ── Critical: YAML frontmatter ──
    fm_match = FRONTMATTER_RE.match(text)
    if not fm_match:
        findings.append(Finding(
            'critical', 'Invalid or missing YAML frontmatter',
            'Could not parse --- block at start of SKILL.md',
            'Add valid YAML frontmatter with name and description fields',
        ))
    else:
        fm_text = fm_match.group(1)
        if 'name:' not in fm_text:
            findings.append(Finding(
                'critical', 'Missing required field: name',
                'YAML frontmatter has no name: field',
                'Add name: skill-name to frontmatter',
            ))
        if 'description:' not in fm_text:
            findings.append(Finding(
                'critical', 'Missing required field: description',
                'YAML frontmatter has no description: field',
                'Add description: with trigger phrases to frontmatter',
            ))

    # ── Critical: Gotchas section absent ──
    if not GOTCHAS_HEADING_RE.search(text):
        findings.append(Finding(
            'critical', 'Missing Gotchas section',
            'No ## Gotchas, ## Common Pitfalls, or ## Known Issues section found',
            'Add ## Gotchas with ≥3 domain-specific failure patterns',
        ))
    else:
        # Warning: too few gotcha entries
        gotcha_entries = re.findall(r'\*\*Gotcha', text, re.IGNORECASE)
        if len(gotcha_entries) < 3:
            findings.append(Finding(
                'warning', f'Gotchas section has only {len(gotcha_entries)} entr{"y" if len(gotcha_entries) == 1 else "ies"}',
                'Minimum 3 documented gotchas required for full score',
                'Add more domain-specific failure patterns with what/why/how-to-avoid',
            ))

    # ── Warning: word count ──
    if words > 2500:
        findings.append(Finding(
            'warning', f'SKILL.md too long ({words} words)',
            'Ideal range is 800–1,500 words; >2,500 degrades progressive disclosure',
            'Move detailed content to references/ subdirectory',
        ))

    # ── Warning: broken references ──
    refs = sorted(set(m.rstrip('*:.,') for m in REF_RE.findall(text)))
    for ref in refs:
        ref_path = root / ref
        if not ref_path.exists():
            findings.append(Finding(
                'warning', f'Broken reference: {ref}',
                f'File referenced in SKILL.md does not exist at {ref_path}',
                f'Create {ref} or remove the reference',
            ))

    # ── Warning: railroading patterns ──
    railroading_hits = RAILROADING_RE.findall(text)
    if len(railroading_hits) >= 2:
        findings.append(Finding(
            'warning', f'Railroading patterns detected ({len(railroading_hits)} instances)',
            f'Found: {", ".join(repr(h) for h in railroading_hits[:3])}',
            'Replace with conditional heuristics: "Prefer X when Y"',
        ))
    elif len(railroading_hits) == 1:
        findings.append(Finding(
            'optimization', 'Borderline railroading (1 instance)',
            f'Found: {repr(railroading_hits[0])}',
            'Consider adding a condition: "unless context requires otherwise"',
        ))

    # ── Optimization: stub reference files ──
    refs_dir = root / 'references'
    if refs_dir.is_dir():
        for ref_file in refs_dir.iterdir():
            if ref_file.is_file() and ref_file.stat().st_size < 200:
                findings.append(Finding(
                    'optimization', f'Stub reference file: references/{ref_file.name}',
                    f'Only {ref_file.stat().st_size} bytes — likely incomplete',
                    'Add meaningful content or remove the file',
                ))

    return findings


# ── Main ──────────────────────────────────────────────────────────────────────


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description='Pre-install skill audit.')
    p.add_argument('skill_path', nargs='?', help='Path to skill directory')
    p.add_argument('--source', choices=['local', 'github'], default='local')
    p.add_argument('--stdin', action='store_true', help='Read from stdin (not yet implemented)')
    return p.parse_args()


def main() -> int:
    args = parse_args()

    if args.stdin:
        print('ERROR: --stdin not yet implemented. Use local path or --source github.', file=sys.stderr)
        return 2

    if not args.skill_path:
        print('ERROR: skill_path required', file=sys.stderr)
        return 2

    if args.source == 'github':
        root = resolve_github(args.skill_path)
    else:
        root = resolve_local(args.skill_path)

    findings = audit(root)

    criticals = [f for f in findings if f.severity == 'critical']
    warnings = [f for f in findings if f.severity == 'warning']
    optimizations = [f for f in findings if f.severity == 'optimization']

    # Print summary
    skill_name = root.name
    print(f'\n=== Pre-Install Audit: {skill_name} ===\n')

    if criticals:
        for f in criticals:
            print(f)
            print()
        print(f'Result: REJECT — {len(criticals)} Critical failure(s). Score capped at F (≤59/100).')
    elif warnings:
        for f in warnings:
            print(f)
            print()
        for f in optimizations:
            print(f)
            print()
        print(f'Result: REVIEW REQUIRED — {len(warnings)} Warning(s), {len(optimizations)} Optimization(s).')
    else:
        for f in optimizations:
            print(f)
            print()
        print(f'Result: PASS — No Criticals, no Warnings. {len(optimizations)} Optimization(s).')

    if criticals:
        return 2
    if warnings:
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
