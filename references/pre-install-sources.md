# Pre-Install Source Resolution

Reference for `dry-run` mode. Describes how to resolve each source type without installing the target skill.

---

## Source Types

### 1. Local Path

**Format:** `./path/to/skill-dir` or absolute path

**Resolution:**
```
Read SKILL.md directly from the path.
List directory contents to discover references/ and scripts/.
Do not copy, install, or symlink anything.
```

**Validation:**
- Path exists and is a directory
- `SKILL.md` is present at the root of that directory
- If path points to a file instead of a directory → **Critical** (wrong input)

---

### 2. GitHub Reference

**Format:** `github:owner/repo@skill-name`

**Resolution using sparse-checkout (no full clone):**

```bash
# Step 1: Init a temp directory
git init /tmp/skill-review-{uuid}

# Step 2: Add remote
git -C /tmp/skill-review-{uuid} remote add origin https://github.com/{owner}/{repo}.git

# Step 3: Configure sparse checkout to only fetch the skill subtree
git -C /tmp/skill-review-{uuid} config core.sparseCheckout true
echo "skills/{skill-name}/" >> /tmp/skill-review-{uuid}/.git/info/sparse-checkout
# Also try root-level skill folder (some repos don't nest under skills/)
echo "{skill-name}/" >> /tmp/skill-review-{uuid}/.git/info/sparse-checkout

# Step 4: Fetch with minimal depth
git -C /tmp/skill-review-{uuid} fetch --depth=1 origin HEAD

# Step 5: Checkout
git -C /tmp/skill-review-{uuid} checkout FETCH_HEAD
```

**Fallback if sparse-checkout not available:** use `pre-install-audit.py --source github` (see scripts/) which wraps this flow.

**Validation:**
- GitHub URL resolves (HTTP 200)
- `SKILL.md` found at either `skills/{skill-name}/SKILL.md` or `{skill-name}/SKILL.md`
- If neither path contains SKILL.md → **Critical** (skill not found in repo)

**Cleanup:** Remove temp directory after analysis. Do not leave clones on disk.

---

### 3. Installed Skill

**Format:** skill name only (e.g., `product-leader`)

**Resolution:**
```
Search ~/.agents/skills/{skill-name}/SKILL.md
Search ~/.claude/skills/{skill-name}/SKILL.md
```

Use whichever path resolves first.

**Validation:**
- Skill exists in one of the known install paths
- If not found → suggest `npx skills find {name}` to locate the correct package reference

---

### 4. stdin / Pipe

**Format:** pipe a tarball, ZIP, or raw SKILL.md content

**Resolution:**
```bash
# Example: pipe a ZIP
cat skill.zip | skill-reviewer-pre-install --stdin
```

The audit script handles extraction to a temp directory and reads SKILL.md from there.

**Supported formats:** `.tar.gz`, `.zip`, raw SKILL.md text (auto-detected by content).

**Validation:**
- If raw text piped: treat as SKILL.md content directly (no directory structure available — skip Structural Integrity dimension, note limitation in report)
- If archive: extract to temp, apply full evaluation

---

## Source Resolution Decision Tree

```
Input provided?
├── Starts with "github:" → GitHub resolution
├── Starts with "./" or "/" or "~/" → Local path resolution
├── Is a known skill name (no path separators) → Installed skill resolution
├── Pipe/stdin detected → stdin resolution
└── Ambiguous → Ask user to clarify format
```

---

## Dry-Run Output Behavior

In dry-run mode:
- Write findings to **stdout only** by default
- Do not create `quality-report-*.md` or `improvement-plan-*.md` files unless the user explicitly passes `--write-files`
- Exit codes: `0` = pass (≥80, no Criticals), `1` = warnings present, `2` = Critical failure detected

This makes dry-run safe to use in CI pipelines before `npx skills add`.

---

## Example Invocations

```
# Local directory
"review pre-install ./my-new-skill"

# GitHub reference
"validate github:ncklrs/startup-os-skills@product-leader before installing"

# Already installed
"dry-run check skill-quality-reviewer"

# Full review with file output
"review pre-install ./my-skill and save the report"
```
