# Scoring Criteria — skill-reviewer-pre-install v1.0

Five dimensions. Weighted formula:

```
Score = (Description × 0.20) + (Organization × 0.25) +
        (Style × 0.15) + (Structure × 0.20) + (Gotchas × 0.20)
```

Critical failures cap the overall score at F (≤59) before weights are applied.

---

## 1. Description Quality (20%)

### Trigger Phrases Clarity (0–25 pts)

| Score | Criteria |
|---|---|
| 25 | 5+ specific phrases covering diverse modes/scenarios; each is natural user language |
| 20 | 3–4 specific phrases; good variety |
| 15 | 2–3 phrases; reasonable specificity |
| 10 | 1–2 phrases; limited variety |
| 0 | None or meaningless phrases |

### Third-Person Format (0–25 pts)

| Score | Criteria |
|---|---|
| 25 | Consistently "This skill should be used when…"; zero second-person |
| 20 | Generally correct; ≤1 minor lapse |
| 10 | Mixed third/second person |
| 0 | Second-person ("Use this when you want…") |

### Description Length (0–25 pts)

| Score | Criteria |
|---|---|
| 25 | 150–350 chars — concise and complete |
| 20 | 100–150 or 350–450 chars |
| 15 | 80–100 or 450–550 chars |
| 5 | Under 80 or over 550 chars |

### Specific Scenarios with Scope Boundaries (0–25 pts)

| Score | Criteria |
|---|---|
| 25 | Concrete use cases + explicit "NOT for…" exclusions |
| 20 | Good use cases; no explicit exclusions |
| 15 | Basic scenarios; could be more specific |
| 0 | Generic or absent scenarios |

---

## 2. Content Organization (25%)

### Progressive Disclosure (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | SKILL.md ≤1,500 words; all detailed content in `references/`; clear separation |
| 25 | SKILL.md 1,500–2,500 words; most detail in references |
| 20 | SKILL.md 2,500–4,000 words; partial use of references |
| 10 | SKILL.md >4,000 words; minimal references use |
| 0 | Everything in one file; no progressive disclosure |

### SKILL.md Length (0–25 pts)

| Score | Criteria |
|---|---|
| 25 | 800–1,500 words (optimal) |
| 20 | 600–800 or 1,500–2,000 words |
| 15 | 400–600 or 2,000–3,000 words |
| 5 | Under 400 or over 3,000 words |

### References/ Usage (0–25 pts)

| Score | Criteria |
|---|---|
| 25 | 3+ well-organized reference files; each with clear purpose; all referenced from SKILL.md |
| 20 | 2–3 reference files; good organization |
| 15 | 1–2 files; basic use |
| 5 | References/ exists but stubs (<200 bytes each) |
| 0 | No references/ when clearly needed |

### Logical Organization (0–20 pts)

| Score | Criteria |
|---|---|
| 20 | Clear hierarchy; logical flow overview → details; easy to navigate |
| 15 | Well organized; minor flow issues |
| 10 | Basic organization; some structural confusion |
| 0 | No clear structure |

---

## 3. Writing Style (15%)

### Imperative Form (0–40 pts)

| Score | Criteria |
|---|---|
| 40 | 95%+ instructions use imperative form consistently |
| 30 | 80–95% imperative |
| 20 | 60–80% imperative |
| 0 | Under 40% imperative |

**Good:** "Create the file." "Validate the frontmatter." "Check for required fields."
**Bad:** "You should create the file." "You need to validate."

### No Second Person in Body (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | Zero instances of "you", "your", "you're" in the body |
| 20 | 1–3 minor instances |
| 10 | 4–6 instances |
| 0 | 10+ instances |

### Objective Language (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | Factual, instructional tone throughout; no subjective opinions |
| 20 | Generally objective; minor subjectivity |
| 10 | Subjective language present |
| 0 | Casual or opinionated tone |

---

## 4. Structural Integrity (20%)

### YAML Frontmatter (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | `name` + `description` present; valid YAML; no prohibited fields |
| 25 | All required fields; minor formatting issues |
| 10 | Missing recommended fields |
| 0 → **Critical** | Missing required fields or invalid YAML |

### Directory Structure (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | `SKILL.md` + `references/` + `scripts/`; clean naming; no unnecessary files |
| 25 | Core structure correct; minor issues |
| 20 | Basic structure present |
| 10 | Missing key directories |
| 0 | Chaotic or absent structure |

### Resource References (0–40 pts)

| Score | Criteria |
|---|---|
| 40 | All referenced files exist; scripts executable; no broken links |
| 30 | All references exist; minor completeness issues |
| 20 | Most references valid; some broken |
| 0 | Many broken references |

---

## 5. Gotchas & Anti-Railroading (20%)

### Gotchas Section Present (0–40 pts)

| Score | Criteria |
|---|---|
| 40 | Section present; ≥3 domain-specific gotchas; each has: what/why/how-to-avoid |
| 30 | Present; ≥3 gotchas but some are generic |
| 20 | Present; 1–2 gotchas only |
| 0 → **Critical** | Section absent entirely |

### Gotcha Quality (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | Each gotcha is actionable, specific to the skill domain, and documents Claude's actual failure pattern |
| 20 | Most gotchas are specific; some generic |
| 10 | Gotchas present but mostly generic ("handle errors") |
| 0 | Gotchas are placeholders or irrelevant |

### Anti-Railroading (0–30 pts)

| Score | Criteria |
|---|---|
| 30 | Uses conditional heuristics throughout ("Prefer X when Y"); no absolute imperatives without exception clauses |
| 20 | Mostly heuristics; 1–2 rigid instructions |
| 10 → Warning | Several railroading patterns ("always do X", "never deviate") |
| 0 → Warning | Prescriptive workflow with no contextual flexibility |

**Railroading patterns to detect:**
- "You must follow these steps exactly"
- "Never skip step N"
- "Always do X" without a condition
- Numbered workflows with no branching or exit conditions

**Healthy heuristic patterns:**
- "Prefer X when the context suggests Y"
- "Use Z unless the user explicitly requests otherwise"
- "If the skill has no references/, consider whether the content warrants them"

---

## Grade Mapping

| Score | Grade | Certification |
|---|---|---|
| 97–100 | A+ | Certified |
| 93–96 | A | Certified |
| 90–92 | A- | Certified |
| 87–89 | B+ | Certified |
| 83–86 | B | Certified |
| 80–82 | B- | Certified |
| 77–79 | C+ | Review Required |
| 73–76 | C | Review Required |
| 70–72 | C- | Review Required |
| 67–69 | D+ | Reject |
| 63–66 | D | Reject |
| 60–62 | D- | Reject |
| 0–59 | F | Reject (Critical failure) |

Certification threshold: ≥80 overall AND no Critical findings.
