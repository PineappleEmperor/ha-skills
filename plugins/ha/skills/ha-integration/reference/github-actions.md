# GitHub CI stack — what a scaffold carries

Read this when writing or reviewing an integration's CI files: where each comes from, and what a copy may change.

**Each CI file is copied from the source Step 2 names for it, and never written from memory.**

## Contents

1. Assembling the scaffold's CI files
2. Step 1: Locate `templates/`
3. Step 2: Take each file from its source
4. Step 3: Resolve each caller's pin
5. Step 4: Apply only the sanctioned adaptations
6. Step 5: Delete any superseded workflow
7. Cases
8. `templates/` cannot be located — Step 1
9. A README block cannot be read — Step 2
10. A repo needs a second PR opener — Step 2
11. A repository adopting the stack has code `ruff format` would change — Step 2

## Assembling the scaffold's CI files

An integration calls reusable workflows from three repositories. What each workflow does,
and why, is the README of the repository that owns it:

| file | when to read |
|---|---|
| release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md | PR labelling, the label gate, the title lint, the draft-PR opener, release drafting and notes, and the drafter config and commit hook a consumer copies |
| ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md | Python validation, the conformance audit, the release zip, the version model every consumer follows, and what the audit checks |
| ha-panel-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-panel-ci/main/README.md | the panel check and the `frontend/` templates |

### Step 1: Locate `templates/`

`templates/` sits next to the `SKILL.md` you are reading, in this skill's own directory.
Resolve it in this order:

1. **The base directory announced when the skill loaded.** Invoking a skill prints
   `Base directory for this skill: <path>` — `templates/` is `<path>/templates/`. Always
   correct; try it first.
2. **Installed as a plugin:** `~/.claude/plugins/cache/*/ha/*/skills/ha-integration/templates/`
3. **Personal or repo skill:** `~/.claude/skills/ha-integration/templates/`, or
   `plugins/ha/skills/ha-integration/templates/` inside a checkout of the skill repo.
4. **Last resort:** `find ~/.claude ~/.agents . -type d -path '*ha-integration/templates' 2>/dev/null`

It holds every file Step 2 takes from `templates/`, plus optional Claude Code helpers:
`hooks/ha-skill-reinvoke.sh` (a `SessionStart` hook for your own `~/.claude`, installed
per its header) and `.claude/rules/ha-integration.md` (path-scoped rule for
`custom_components/**`).

### Step 2: Take each file from its source

How to verify a copy is *Step 1: Callers, not bodies; copies, not paraphrases* in
`reference/audit.md`.

| Artefact | Taken from |
|---|---|
| `.github/workflows/pr-checks.yml`, `lint-pr.yml`, `auto-draft-pr.yml`, `release-drafter.yml` | the usage blocks under *Calling the workflows* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md |
| `.github/workflows/python-validate.yml`, `quality-audit.yml`, `release.yml` | the usage blocks under *Calling the workflows* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md |
| `.github/workflows/panel-bundle.yml` (panel repos only) | the usage block under *Calling the workflow* in ha-panel-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-panel-ci/main/README.md |
| `.github/release-drafter.yml`, `.githooks/commit-msg` | release-flow's own files, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/.github/release-drafter.yml and https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/.githooks/commit-msg, per *Called versus copied* in its README |
| `.github/workflows/dependency-review.yml`, `hacs-validate.yml`, `hassfest-validate.yml`, `issue_stale.yml` | this skill's `templates/.github/workflows/`; each is settings over a third-party action |
| `.github/dependabot.yml` | this skill's `templates/`; what it must contain is *Step 1: Write `.github/dependabot.yml`* in `reference/dependabot.md` |
| `ruleset.json`, `actions-policy.json`, `pyproject.toml`, `mypy.ini`, `tests/__init__.py`, `tests/ruff.toml`, `requirements.test.txt`, `.gitignore`, `.pre-commit-config.yaml`, `.yamllint`, `.prettierrc.js`, `.prettierignore`, and the `CLAUDE.md` and `.githooks/pre-commit` snippets | this skill's `templates/`; the two snippets are under *Step 7: Write the files no template carries* and *Step 6: Copy the config and CI files* in `reference/scaffold.md` |
| `frontend/package.json`, `frontend/tsconfig.json` (panel repos only) | ha-panel-ci's `frontend/`, https://raw.githubusercontent.com/PineappleEmperor/ha-panel-ci/main/frontend/package.json and https://raw.githubusercontent.com/PineappleEmperor/ha-panel-ci/main/frontend/tsconfig.json |
| `scripts/bootstrap_repo.sh` | this skill's `templates/scripts/`; when to run it is *Step 10: Apply the GitHub settings* in `reference/scaffold.md` |

The audit does not compare a caller with its README block — what it does check is *What the
audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md — so a caller written from memory can pass
it.

A repository adopting the stack, rather than starting from it, works through *A repository
adopting the stack has code `ruff format` would change — Step 2* before its callers land.

The four workflows the scaffold copies whole are settings over a third-party action, so they
carry nothing of ours to version:

| Rule | Value |
|---|---|
| `dependency-review.yml` | fails a PR adding a dependency with a high-severity advisory, and gates no lower severity, since Dependabot raises those on its own schedule; needs the dependency graph on, per *`Dependency review` is red on every PR — checks Step 3* in `reference/github-setup.md` |
| `hacs-validate.yml` | runs HACS's checks with no `ignore:` input — which of them run, and what each demands, is *`HACS validation` is red — Step 9* in `reference/scaffold.md`; stays on `hacs/action@main`, the ref HACS documents, never a SHA, with `contents: read` and `persist-credentials: false` kept |
| `hassfest-validate.yml` | runs core's hassfest plugins over the integration; what it does with a custom integration's quality scale is *Step 4: Claim the tier in the manifest only once it is fully met* in `reference/quality-scale.md`; stays on `hassfest@master`, the ref Home Assistant documents, never a SHA, with `contents: read` and `persist-credentials: false` kept |
| `issue_stale.yml` | labels issues and PRs untouched for 60 days, and closes none |

### Step 3: Resolve each caller's pin

Every caller block ends in `@{{sha}} # {{tag}}`. Resolve both with the two commands the same
README prints after its blocks, before writing the file; from then on the pin moves as *The version model*
in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md, says.

On the gate path both commands are gate reads — *Step 3: Read from GitHub* in
`reference/github-access.md`.

### Step 4: Apply only the sanctioned adaptations

Any other difference from the README block or the template is drift, and this table is the
only list of them.

| Rule | Value |
|---|---|
| `pyproject.toml` | a `[project]` table carrying no version, and pytest options; never the `[tool.ruff]` tables, which are Home Assistant core's rule set |
| `frontend/package.json` | the `<domain>` and `<name>` placeholders → this integration's values, as ha-panel-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-panel-ci/main/README.md, says |
| `requirements.test.txt` | uncomment the `home-assistant-frontend` pin and give it its version, panel repos only — how is *Step 2: Pin `home-assistant-frontend` in `requirements.test.txt`* in `reference/panels.md` |
| `ruleset.json` | drop a context the repo does not produce |
| `.pre-commit-config.yaml` | a hook `rev` or an `additional_dependencies` pin newer than the template's, where Dependabot has already bumped yours, and words added to codespell's `--ignore-words-list` |
| `.prettierignore` | a path added for another file the repo copies or builds |
| the four plain workflows | an action pin **newer** than the template's, where Dependabot has already bumped yours; keep the newer pin |

### Step 5: Delete any superseded workflow

- `frontend_build.yml` → ha-panel-ci's `panel-bundle.yml`
- `create-dev-pr.yml` → release-flow's `auto-draft-pr.yml`
- `python_validate.yml`, `release_drafter.yml` and every other underscore-named copy of a
  reusable workflow → the hyphenated caller
- `tests.yml` → ha-integration-ci's `python-validate.yml`
- `semantic_release.yml` → release-flow's `release-drafter.yml`
- `pr-labeler.yml`, `pr-title-check.yml`, `pr-commit-summary.yml`,
  `check-manifest-version.yml`, `dependabot_automerge.yml` → no successor of their own name;
  delete

What the audit does with a body left under `.github/workflows/` is *What the audit checks
now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md.

## Cases

### `templates/` cannot be located — Step 1

**Fix:** report which paths you checked and ask for the skill's location; write none of
those files from memory.

### A README block cannot be read — Step 2

**Fix:** plain path, with no network or no `gh`: stop and say so, as *`templates/` cannot be
located — Step 1* requires; gate path: *A gate tool a step names is missing — Step 1* without
`git-gate:file`, or *The gate refuses a repository as outside the session — Step 3* when the
gate refuses the repository, both in `reference/github-access.md`.

### A repo needs a second PR opener — Step 2

**Fix:** declare it, with the marker line *What the audit checks now* in ha-integration-ci's
README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md, names.

### A repository adopting the stack has code `ruff format` would change — Step 2

The stack lints and formats the whole tree, for the reason the `python-validate.yml` bullet
under *Implementation notes* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md, gives, and
`templates/pyproject.toml` excludes nothing. Code the repository never formatted, and anything
its own ruff exclusions kept out of sight, is linted and format-checked once it adopts that file.

**Fix:** fence each aligned table first, as *Alignment a human chose meets `ruff format` —
Step 1* in `reference/lint.md` says; then drop any ruff exclusions, fix what `ruff check`
finds, and format the rest as its own `style:` commit.

**Timing:** before the migration, so its diff carries no reformatting.
