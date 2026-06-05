---
name: skill-reviewer-pre-install
description: This skill should be used when the user asks to "review this skill before installing", "validate skill pre-install", "dry-run skill check", "analyze skill from GitHub", "check skill quality before adding", "audit skill gotchas", or "run pre-install validation". Evaluates skills across five dimensions—description quality (20%), content organization (25%), writing style (15%), structural integrity (20%), and gotchas & anti-railroading (20%)—before or after installation. Operates without installing the target skill.
version: 1.0.0
---

# Skill Reviewer — Pre-Install

Validate any Claude skill before installing it. Accepts local paths, GitHub references, or already-installed skills. Detects critical failures (including missing Gotchas sections) before they reach production.

## Review Modes

Choose the mode that matches the task:

| Mode | When to use | References loaded |
|---|---|---|
| `score-only` | Fast first-pass grade | `scoring-criteria.md` |
| `dry-run` | Pre-install validation from path or GitHub | `pre-install-sources.md` + `scoring-criteria.md` |
| `remediation-backlog` | Generate P0/P1/P2 fix queue | `scoring-criteria.md` + `severity-taxonomy.md` |
| `gotchas-audit` | Focus on Gotchas and anti-railroading only | `gotchas-patterns.md` + `severity-taxonomy.md` |
| `batch-portfolio` | Audit multiple skills together | `scoring-criteria.md` + `output-templates.md` |

Prefer `dry-run` when the user provides a path or GitHub reference.
Prefer `remediation-backlog` when the user asks what to fix next.
Prefer `gotchas-audit` when the user wants to validate a skill before sharing.

## Trigger Phrases by Mode

- **dry-run:** "review pre-install ./path", "validate github:owner/repo@skill", "check before installing"
- **score-only:** "quick score for skill-name", "grade this skill fast"
- **remediation-backlog:** "what should I fix in skill-name", "generate fix queue"
- **gotchas-audit:** "audit gotchas for skill-name", "check anti-railroading"
- **batch-portfolio:** "review all my skills", "audit skill portfolio"

## Core Workflow

### Step 1: Resolve Source

Determine the input type and load the skill files.

- **Local path:** Read directory directly
- **GitHub reference** (`github:owner/repo@skill`): Use `scripts/pre-install-audit.py --source github` with sparse-checkout — no full clone
- **Installed skill:** Read from `~/.agents/skills/{skill-name}/`

Validate: `SKILL.md` exists and is readable. Abort with **Critical** if missing.

Load only the reference files required by the active mode (see table above). Do not load all references simultaneously.

### Step 2: Parse and Classify

Extract YAML frontmatter. Classify any parse error as **Critical** immediately.

Check for required fields: `name`, `description`. Missing fields → **Critical**.

### Step 3: Run Dimension Evaluations

Execute only the dimensions relevant to the active mode.

For full review (`score-only`, `dry-run`, `remediation-backlog`): run all five dimensions.

Load `references/scoring-criteria.md` for rubrics. Load `references/severity-taxonomy.md` when classifying findings.

**Critical failures short-circuit the score:** a single Critical caps the overall grade at F (≤59), regardless of other dimensions. Report it first before continuing evaluation.

### Step 4: Evaluate Gotchas & Anti-Railroading

This dimension runs in every mode, including `score-only`.

Check for a `## Gotchas`, `## Common Pitfalls`, or `## Known Issues` section.

- **Absent** → **Critical** (F cap)
- **Present but fewer than 3 documented errors** → **Warning** (-10 pts)
- **Generic gotchas** (e.g., "handle errors correctly") → **Warning** (-5 pts)

Check for railroading patterns. Load `references/gotchas-patterns.md` for detection rules.

### Step 5: Calculate Score

Apply the weighted formula from `references/scoring-criteria.md`:

```
Score = (Description × 0.20) + (Organization × 0.25) +
        (Style × 0.15) + (Structure × 0.20) + (Gotchas × 0.20)
```

Apply Critical caps before computing. Apply Warning deductions after base scores.

### Step 6: Generate Output

Load `references/output-templates.md` for report structure.

Produce:
- `quality-report-{skill-name}.md` — score, grade, findings by severity
- `improvement-plan-{skill-name}.md` — P0/P1/P2 queue with before/after examples

In `dry-run` mode: output to stdout only. Do not write files unless explicitly requested.

## Gotchas

**Gotcha 1 — Confusing dry-run scope with post-install review.**
Dry-run does not install the skill. It clones only the SKILL.md and references subtree using sparse-checkout. Do not run `npx skills add` as part of a dry-run invocation. If the user asks to "review then install", confirm the review result first, then offer the install as a separate step.

**Gotcha 2 — Treating absent Gotchas as a Warning instead of Critical.**
The Gotchas criterion is the most commonly miscalibrated dimension. An absent `## Gotchas` section is always a Critical failure (F cap), never a Warning. Skills without Gotchas documentation have historically caused repeated Claude errors in production. Do not soften this finding.

**Gotcha 3 — Loading all reference files for every mode.**
Each mode requires a specific subset of references. Loading all files simultaneously increases context injection by ~400% and degrades inference quality. Check the mode table in Step 1 and load only the listed files. If uncertain about the mode, ask the user before loading.

**Gotcha 4 — Scoring railroading as Optimization instead of Warning.**
Anti-railroading violations (absolute imperatives without conditions, "never deviate" language) degrade Claude's ability to adapt to context. Classify them as **Warning**, not Optimization. Only flag as Optimization when the language is borderline (single instance, low-stakes instruction).

**Gotcha 5 — Applying Warning deductions before Critical caps.**
Always resolve Critical findings first. A skill with a Critical failure scores F regardless of Warning deductions. Compute Critical caps, then apply Warnings to the remaining dimensions only if the skill is not already capped.

## Scoring Summary

| Dimension | Weight | Critical triggers |
|---|---|---|
| Description Quality | 20% | None |
| Content Organization | 25% | None |
| Writing Style | 15% | None |
| Structural Integrity | 20% | Missing SKILL.md, invalid YAML |
| Gotchas & Anti-Railroading | 20% | Missing Gotchas section |

See `references/scoring-criteria.md` for full rubrics.
See `references/severity-taxonomy.md` for severity classification rules.
