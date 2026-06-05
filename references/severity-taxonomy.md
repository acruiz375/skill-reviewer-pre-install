# Severity Taxonomy

Three levels. Apply in order: resolve Criticals first, then Warnings, then Optimizations.

---

## Critical

**Effect:** Caps overall score at F (≤59). Report before any other findings. Do not compute weighted score until all Criticals are identified.

**Decision rule:** A finding is Critical when it makes the skill unusable, unidentifiable by Claude, or structurally broken.

| Finding | Dimension | Rationale |
|---|---|---|
| `SKILL.md` absent | Structural Integrity | Skill cannot be loaded |
| Invalid or unparseable YAML frontmatter | Structural Integrity | Claude cannot extract triggers |
| Missing `name` or `description` fields | Structural Integrity | Skill is invisible to the router |
| Missing Gotchas section (`## Gotchas` / `## Common Pitfalls` / `## Known Issues`) | Gotchas & Anti-Railroading | Documented failure: skills without Gotchas repeat errors in production |

**Reporting format:**

```
🔴 CRITICAL — Missing Gotchas section
Dimension: Gotchas & Anti-Railroading
Effect: Overall score capped at F (≤59/100)
File: SKILL.md
Fix: Add ## Gotchas section with ≥3 domain-specific failure patterns
```

---

## Warning

**Effect:** Deducts 5–15 points from the affected dimension score. Multiple Warnings stack. Does not cap the grade on its own, but accumulated Warnings can push a score below certification threshold.

**Decision rule:** A finding is Warning when it meaningfully degrades the skill's effectiveness, discoverability, or Claude's ability to adapt.

| Finding | Deduction | Dimension |
|---|---|---|
| Gotchas section present but <3 entries | -10 | Gotchas |
| Gotchas entries are generic (no domain specificity) | -5 each | Gotchas |
| Railroading patterns detected (≥2 instances) | -10 | Gotchas |
| Second-person language in body (4–9 instances) | -5 per 3 instances | Writing Style |
| Referenced file does not exist | -8 per broken ref | Structural Integrity |
| SKILL.md >2,500 words | -10 | Content Organization |
| `references/` files are stubs (<200 bytes) | -5 per stub | Content Organization |
| Description missing scope exclusions | -5 | Description Quality |
| Trigger phrases do not differentiate modes | -8 | Description Quality |

**Reporting format:**

```
🟡 WARNING — Railroading pattern detected
Dimension: Gotchas & Anti-Railroading  
Deduction: -10 pts
File: SKILL.md, line ~47
Evidence: "You must follow these steps exactly"
Fix: Replace with conditional heuristic: "Follow steps 1–5, adapting to context"
```

---

## Optimization

**Effect:** No score deduction. Listed separately in the improvement plan as low-priority enhancements.

**Decision rule:** A finding is Optimization when it represents best-practice compliance that doesn't affect functionality or discoverability.

| Finding | Dimension |
|---|---|
| Output templates in SKILL.md instead of `references/` | Content Organization |
| Single railroading instance (borderline, low-stakes) | Gotchas |
| Trigger phrases could be more specific but are acceptable | Description Quality |
| Missing optional `version` field in frontmatter | Structural Integrity |
| Examples/ directory absent (when examples would be useful) | Structural Integrity |
| Scripts not documented in SKILL.md | Structural Integrity |

**Reporting format:**

```
⚪ OPTIMIZATION — Output templates in SKILL.md
Dimension: Content Organization
Impact: ~+3 pts if moved
File: SKILL.md, lines 120–180
Fix: Move Quality Report and Improvement Plan templates to references/output-templates.md
```

---

## Processing Order

```
1. Detect all Criticals → apply F cap if any found
2. Detect all Warnings → apply deductions to dimension scores
3. Compute weighted score
4. Detect all Optimizations → list separately, no score impact
5. Generate report
```

Never apply Warning deductions to a dimension that already triggered a Critical cap.
Never promote an Optimization to Warning without evidence of functional impact.
Never demote a Critical to Warning based on the skill's strong performance in other dimensions.
