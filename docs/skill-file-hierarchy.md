# File hierarchy for the ha-integration skill

Repo-local. Decides which file owns which topic, so a fact has one home and every other
file points at it. Derived by counting where each topic is actually discussed, then
resolving each conflict deliberately — not by guessing intent.

## The rule

**A file owns a topic when it is the file a reader opens *for that task*.** Not the file
that mentions it most, and not the file where it is most interesting. Everything else
links: a task that reads a second owner on every run gets it named in its mode row too, and
every other mention takes the form *Pointers* in `docs/skill-schema.md` gives.

Three tiers:

1. **SKILL.md** — routes. Owns the mode table — whose shape, and that it is the reference
   map as well, is *`SKILL.md` — section order, fixed* in `docs/skill-schema.md` — and the
   commands of a mode no reference file holds. It carries no anti-pattern table, for the
   reason *Anti-patterns, and where they live* in `docs/skill-schema.md` gives. Any fact
   stated here is stated *only* here.
2. **Task files** — one per trigger. Own their topic outright, including every anti-pattern
   for that topic.
3. **The freshness ledger** (`freshness.md`) — owns the values the skill copies from outside
   itself and must keep in step with their source: the Home Assistant release it is written
   for, the Python floor, the harness pin, the action versions, the revision of an external
   spec it was read against. Each row carries when the value was captured, the command that
   re-derives it, the files that hold a copy, and the check that keeps the copies in step. A
   reader opens it to ask whether the skill is still current, and what moves if it is not.
   A task file cites a row; where a file has to hold the value itself — a config file's
   schema, a release read at a tag — the row lists it as a consumer. A fact read from core
   and stated once in its owning file needs no row.

## Ownership

| Topic | Owner | Why that file, and who defers |
|---|---|---|
| version model, labels, semver | `versioning.md` | The reader is cutting or gating a release. `commits.md`, `scaffold.md`, `audit.md` link. |
| commit subjects, PR body | `commits.md` | The reader is writing a commit. `discipline.md` keeps the *behaviour* (what to do under pressure), not the format. |
| what the release notes are built from | `commits.md` | It is a consequence of commit discipline. `github-actions.md` describes the workflow that runs it; `versioning.md` links. |
| repo setup on GitHub: token, required checks, ruleset, Actions policy, dependency graph | `github-setup.md` | The reader is configuring a repo. `discipline.md` and `versioning.md` link. |
| reaching GitHub from a session — which path, the git-gate or plain `git` and `gh`; reading, fetching, pushing and writing; refusals and handovers | `github-access.md` | The reader is about to reach GitHub. Every recipe that reads, fetches, pushes or writes points here; `github-setup.md` keeps the credential a plain-path session runs with, `discipline.md` the merge and `versioning.md` the release. |
| workflow contracts — what each must do and must not | `github-actions.md` | The reader is reviewing a workflow. Owns template fidelity, since that is a workflow-review concern. |
| PR openers | `github-actions.md` | It is a workflow contract. `github-setup.md` owns only the *token* the opener needs. |
| who merges, merge under a red check, and tracing before naming a root cause | `discipline.md` | Two behavioural rules with no artefact of their own. Everything about *format* left for `commits.md`; ruleset config is `github-setup.md`. |
| test harness prerequisites, mocking | `testing.md` | The reader is writing a test. `scaffold.md` lists the files and links here for why. |
| what every module of the package shares — file structure, entry setup and unload, typing — and the deprecated APIs no topic file below owns | `patterns.md` | The reader is writing code in `custom_components/` that no topic file below covers, or code any of them covers, since every module is laid out, set up and typed this way: pattern → rule → copyable snippet. Other files cite it; none restate it. |
| config, options, reauth and reconfigure flows, config entry migration | `config-flows.md` | The reader is writing a flow or migrating a stored entry. Other files cite it; none restate it. |
| entity platforms, entities and their devices, the images an integration serves, units, diagnostics, and the deprecations of entity-platform APIs | `entities.md` | The reader is writing an entity platform. Other files cite it; none restate it. |
| fetching data — the coordinator, push, a dropped connection, an unexpected reply, a blocking call — and logging | `fetching-data.md` | The reader is writing how the integration gets its data. Other files cite it; none restate it. |
| custom services, `services.yaml` and their translations, integration-global registration | `services.md` | The reader is registering an action. Other files cite it; none restate it. |
| building a panel-serving integration — registration, the committed bundle, staleness, the frontend pin, websocket backing | `panels.md` | The reader is building or fixing a panel integration. `services.md` states the general async-setup race rule and points here for the panel code. |
| quality scale rules and evidence | `quality-scale.md` | The reader is claiming a tier. |
| Dependabot: ecosystems, grouping, floors, exemption | `dependabot.md` | The reader is configuring or debugging Dependabot. `versioning.md` and `github-setup.md` link. |
| scaffolding: what to ask, what to generate | `scaffold.md` | The reader is starting a repo. |
| `manifest.json` — its keys and what each requires | `scaffold.md` | The manifest is written at scaffold time and its rules do not change after; a later key change reads the same step. `patterns.md` and `SKILL.md`'s Manifest row point here. |
| `manifest.json` key order | `scaffold.md`, the key-order row of *Step 4: Write `manifest.json`* | It is one more rule about the manifest, which `scaffold.md` owns. `lint.md` checks it and points there. |
| the lint and quality check — running ruff, mypy and the rest of what CI runs, and checking that `quality_scale.yaml` exists and the key order holds | `lint.md` | The reader is checking existing code before a commit or a review. It owns the run and the check, and the two ways a finding is kept on purpose — a `# noqa` and the fence round an aligned table; the rules it checks stay with their owners. `scaffold.md`, `patterns.md`, `config-flows.md`, `github-actions.md` and `audit.md` point here. |
| audit procedure — the judgement items | `audit.md` | The reader is auditing. Owns no facts of its own; it cites the owners. |
| the skill's freshness — the values it copies from outside itself, each with its capture date, re-derivation command, the files holding a copy, and the check that keeps them in step | `freshness.md` | The reader is asking whether the skill is still current. A task file cites the row; a file that must hold the value is listed as its consumer. |
| how a panel looks — type scale, theme tokens, spacing, touch targets, disclosure | `panel-design.md` | The reader is changing a panel's CSS or markup. `panels.md` and `SKILL.md`'s Panel design row point here; it points at `panels.md` for the bundle. |

## Conflicts found, and how each was resolved

| Topic | Split | Resolution |
|---|---|---|
| panel | `panels.md` 28 · `patterns.md` 23, counted before `patterns.md` was split | panels.md owns delivery; the parallel-setup race, `patterns.md`'s share then, is `services.md`'s now, and only that |
| Dependabot | 4 files, 8/8/7/3 | dependabot.md owns; the other three link |
| merge rule | `discipline.md` 6 · `github-setup.md` 6 | discipline.md owns the rule; github-setup.md owns the ruleset config |
| commit subjects | `commits.md` 10 · `discipline.md` 7 | commits.md owns format; discipline.md owns behaviour |
| labels | `versioning.md` 16 · `github-actions.md` 8 | versioning.md owns the mapping; github-actions.md owns the job that applies it |
| test harness | `testing.md` 10 · `scaffold.md` 5 | testing.md owns; scaffold.md lists the files and links |

## Why not enforce this with a checker

Tried, reverted. A phrase deny-list is unbounded — "bumped manually" slipped past a list
containing "bump the manifest". Ownership-by-keyword flags legitimate mentions and cannot
tell a restatement from a pointer without reading. The hierarchy is a decision to be
applied by whoever edits, checked in review, not a regex.
