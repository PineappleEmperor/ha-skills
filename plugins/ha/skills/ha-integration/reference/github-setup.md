# Setting the repository up on GitHub

Read this when configuring a repository on GitHub: the release token, the required checks, the Actions policy, the dependency graph and the supply chain.

**The token, the ruleset, the Actions policy and the dependency graph are GitHub settings,
which no file in the repository applies on its own.**

## Contents

1. `RELEASE_TOKEN` — set this up before the first push to a branch other than `main`
2. Step 1: Generate a fine-grained PAT
3. Step 2: Store it as the `RELEASE_TOKEN` repository secret
4. Step 3: Rotate by pasting a new value into the same secret
5. Make the checks required — a workflow is not a gate until it can block a merge
6. Step 1: Copy `templates/ruleset.json` to the repo root
7. Step 2: Apply the ruleset once, or run `scripts/bootstrap_repo.sh`
8. Step 3: The eight required contexts, and what must never be required
9. Allow `pull_request_target` — GitHub blocks it in a public repository
10. Step 1: Copy `templates/actions-policy.json` to the repo root
11. Step 2: Apply the policy
12. Supply chain
13. Cases
14. The opener fails with `Resource not accessible by personal access token` — token Step 1
15. `Dependency review` is red on every PR — checks Step 3
16. `PR Checks` and `Lint PR` end in `startup_failure` — policy Step 2
17. A ruleset must be overruled — checks Step 1
18. An AI session runs with your `gh` credentials — checks Step 1

## `RELEASE_TOKEN` — set this up before the first push to a branch other than `main`

One secret, once per repo, passed by the `auto-draft-pr.yml` caller to release-flow's
draft-PR opener. Why the opener needs a token of its own, and what happens without one, is
*The one secret* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md. That the audit checks it is set is *What the
audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md.

- The release path needs no token.
- A GitHub App cannot stand in for it; *The one secret* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md, says why.

### Step 1: Generate a fine-grained PAT

1. github.com → Settings → Developer settings → Personal access tokens →
   **Fine-grained tokens** → **Generate new token**
2. **Resource owner**: your account · **Repository access**: Only select repositories →
   this repo
3. **Repository permissions**: `Contents: Read and write` and `Pull requests: Read and
   write` — nothing else. (`Metadata: Read` is added automatically and cannot be removed.)
4. **Expiration**: 90 days or less
5. **Generate token**, copy the `github_pat_…` value — it is shown once

**What the grant allows:**

- `Contents: write` covers creating releases, tags and commits in the repos it is scoped
  to.
- `Pull requests: write` lets it open the draft PR — and, unavoidably, merge one, since
  GitHub does not separate those.
- Neither permission can edit rulesets or branch protection, change repository settings, or
  reach any repo outside its scope, so a required-checks ruleset still holds.

### Step 2: Store it as the `RELEASE_TOKEN` repository secret

Repo → **Settings** → **Secrets and variables** → **Actions** → **Secrets** tab → **New
repository secret** → Name `RELEASE_TOKEN`, paste into **Secret** → **Add secret**

> **Note:** on the gate path the user adds it at the link the `gitgatesetup` run of checks
> Step 2 prints, https://github.com/<owner>/<repo>/settings/secrets/actions/new; a session
> never sets it.

### Step 3: Rotate by pasting a new value into the same secret

Nothing else changes.

## Make the checks required — a workflow is not a gate until it can block a merge

**GitHub lets a PR merge with every workflow red until a ruleset requires the contexts.**

### Step 1: Copy `templates/ruleset.json` to the repo root

It requires the eight contexts the scaffold's workflows produce, and keeps deletions and
force-pushes blocked. Whether the audit sees the ruleset, and what it reports when it
cannot ask GitHub, is *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md.

### Step 2: Apply the ruleset once, or run `scripts/bootstrap_repo.sh`

Which path a session is on is *Step 1: Pick the path* in `reference/github-access.md`.

Plain path:

```bash
gh api -X POST repos/<owner>/<repo>/rulesets --input ruleset.json
```

> **Note:** that command sets only the ruleset. Turn the dependency graph on as
> *`Dependency review` is red on every PR — checks Step 3* says.

`scripts/bootstrap_repo.sh` does the GitHub-side settings and the local hooks path in one run, from the repo root
after the first push: description, topics, issues, the dependency graph, `core.hooksPath`,
the Actions policy and the ruleset (each skipped when its JSON file is not at the repo root), and the
`RELEASE_TOKEN` secret, prompted rather than passed as an argument.

```bash
bash scripts/bootstrap_repo.sh "One-line description of the integration"
```

> **Note:** it replaces a ruleset named `Protect main`, and names any other ruleset still
> requiring checks on `main`, whose old contexts would block every PR; run with
> `--replace-all`, it deletes those, except an organisation's.

**Gate path**, `<abs>` being the repository's absolute path, and neither command above:

1. The user grants the session write on the repository, which need not exist yet — *The gate
   refuses a repository as outside the session — Step 3* in `reference/github-access.md`.
2. `git-gate:repo_setup(repo, description, topics, ruleset_file, bundle, secrets, policy_file)`,
   with the values below.
3. Hand the user `gitgatesetup <id>`, the command its reply names, to run in their own
   terminal.

| Rule | Value |
|---|---|
| `topics` | the ones `bootstrap_repo.sh` adds with `--add-topic` |
| `ruleset_file` | `<abs>/ruleset.json`, Step 1 |
| `policy_file` | `<abs>/actions-policy.json`, policy Step 1 |
| `bundle` | the first `main`, for a repository with no `main` on GitHub yet: `git bundle create <abs>/.tmp/main.bundle main`, which holds its whole history and no other branch |
| `secrets` | `["RELEASE_TOKEN"]`, a name and never a value; the user adds the value as token Step 2 says |
| what the run does | creates the repository if it does not exist; sets the description, topics, Issues and the dependency graph; shows the bundle's `main`, then pushes it; applies the Actions policy and the ruleset |
| no `bundle`, and no `main` on GitHub | the ruleset waits for `main`: the user pushes it, as *Step 7: Hand a refused push to the user* in `reference/github-access.md` says, then runs `gitgatesetup <id>` again |
| `core.hooksPath` | not a GitHub setting, so no run sets it: the session runs `git config core.hooksPath .githooks` in its clone, which `bootstrap_repo.sh` does on the plain path |

### Step 3: The eight required contexts, and what must never be required

A *check* runs on a pull request and can be required, so a red one blocks the merge. The
eight in `ruleset.json`:

- `pr / CC labelling`
- `pr / CC label validation`
- `lint / CC title validation`
- `validate / Python validation`
- `audit / ha-integration conformance check`
- `HACS validation`
- `Hassfest manifest validation`
- `Dependency review`

The five carrying a `<caller job id> / ` prefix are named by GitHub's rule for called
workflows, *Check names* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md, which also says why the three label
checks are not redundant. The last three are plain workflows, so GitHub names them after the
job itself; `Dependency review` is `dependency-review.yml`'s.

| Rule | Value |
|---|---|
| a process-automation context — the ones *Check names* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md, and *Calling the workflows* in ha-integration-ci's, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md, list | never required: it fires on a push or a release, so a PR waits on a context that never reports |
| a context the repo does not produce | blocks every PR permanently: in a conforming repo, add the workflow *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md, requires rather than drop the context |
| dropping a context | required, not merely permitted, where the repo has deliberately left the canonical set — no `quality-audit.yml`, no `dependency-review.yml` — since the PR otherwise waits for a check that never runs |
| `panel / Panel type-check and tests` | never required: it is path-filtered, so it does not report on a Python-only PR |
| a skipped job | satisfies its required check, so a job-level `if:` guard is fine |
| a cancelled run | does not, per *Calling the workflows* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md, on the `pr-checks` trigger types |
| a matrix job's context | suffixed with the matrix value, so it is not the job name — *Implementation notes* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md |

## Allow `pull_request_target` — GitHub blocks it in a public repository

**From 2 December 2026 GitHub blocks `pull_request_target` in a public repository unless an
Actions policy allows it, and the label and title checks of `pr-checks.yml` and `lint-pr.yml`
then never report.**

### Step 1: Copy `templates/actions-policy.json` to the repo root

It allows `pull_request_target` for `.github/workflows/pr-checks.yml` and
`.github/workflows/lint-pr.yml`, and names no other workflow.

| Rule | Value |
|---|---|
| where the block and each row below were read | https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target.md, https://docs.github.com/en/actions/how-tos/administer/control-workflow-execution.md and https://docs.github.com/en/rest/actions/policies.md |
| why `pr-checks.yml` needs the event, and why it is safe there | `pr-checks.yml` under *The five workflows* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md |
| a private or internal repository | not blocked; it needs the policy once it is made public |
| `allowed_events` | an allowlist: a policy blocks every event it leaves out, for the workflows it names |
| `enforcement` | `active`; `evaluate` needs GitHub Enterprise |

### Step 2: Apply the policy

| Scenario | Choice |
|---|---|
| a new repository, plain path | nothing more: the `bootstrap_repo.sh` run of checks Step 2 applies it |
| a repository already set up, plain path | copy `scripts/bootstrap_repo.sh` from `templates/scripts/` again, then run the command below from the repo root; it needs no commit, so it works while every PR is blocked |
| a new repository, gate path | nothing more: the `git-gate:repo_setup` call of checks Step 2 passes `policy_file`, and its `gitgatesetup <id>` run applies the policy |
| a repository already set up, gate path | `git-gate:actions_policy(repo, policy_file="<abs>/actions-policy.json")`, then hand the user `gitgatesetup <id>`, the command its reply names, to run in their own terminal |
| a PR blocked before the policy existed | close and reopen it, which both callers trigger on |

```bash
bash scripts/bootstrap_repo.sh --policy-only
```

**Timing:** before the first pull request; on a repository already set up, before anything else.

## Supply chain

| file | when to read |
|---|---|
| *Step 2: Take each file from its source* in `reference/github-actions.md` | placing `dependency-review.yml` and `issue_stale.yml`, and which mutable refs `hacs-validate.yml` and `hassfest-validate.yml` keep |
| *The version model* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md | pinning a release of a CI repository |
| *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md | checking a `uses:` line, in a caller or a step, and the two refs the audit exempts |
| `reference/dependabot.md` | asking what keeps the pins moving |

## Cases

### The opener fails with `Resource not accessible by personal access token` — token Step 1

**Symptom:** the draft-PR opener fails with `Resource not accessible by personal access
token (repository.pullRequests)`.

**Fix:** the token is missing `Pull requests: write`; regenerate it with `Pull requests:
Read and write`.

### `Dependency review` is red on every PR — checks Step 3

**Symptom:** with the dependency graph off the action does not skip — it fails, so the
check is red on every PR forever.

**Fix:** enable it at Settings → Advanced Security, or run `bootstrap_repo.sh`, which
enables it and reports when it cannot; on the gate path the `gitgatesetup` run of checks
Step 2 enables it.

### `PR Checks` and `Lint PR` end in `startup_failure` — policy Step 2

**Symptom:** both runs end with no jobs, `pr / CC labelling`, `pr / CC label validation` and
`lint / CC title validation` never report, and the merge stays blocked with every other check
green; no workflow changed, so it reads as a GitHub outage.

**Fix:** open one of the runs in the browser; where the error says `Event
'pull_request_target' is not allowed to trigger Actions workflows`, work through policy Steps
1 and 2.

| anti-pattern | use instead | why (one clause) | reference |
|---|---|---|---|
| changing the callers to `pull_request` | apply the policy | a fork's PR then gets a read-only token and cannot be labelled | `pr-checks.yml` under *The five workflows* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md |
| dropping those three contexts from the ruleset | apply the policy | a PR could then merge with a wrong label, which sets the wrong version | *Check names* in release-flow's README, https://raw.githubusercontent.com/PineappleEmperor/release-flow/main/README.md |

### A ruleset must be overruled — checks Step 1

A ruleset granting admins `bypass_mode: always` does not constrain anyone holding admin; the
push reports `Bypassed rule violations` and proceeds, so `ruleset.json` leaves `bypass_actors`
empty.

**Fix:** the user disables the ruleset, merges and re-enables it, which is deliberate,
reversible and leaves an audit-log entry; a session never does, per *Step 3: Tell the user it
is ready to merge* in `reference/discipline.md`. The one sanctioned reason to merge red is *One exception, and it
is narrow — merge Step 2* in `reference/discipline.md`.

### An AI session runs with your `gh` credentials — checks Step 1

An agent merges exactly as you do, and bypass entries are evaluated by actor, so any bypass
you hold it inherits. Two things make that silent: a broad allow-rule such as
`Bash(gh pr *)` pre-approves `gh pr merge` with no prompt, and an agent with admin can lift
any rule it can see.

**Fix:** narrow the allow-rule to read-only verbs (`gh pr view`, `gh pr list`), and give the
agent a credential without **Administration** if it should not edit rulesets or force-push.
A session on the gate path holds no credential of its own — *Step 1: Pick the path* in
`reference/github-access.md`.
