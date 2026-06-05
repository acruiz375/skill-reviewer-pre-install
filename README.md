# skill-reviewer-pre-install

A Claude Code agent skill that validates any skill **before installing it**.

Extends [`skill-quality-reviewer`](https://skills.sh/galaxy-dawn/claude-scholar/skill-quality-reviewer) with:

- **Pre-install dry-run** — validates skills from local paths or GitHub references without installing them
- **Gotchas enforcement** — missing `## Gotchas` section is a Critical failure (F cap)
- **Severity taxonomy** — Critical / Warning / Optimization instead of pure numeric scoring
- **Progressive disclosure** — loads only the reference files required by the active mode
- **Anti-railroading detection** — flags rigid workflows that prevent Claude from adapting to context

## Install

```bash
npx skills add ac-ruiz375/skill-reviewer-pre-install -g
```

## Usage

```
# Validate a skill before installing (dry-run)
"review pre-install github:owner/repo@skill-name"

# Grade an installed skill
"quick score for product-leader"

# Generate a P0/P1/P2 fix queue
"what should I fix in skill-quality-reviewer"

# Audit Gotchas and anti-railroading only
"audit gotchas for writing-plans"

# Batch review all installed skills
"review all my skills"
```

## Scoring

Five dimensions, weighted:

| Dimension | Weight |
|---|---|
| Description Quality | 20% |
| Content Organization | 25% |
| Writing Style | 15% |
| Structural Integrity | 20% |
| Gotchas & Anti-Railroading | 20% |

**Certification threshold:** ≥80/100 with no Critical findings.

## Structure

```
skill-reviewer-pre-install/
├── SKILL.md
├── references/
│   ├── scoring-criteria.md
│   ├── gotchas-patterns.md
│   ├── severity-taxonomy.md
│   ├── pre-install-sources.md
│   └── output-templates.md
└── scripts/
    └── pre-install-audit.py
```

## License

MIT
