# Output Templates

Templates for `quality-report-{skill-name}.md` and `improvement-plan-{skill-name}.md`.

---

## Quality Report Template

```markdown
# Skill Quality Report: {skill-name}

**Overall Score:** {score}/100 ({grade})  
**Evaluated:** {date}  
**Source:** {path or github-ref}  
**Mode:** {score-only | dry-run | remediation-backlog | gotchas-audit | batch-portfolio}

---

## Critical Findings

{If any Criticals exist, list them here before anything else.}

🔴 **CRITICAL — {finding title}**  
Dimension: {dimension}  
Effect: Overall score capped at F (≤59/100)  
Fix: {one-line fix}

---

## Dimension Scores

| Dimension | Score | Weight | Contribution |
|---|---|---|---|
| Description Quality | {n}/100 | 20% | {n×0.20} |
| Content Organization | {n}/100 | 25% | {n×0.25} |
| Writing Style | {n}/100 | 15% | {n×0.15} |
| Structural Integrity | {n}/100 | 20% | {n×0.20} |
| Gotchas & Anti-Railroading | {n}/100 | 20% | {n×0.20} |
| **Overall** | **{total}/100** | **100%** | **{grade}** |

---

## Findings by Severity

### 🔴 Critical
{List or "None"}

### 🟡 Warnings
{List each: finding, dimension, deduction, file+line, fix}

### ⚪ Optimizations
{List each: finding, dimension, file+line, suggested improvement}

---

## Strengths
- ✅ {specific strength with evidence}
- ✅ {specific strength with evidence}

---

## Next Steps

See `improvement-plan-{skill-name}.md` for the prioritized fix queue.

Certification status: {Certified ≥80 + no Criticals | Review Required 70–79 | Reject <70 or any Critical}
```

---

## Improvement Plan Template

```markdown
# Improvement Plan: {skill-name}

**Current Score:** {score}/100 ({grade})  
**After P0 fixes:** ~{estimated}/100 ({estimated-grade})  
**After all fixes:** ~{estimated}/100 ({estimated-grade})

---

## Priority Summary

| Priority | Count | Score impact |
|---|---|---|
| P0 (Critical) | {n} | Required — unblocks F cap |
| P1 (Warning) | {n} | +{n} pts estimated |
| P2 (Optimization) | {n} | +{n} pts estimated |

---

## P0 — Critical (fix before sharing)

### {Issue Title}

**File:** SKILL.md  
**Dimension:** {dimension}  
**Impact:** Removes F cap — unlocks score calculation  

**Current:**
```
{current content or "absent"}
```

**Suggested:**
```
{suggested content}
```

**Reason:** {why this is Critical and what breaks without it}

---

## P1 — Warnings (fix before certification)

### {Issue Title}

**File:** {file}:{line}  
**Dimension:** {dimension}  
**Deduction:** -{n} pts  
**Estimated time:** {X min}

**Current:**
```
{current}
```

**Suggested:**
```
{suggested}
```

---

## P2 — Optimizations (nice to have)

- **{issue}** — {file}:{line} — {one-line fix}
- **{issue}** — {file}:{line} — {one-line fix}

---

## Quick Wins (under 5 min each)

1. {quick fix with file reference}
2. {quick fix with file reference}
```

---

## Batch Portfolio Report Template

```markdown
# Skill Portfolio Review

**Reviewed:** {date}  
**Skills audited:** {n}  
**Certified:** {n} | **Review Required:** {n} | **Reject:** {n}

---

## Portfolio Matrix

| Skill | Score | Grade | Criticals | Warnings | Status |
|---|---|---|---|---|---|
| {skill-name} | {n}/100 | {grade} | {n} | {n} | {status} |

---

## Shared Issue Clusters

Issues appearing in 3+ skills are systemic — fix at the template level.

### Cluster: {issue type}
Affects: {skill-a}, {skill-b}, {skill-c}
Fix: {single action that resolves across all}

---

## Prioritized Shortlist (fix these first)

1. **{skill-name}** — {reason} — estimated {X min}
2. **{skill-name}** — {reason} — estimated {X min}
```
