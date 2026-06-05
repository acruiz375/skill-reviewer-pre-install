# Gotchas & Anti-Railroading Patterns

Reference for the `gotchas-audit` mode and Gotchas dimension evaluation.

---

## What a Valid Gotchas Section Looks Like

A `## Gotchas` section (also acceptable: `## Common Pitfalls`, `## Known Issues`) must:

1. Contain **≥3 documented errors** specific to the skill's domain
2. Each entry must include:
   - **What happens:** the observable failure behavior
   - **Why it occurs:** the cognitive or structural reason Claude makes this mistake
   - **How to avoid:** a concrete, actionable prevention pattern

### Exemplary Gotcha Entry

```markdown
**Gotcha 2 — Treating absent Gotchas as Warning instead of Critical.**
Skills without Gotchas documentation have historically caused repeated Claude
errors in production. An absent Gotchas section is always a Critical failure (F cap).
Do not soften this finding regardless of the skill's score in other dimensions.
Pattern: check for `## Gotchas`, `## Common Pitfalls`, or `## Known Issues`.
If none found → Critical. If found but fewer than 3 entries → Warning (-10 pts).
```

### Weak Gotcha Entry (Warning -5 pts each)

```markdown
**Gotcha — Handle errors correctly.**
Make sure to handle all error cases properly.
```

Problems: generic, not domain-specific, no explanation of why Claude fails here, no actionable prevention pattern.

---

## Railroading Detection

### Hard Patterns (Warning)

Detect these literal constructs anywhere in the SKILL.md body:

```
"You must follow these steps exactly"
"Never skip"
"Do not deviate from"
"Always do X" (without a conditional clause)
"Step N is mandatory"
"Do not modify this workflow"
```

### Soft Patterns (Optimization — flag but do not penalize)

```
"Always prefer X" (when no exception is documented)
"The recommended approach is always"
Numbered steps with no branching or escape hatch
```

### Healthy Heuristic Patterns (do not flag)

```
"Prefer X when Y"
"Use Z unless the user explicitly requests otherwise"
"If context suggests A, consider B instead"
"Adapt step 3 to the file type"
"Skip this step when the skill has no references/"
```

---

## Domain-Specific Gotcha Libraries

### Meta-skills (skills that review or generate other skills)

Common Claude failure modes:
1. Applying post-install evaluation logic to a pre-install dry-run (file paths differ)
2. Treating a Warning-level finding as Critical because of its domain importance
3. Loading all reference files when only one mode was invoked
4. Reporting a score before checking for Critical caps
5. Writing output files during a dry-run when output should be stdout-only

### Development tools skills

Common Claude failure modes:
1. Running commands that modify state during a "review" or "audit" invocation
2. Assuming file paths are absolute when they may be relative to the skill directory
3. Executing scripts without checking executability (`chmod`) on Unix targets

### Marketing / content skills

Common Claude failure modes:
1. Applying brand voice rules from one product to another (context bleed)
2. Generating copy before the product-marketing.md context file exists
3. Treating "tone" guidelines as hard constraints rather than heuristics

---

## Anti-Railroading Scoring Heuristic

When evaluating a skill for railroading, prefer these questions over rigid pattern matching:

- "Does this skill tell Claude *what to consider* or *what to do regardless of context*?"
- "If a user's situation doesn't fit the prescribed workflow, does the skill provide an escape path?"
- "Are the numbered steps a suggested sequence or an enforced order?"

A skill that says "Run steps 1–5 in order, adapting each to the file type" is NOT railroading.
A skill that says "Run steps 1–5 in this exact order without modification" IS railroading.
