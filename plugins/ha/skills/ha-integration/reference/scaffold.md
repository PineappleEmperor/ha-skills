# Scaffolding an integration

Scope: a new integration repository, from the first question to its GitHub settings, and `manifest.json`.

**Core rule:** every file is copied from its source or written from the Step 1 answers — never
from memory.

## Contents

1. The scaffold
2. Step 1: Ask the user the eleven questions below
3. Step 2: Put the folder under git and on GitHub
4. Step 3: Write the integration package
5. Step 4: Write `manifest.json`
6. Step 5: Add the brand images to `brand/`
7. Step 6: Copy the config and CI files
8. Step 7: Write the files no template carries
9. Step 8: Run the checks and fix the code
10. Step 9: Commit and push `main`
11. Step 10: Apply the GitHub settings
12. Cases
13. The Marketplace refuses the install — Step 7
14. `HACS validation` is red — Step 9
15. The integration goes into the default catalog — Step 10

## The scaffold

### Step 1: Ask the user the eleven questions below

All at once, before anything is written.

| # | Requirement | Answer | Default |
|---|---|---|---|
| 1 | domain | snake_case, e.g. `my_device` | — |
| 2 | friendly name | e.g. `My Device` | — |
| 3 | description | one sentence | — |
| 4 | IoT class | one of the `iot_class` values in Step 4 | — |
| 5 | data model | polling, via `DataUpdateCoordinator` · push, via a subscription | — |
| 6 | auth model | none · API key · OAuth · username and password | — |
| 7 | platforms | the entity platforms it provides — sensor, switch, light, button, notify, … | — |
| 8 | licence | the full text goes in `LICENSE` | MIT |
| 9 | version | — | `0.1.0` |
| 10 | repository | its name on GitHub; an existing folder is renamed to match | the existing folder's name |
| 11 | categories | what the integration is for, in the form the `categories` row of Step 4 gives, e.g. `energy.ev_charging` | — |

**Timing:** settle the domain before Step 2. It names the `custom_components/<domain>/`
folder and the manifest's `domain` key, and every config entry is stored under it.

### Step 2: Put the folder under git and on GitHub

| Scenario | Choice |
|---|---|
| the user already has a folder | work in it, renamed to the Step 1 repository name if the two differ; `git init -b main` if it is not a repository yet |
| no folder yet | `mkdir <repository>`, then `git init -b main` inside it |
| no GitHub repository yet | `gh repo create <repository> --public --description "<the Step 1 description>" --source . --remote origin`, from inside the folder; on the gate path nothing, since Step 10 creates it |
| an empty GitHub repository already exists, with no ruleset on `main` | `git remote add origin <its URL>` |

### Step 3: Write the integration package

Under `custom_components/<domain>/`. What goes inside each file is `reference/patterns.md`,
with the config flow in `reference/config-flows.md`, the platforms in `reference/entities.md`,
the coordinator in `reference/fetching-data.md` and the actions in `reference/services.md`.

| File | Holds | When |
|---|---|---|
| `__init__.py` | entry setup and unload | always |
| `config_flow.py` | the config flow | always |
| `const.py` | the domain and the constants | always |
| `manifest.json` | the manifest — Step 4 | always |
| `translations/en.json` | every string the integration shows — flows, entities, actions, exceptions — *`services.yaml` + `translations/en.json` — Step 1* in `reference/services.md` | always |
| `quality_scale.yaml` | the tier ledger — `reference/quality-scale.md` | always |
| `diagnostics.py` | the diagnostics download — *Diagnostics platform — Step 1* in `reference/entities.md` | always |
| `<platform>.py` | one per platform chosen in Step 1 | always |
| `brand/` | the brand images — Step 5 | always |
| `icons.json` | action icons, `{"services": {"my_action": {"service": "mdi:icon"}}}` | the integration registers an action |
| `services.yaml` | each action's fields — *`services.yaml` + `translations/en.json` — Step 1* in `reference/services.md` | the integration registers its own action, where no standard one fits |
| `api.py`, `coordinator.py`, `models.py`, `entity.py`, `helpers.py` | what *Step 1: Lay out the files by responsibility* in `reference/patterns.md` gives each | as that step says |

**Docstrings and comments in every generated module:**

| Rule | Value |
|---|---|
| module docstring | on every file; the only docstring that may run to several lines, and the place a file-level constraint is explained |
| public function and class docstrings | one line; what the audit checks and what it leaves to you is *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md |
| inline comments | only where the code does not show why |

### Step 4: Write `manifest.json`

```json
{
  "domain": "my_device",
  "name": "My Device",
  "categories": ["energy.ev_charging"],
  "codeowners": ["@username"],
  "config_flow": true,
  "dependencies": [],
  "documentation": "https://github.com/username/repo",
  "integration_type": "device",
  "iot_class": "local_push",
  "issue_tracker": "https://github.com/username/repo/issues",
  "requirements": [],
  "version": "0.1.0"
}
```

| Rule | Value |
|---|---|
| where each rule below was read | https://contributors.home-assistant.io/core/integrations/manifest/; beyond the page, `script/hassfest/manifest.py` in core at the `.0` tag of the release row's value and `custom_components/hacs/utils/validate.py` in hacs/integration at the HACS validation row's revision, both rows in `reference/freshness.md` |
| key order | `domain`, `name`, then every other key alphabetically, as above; hassfest fails any other order — `sort_manifest` in `script/hassfest/manifest.py` |
| `domain`, `name` | required; the domain is the directory name and never changes |
| `version` | required for a custom integration — hassfest and HACS both fail its absence, and the Marketplace refuses to install an integration without one the loader accepts, https://contributors.home-assistant.io/marketplace/guides/integrations/index.md; a version AwesomeVersion reads as CalVer, SemVer, SimpleVer, BuildVer or PEP 440, the five forms hassfest's `verify_version` accepts; what sets it at release is `reference/versioning.md` |
| `documentation` | required; `https`, and not under `www.home-assistant.io/integrations/`, which hassfest reserves for core |
| `codeowners` | required by hassfest and HACS — at least your own GitHub username |
| `issue_tracker` | required by HACS's `integration_manifest` check |
| `iot_class` | required — `assumed_state` · `calculated` · `cloud_polling` · `cloud_push` · `local_polling` · `local_push` |
| `integration_type` | `device` · `hub` · `service` · `entity` · `hardware` · `helper` · `system`; absent means `hub`, so set it; `virtual` is core-only |
| `categories` | optional for a custom integration, and set from the Step 1 answer; one to three values, each `<category>` or `<category>.<subcategory>` from https://contributors.home-assistant.io/core/integrations/categories/index.md, the primary one first; hassfest fails an empty list, a fourth value, a duplicate, a category listed beside one of its own subcategories, or the key on an `entity` or `system` integration, and only warns on an unknown category, so a category core renames never fails the build — the `categories` key of `INTEGRATION_MANIFEST_SCHEMA`, and `validate_categories`, in `script/hassfest/manifest.py`; what the HACS action checks is the `integration_categories` row of *`HACS validation` is red — Step 9* |
| `connectivity` | optional; the protocols the integration reaches its devices or service by, each a key of `integration_connectivity` in core's `homeassistant/components/homeassistant/strings.json`, `zigbee` or `cloud` say; hassfest fails an empty list, a duplicate, or the key on an `entity` or `system` integration, and only warns on an unknown value for a custom integration — the `connectivity` key of `INTEGRATION_MANIFEST_SCHEMA`, and `validate_connectivity`, in `script/hassfest/manifest.py`; the HACS action does not check it |
| `config_flow` | `true`, and `config_flow.py` must exist |
| `single_config_entry` | `true` when the integration supports one config entry only; otherwise omit it and meet the `unique-config-entry` rule, `reference/quality-scale.md` |
| `requirements` | pip requirement strings, `aiohue==1.9.1`; only libraries core's own `requirements.txt` does not already carry |
| `loggers` | the names the requirements pass to `getLogger` |
| `dependencies` | integrations that must be set up before this one, built-in or custom — `mqtt` goes here when the integration needs the client |
| `after_dependencies` | integrations set up first only when they are configured; their requirements are installed either way |
| `quality_scale` | *Step 4: Claim the tier in the manifest only once it is fully met* in `reference/quality-scale.md` |
| `zeroconf`, `ssdp`, `bluetooth`, `dhcp`, `usb` | a list of discovery matchers, whose shapes are on the manifest page under each key; the config flow gains the step of that name |
| `lorawan` | from 2026.11.0, a list of discovery matchers, each a pair of a stack and the brand ID the network server uses for the vendor, `[["chirpstack", 744], ["tts", "sensecap"]]`; it needs `config_flow` `true` and `lorawan` in `dependencies`, and a match starts the flow's `integration_discovery` step — `LORAWAN_SCHEMA`, `LORAWAN_MANIFEST_SCHEMA` and `async_get_lorawan` in core's `homeassistant/loader.py`, and `_discover` in `homeassistant/components/lorawan/connection.py`, at the `.0` tag of the release row in `reference/freshness.md`; the floor, core at the `2026.10.0` tag, which has neither the matcher nor the `lorawan` integration |
| `homekit` | `{"models": [...]}`, the model-name prefixes to match; the flow gains a `homekit` step |
| `mqtt` | the discovery topics to subscribe to; the flow gains an `mqtt` step |

### Step 5: Add the brand images to `brand/`

Into `custom_components/<domain>/brand/`. The image rules were read from the brands README at
the brand row's revision in `reference/freshness.md`; the fallbacks are core's, below.

**Ship `icon.png`.** It is the only file HACS gates on; the serving layer falls back for the
rest.

| Rule | Value |
|---|---|
| served by | the Brands Proxy API, from HA 2026.3.0 |
| `home-assistant/brands` `custom_integrations/` | legacy; a PR adding one is auto-closed |
| a local `brand/` file | takes precedence over the same file in the brands repository |
| if the integration is later curated into core | delete `brand/` and open a brands-repository PR instead (from 2026-12-01 core no longer accepts new-integration PRs; new integrations publish to the Home Assistant Marketplace — https://contributors.home-assistant.io/blog/2026/12/01/new-integrations-go-to-the-marketplace/) |
| before install | the Marketplace shows the `brand/` images of the latest release of every integration in the catalog, so ship `brand/icon.png` in every release; an entry for the domain in `home-assistant/brands` wins over them — https://contributors.home-assistant.io/marketplace/guides/integrations/index.md, and `BrandsMarketplaceView.get` in core's `homeassistant/components/brands/__init__.py`, at the `.0` tag of the release row in `reference/freshness.md` |

**Which files to ship:**

| File | Holds | When |
|---|---|---|
| `icon.png` | exactly 256×256 | always |
| `icon@2x.png` | exactly 512×512 | always |
| `logo.png` | shortest side 128–256, 256 preferred | the logo is a different image from the icon |
| `logo@2x.png` | shortest side 256–512, 512 preferred | as `logo.png` |
| `dark_icon.png`, `dark_icon@2x.png` | as the icons | the icon is unreadable on a dark ground |
| `dark_logo.png`, `dark_logo@2x.png` | as the logos | the logo is unreadable on a dark ground |

**What an absent file serves instead, tried in order — `IMAGE_FALLBACKS` in core's `homeassistant/components/brands/const.py`, and past the chain `BrandsIntegrationView.get` in `__init__.py` beside it, at the `.0` tag of the release row in `reference/freshness.md`:**

- `logo.png` → `icon.png`
- `icon@2x.png` → `icon.png`
- `logo@2x.png` → `logo.png` → `icon.png`
- `dark_icon.png` → `icon.png`
- `dark_logo.png` → `dark_icon.png` → `logo.png` → `icon.png`
- `dark_icon@2x.png` → `icon@2x.png` → `icon.png`
- `dark_logo@2x.png` → `dark_icon@2x.png` → `logo@2x.png` → `logo.png` → `icon.png`

| Scenario | Choice |
|---|---|
| nothing in the chain | the brands CDN's copy |
| nothing on the CDN either, requested with `?placeholder=no` | 404 |
| nothing on the CDN either, requested without it | a generic placeholder |

**Rules every file must meet:**

- PNG; compressed and optimised, lossless preferred, interlaced preferred, transparent preferred.
- The unprefixed file is the one optimised for a white ground; the dark-optimised one takes the `dark_` prefix.
- Trimmed to the subject — no border, no transparent padding.
- Icons are 1:1 at exactly 256 and 512, not a range.
- Logos respect the brand's own aspect ratio; landscape is preferred, the shortest-side band is the only hard rule.
- A brand's marks are its owner's, used for identification only and implying no endorsement.

| anti-pattern | use instead | why (one clause) | reference |
|---|---|---|---|
| duplicating the icon at `logo.png` | ship only the icons | `icon.png` already serves that slot | *Using the same image for logo & icon* in the brands README |
| padding a mark into a landscape canvas | trim, and ship it square | no rule requires a logo aspect ratio | *Image specification* and *Logo image requirements* in the brands README |
| honouring a brand's clear-space guideline inside the PNG | trim, and let Home Assistant space it | that guideline governs placement in a UI, not the asset | *Image specification* in the brands README |
| omitting `icon@2x.png` because the 1× is served | ship it | a HiDPI client renders 256px where it asked for 512 | `IMAGE_FALLBACKS` in core's `homeassistant/components/brands/const.py`, at the `.0` tag of the release row in `reference/freshness.md`, and *Icon image requirements* in the brands README |
| dressing an integration up as an official one | your own mark | it is what the no-HA-branding rule protects against | *Image specification* in the brands README |
| deriving a new mark from a brand's artwork | reproduce theirs, and meet any published usage terms | identification is the only permitted use | *Trademark Legal Notices* in the brands README |

**Where the images come from.** Every size is scaled *down* from one master, so the set is
consistent and nothing is upscaled.

1. The brand's own vector — a press kit's EPS/PDF/SVG.
2. Their largest raster, composed from the crispest part: a 256×256 icon scaled down beats the same mark cropped out of a 512×157 lockup.
3. Generated.

| Rule | Value |
|---|---|
| rasterising a vector | `cairosvg`, or `convert -background none -density 144 in.svg out.png` — ImageMagick's MSVG renderer botches text |
| anything generated | drawn from named constants in a committed script, never hand-edited, with a `docs/brand.md` saying what the constants mean, so the set regenerates at a new size or colour |
| a brand with no usable artwork | a generated mark in the brand's sampled colours, replaced when the vendor supplies one |
| a pixel-display device render | a nearest-neighbour upscale of the byte-faithful preview (`render_layout_png(..., scale=N)`), never a photo |
| a device screenshot's black ground | the device, not a missing alpha channel — and not the padding the trim rule forbids |

| Scenario | Choice |
|---|---|
| the `logo`, which renders large — the integration page, the Marketplace | a busy or detailed screen, which reads well at that size |
| the `icon`, which renders small — ~48px in the integrations list | a simple, low-detail screen; fine detail turns to mush |

### Step 6: Copy the config and CI files

Copy every file in the table under *Step 2: Take each file from its source* in
`reference/github-actions.md`, except `CLAUDE.md`, which is Step 7. Resolve each caller's pin
as *Step 3: Resolve each caller's pin* in `reference/github-actions.md` says. The root files
among them:

| File | Holds |
|---|---|
| `pyproject.toml` | HA core's ruff rule set adapted for a custom integration — `google` docstrings, HA's Python floor, no `from __future__ import annotations` — and the `asyncio_mode = "auto"` without which no async test runs |
| `mypy.ini` | the general section of HA core's mypy config — keep `python_version` in `[mypy]`, since it is what the audit's version comparison reads from this file — *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md |
| `requirements.test.txt` | the pinned test harness — why the pin matters is *Step 4: Keep the harness pin and the Python floor in lockstep* in `reference/testing.md` |
| `tests/__init__.py`, `tests/ruff.toml` | the `tests/` package CI requires, and core's ruff rules for tests — *Testing — prerequisites before any of the rules below apply* in `reference/testing.md` |
| `.gitignore` | the paths git must never track |
| `ruleset.json` | the branch ruleset — what it requires is `reference/github-setup.md` |
| `actions-policy.json` | the Actions policy — what it allows is *Step 1: Copy `templates/actions-policy.json` to the repo root* in `reference/github-setup.md` |
| `.githooks/commit-msg` | the Conventional Commit check — *Step 1: Install the `commit-msg` hook* in `reference/commits.md`; `chmod +x` |
| `.pre-commit-config.yaml` | the local hooks: ruff, codespell, `check-json`, a guard on `main`, yamllint and prettier |
| `.yamllint`, `.prettierrc.js`, `.prettierignore` | the configs yamllint and prettier read |
| `.githooks/pre-commit` | the wrapper that runs the local hooks on commit — the snippet below; `chmod +x` |

| Rule | Value |
|---|---|
| changing a copy | only as *Step 4: Apply only the sanctioned adaptations* in `reference/github-actions.md` allows; a new repository applies only its two panel rows, and only when it serves a panel |
| `.github/dependabot.yml` | copied; what it carries and what turns it on is *Step 1: Write `.github/dependabot.yml`* in `reference/dependabot.md` |
| a copy that relaxes `pyproject.toml`'s ruff or pytest tables | drift |
| enabling the commit hook | the `core.hooksPath` setting the `CLAUDE.md` snippet in Step 7 gives; in this clone it is set at Step 10, after the first commit, which the guard on `main` would otherwise refuse |
| enabling the local hooks | `pip install prek==<version>`, at the version the mypy and ruff row of `reference/freshness.md` names — prek is the tool core runs its own hooks with; the same `core.hooksPath` setting runs the wrapper |
| what prettier leaves alone | Markdown, as core leaves it; and `.github/`, `ruleset.json`, `actions-policy.json` and a built panel bundle, so a copied or built file stays identical to its source |
| omitting `.gitignore` | a local `pytest` plus a `git add -A` tracks `.pyc` files, which *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md, fails a repository for |
| `panel-bundle.yml` and `frontend/` | only an integration that serves a panel — `reference/panels.md` |
| a file left out | its own audit failure on the first CI run; not so `actions-policy.json`, which the audit does not check |

**`.githooks/pre-commit`**

```sh
#!/bin/sh
if ! command -v prek >/dev/null 2>&1; then
  echo "prek is not installed: pip install prek" >&2
  exit 1
fi
exec prek run
```

| anti-pattern | use instead | why (one clause) | reference |
|---|---|---|---|
| running the local hooks with `pre-commit run` | `prek run`, which reads the same `.pre-commit-config.yaml` | pre-commit strips `GIT_CONFIG_PARAMETERS` from git's environment, so behind a proxy whose login travels there it cannot fetch a hook repository | `no_git_env` in pre-commit's `pre_commit/git.py`, 3.6.2; core pins `prek` in `requirements_test.txt` at the `.0` tag of the release row in `reference/freshness.md` |
| running `prek install` | leave `core.hooksPath` pointing at `.githooks` | it honours a `core.hooksPath` set in the repository, so it moves the tracked `.githooks/pre-commit` aside and writes its own hook in its place | `install` and `install_hook_script` in prek's `crates/prek/src/cli/install.rs`, at the prek version the mypy and ruff row of `reference/freshness.md` names |

**Symptom:** a commit in a Claude Code sandbox fails on `git fetch` of a hook repository with
`Proxy CONNECT aborted`, which reads as a network fault; the cause is pre-commit, and
`prek run` fetches the same repository through the same proxy.

| what | lands in | do now | do then |
|---|---|---|---|
| the audit fails a repository whose `.githooks/pre-commit` does not run `prek run` | ha-integration-ci v4.0.0 — *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md | copy the wrapper above | nothing |

### Step 7: Write the files no template carries

| File | Holds | Taken from |
|---|---|---|
| `CLAUDE.md` | the per-repo rule that a session invokes this skill before touching integration code, and the hooks setting | the snippet below |
| `hacs.json` | the HACS manifest | the shape below |
| `README.md` | the project readme, carrying the AI-assistance note and the two My links below | — |
| `LICENSE` | the full text of the Step 1 licence | the licence's own text |
| `tests/` | one test file per module under test | `reference/testing.md` |

| Rule | Value |
|---|---|
| where the skill-invocation rule lives | the repository's own `CLAUDE.md` (and optional path-scoped `.claude/rules/ha-integration.md` from `templates/`), never a user's global config |
| install text and My link badges in `README.md` | between `<!-- ha-marketplace:exclude-start -->` and `<!-- ha-marketplace:exclude-end -->`, which from 2026.12 the Marketplace leaves out of the repository's page, where its own install button stands in — https://contributors.home-assistant.io/marketplace/reference/repository-structure/index.md |

**Symptom:** a missing or paraphrased licence fails HACS validation with `The repository
license could not be identified (SPDX: NOASSERTION)`; HACS asks for one GitHub can identify
by SPDX, so only the licence's real text resolves it.

**`CLAUDE.md` — the AI-session rule and the hooks setting**

```markdown
## AI sessions
Before writing or modifying integration code (config flow, platforms, manifest,
websocket, services…), invoke the `ha-integration` skill. Re-invoke it after any
`/compact`, since compaction can drop the skill's guidance from context.

## Git hooks
Run `git config core.hooksPath .githooks` once in every clone.
```

**`README.md` — the AI-assistance note**, as a GitHub `> [!NOTE]` admonition, the skill name
linked to its public repository:

```markdown
> [!NOTE]
> **AI assistance:** I'm a programmer; this project is built with AI (Claude, via Claude Code) for implementation, code review, and QA — under human direction, guided by my [`ha-integration`](https://github.com/PineappleEmperor/ha-skills) skill. Architecture and final review are mine; every change is human-reviewed before it merges.
```

**`README.md` — the two My links**, each opening the reader's own Home Assistant:

```markdown
<!-- ha-marketplace:exclude-start -->
[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=<owner>&repository=<repository>&category=integration)

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=<domain>)
<!-- ha-marketplace:exclude-end -->
```

| Rule | Value |
|---|---|
| where each row was read | `redirect.json` in `home-assistant/my.home-assistant.io`, https://raw.githubusercontent.com/home-assistant/my.home-assistant.io/main/redirect.json, and https://contributors.home-assistant.io/marketplace/guides/catalog/index.md |
| `hacs_repository` | the link the snippet uses: it opens the repository in HACS before 2026.11 and in the Marketplace from 2026.11, so it reaches users on either side of that release |
| `marketplace_repository` | from 2026.11: opens the repository in the Marketplace, and offers to add it as a custom repository when the Marketplace does not know it and the link names its `category`; switch the link and its badge to it once the `homeassistant` key of `hacs.json` is 2026.11.0 or later |
| `config_flow_start` | starts the integration's config flow, once the integration is installed |

**`hacs.json`**

```json
{"name": "My Integration", "content_in_root": false, "zip_release": true, "filename": "<domain>.zip"}
```

| Rule | Value |
|---|---|
| `name` | required in every `hacs.json` |
| every key | one of the ten keys HACS's `hacsjson` check accepts — `content_in_root`, `country`, `filename`, `hacs`, `hide_default_branch`, `homeassistant`, `name`, `persistent_directory`, `render_readme`, `zip_release`; anything else fails it |
| `homeassistant` | the oldest HA you actually test, never a floor copied from an example, and on ha-integration-ci v5 never below the compatibility floor of the return row of *Step 3: Wire the entry setup and unload* in `reference/patterns.md`: the pylint rules hold the code to that floor, while `version_sync.py` passes either harness whatever Home Assistant it brings — `version_sync.py` under *What the audit checks now* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md; in a release's `hacs.json`, it keeps that release from users on an older Home Assistant, whom the Marketplace offers earlier releases instead, and a `b0` suffix, `2026.11.0b0`, admits that release's betas; checked only for a repository with releases — https://contributors.home-assistant.io/marketplace/guides/releases/index.md, https://contributors.home-assistant.io/marketplace/reference/hacs-json/index.md |
| `zip_release` | makes the Marketplace, and HACS before 2026.11, download the release **asset** `filename` names and extract it into the integration folder, rather than the tag's source archive, so it requires the `release.yml` caller — https://contributors.home-assistant.io/marketplace/guides/releases/index.md |
| `filename` | the name `release.yml` attaches — *The three workflows* in ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md |
| dropping `zip_release` and `filename` | only to have the Marketplace install the tag's source archive instead |
| where it is read | the repository root, by the Marketplace, for every version it installs; it cannot install or update a repository without it, so keep `hacs.json` at the root of every release — https://contributors.home-assistant.io/marketplace/reference/hacs-json/index.md |
| `hacs` | read by the Marketplace, never compared — the same page |
| a key of the wrong type | the Marketplace leaves it out and logs a warning, and ignores `country`, `render_readme` and any other key it does not read; the `hacsjson` check still holds every repository to the ten keys — the same page |

**Symptom:** a `zip_release` release with no attached zip fails the Marketplace install with
`Could not install <repository>. Check the Home Assistant logs for details.`, and the log reads
`<the asset> was not downloaded.` — `install_checks_failed` and `file_not_downloaded` in core's
`homeassistant/components/marketplace/strings.json`, at the `.0` tag of the release row in `reference/freshness.md`.

> **Note:** the tag is the version, not the committed manifest — `reference/versioning.md`.
> What patches the manifest is `release.yml` under *Implementation notes* in
> ha-integration-ci's README, https://raw.githubusercontent.com/PineappleEmperor/ha-integration-ci/main/README.md.

### Step 8: Run the checks and fix the code

Run every step of `reference/lint.md`, before the first commit.

| Rule | Value |
|---|---|
| a finding | fixed in the code, to the rule `reference/patterns.md`, `reference/config-flows.md`, `reference/entities.md`, `reference/fetching-data.md` or `reference/services.md` gives for it, or `reference/testing.md` for a test |
| relaxing a copied config to get past a finding | drift — Step 6 |

### Step 9: Commit and push `main`

Commit everything, with a subject in the form *Step 2: Write the subject in the Conventional
Commits form* in `reference/commits.md` gives, then:

| Scenario | Choice |
|---|---|
| plain path | `git push -u origin main` |
| gate path | no push: `main` goes up in Step 10's `gitgatesetup` run, as the `bundle` |

### Step 10: Apply the GitHub settings

1. Create the release token, as *Step 1: Generate a fine-grained PAT* in `reference/github-setup.md` says.
2. Apply the settings by the row for the session's path:

| Scenario | Choice |
|---|---|
| gate path | `git-gate:repo_setup` with the Step 1 description, then the user's `gitgatesetup <id>` run, as *Step 2: Apply the ruleset once, or run `scripts/bootstrap_repo.sh`* in `reference/github-setup.md` says; the user adds the token as *Step 2: Store it as the `RELEASE_TOKEN` repository secret* in `reference/github-setup.md` says |
| plain path | from the repo root, `bash scripts/bootstrap_repo.sh "<the Step 1 description>"`, pasting the token when it asks; fix anything it reports as missing or not done and run it again, then re-run the `HACS Validation` workflow from the Actions tab, since the Step 9 push ran it before these settings existed |

**Timing:** after Step 9 — the ruleset's required checks apply even to the push that creates
`main`, so a ruleset applied before that push refuses it.

## Cases

### The Marketplace refuses the install — Step 7

The Marketplace checks a repository before an install and again after writing the files,
which it puts back when a check fails. The checks below are the ones no other step covers.

| Rule | Value |
|---|---|
| where each row was read | https://contributors.home-assistant.io/marketplace/reference/validation/index.md and https://contributors.home-assistant.io/marketplace/guides/integrations/index.md; the checks themselves, core's `homeassistant/components/marketplace/repositories/`, at the `.0` tag of the release row in `reference/freshness.md` |

| Check | What's needed | Where to fix |
|---|---|---|
| owner of the domain | no other installed repository has the same `domain` | Step 4 |
| replaces a built-in integration | a `domain` no core integration uses; one that does needs the user to confirm the install | Step 4 |
| loadable manifest | after writing, the installed `manifest.json` names the repository's own `domain` | Step 4 |
| download size | the download, or the ZIP unpacked, at most 100 MiB and 50,000 files | the integration folder, Step 3, or the release zip |
| archived or removed | the repository is not archived; most repositories the catalog removed cannot be installed either | GitHub repo settings, or *The integration goes into the default catalog — Step 10* |

### `HACS validation` is red — Step 9

Each `hacs/action` check below is ignorable via its `ignore:` input; how the scaffold's workflow
sets it is the `hacs-validate.yml` row under *Step 2: Take each file from its source* in
`reference/github-actions.md`. Listing in `hacs/default` requires the action to pass with no
errors **and no ignores**, so every check that runs on an integration must pass.

| Check | What's needed | Where to fix |
|---|---|---|
| `archived` | the repository is not archived | GitHub repo settings |
| `brands` | `brand/icon.png` present, else the domain listed under `custom_integrations/` in `home-assistant/brands` | Step 5 |
| `description` | the repository has a description | Step 10, or GitHub repo settings → About |
| `hacsjson` | `hacs.json` exists, carries `name`, holds no key beyond the ten Step 7 lists, and names a `filename` whenever `zip_release` is set | Step 7 |
| `images` | nothing on an integration — it runs on plugins and themes only | — |
| `information` | `README.md` exists | Step 7 |
| `integration_categories` | `categories` in `manifest.json`, when present, is one to three known categories with no duplicates; a missing key only warns | Step 4 |
| `integration_manifest` | `manifest.json` carrying `domain`, `name`, `version`, `documentation`, `issue_tracker` and `codeowners` | Step 4 |
| `issues` | the Issues tab is enabled | Step 10, or GitHub repo settings → Features |
| `topics` | the repository has at least one topic | Step 10, or GitHub repo settings → About |
| `license` | a `LICENSE` GitHub identifies by SPDX as an OSI-approved licence, per Step 1 | Step 7 |

> **Note:** on a pull request from a fork, `archived`, `description`, `issues`, `topics` and
> `license` do not run, so only the other five checks do; the push to `main` and the nightly
> run carry all ten.

### The integration goes into the default catalog — Step 10

**Timing:** after Step 10, once every row of *`HACS validation` is red — Step 9* and hassfest
pass, and a full GitHub release is published — a tag alone does not count.

| Rule | Value |
|---|---|
| where each row was read | https://contributors.home-assistant.io/marketplace/guides/catalog/index.md, and https://contributors.home-assistant.io/marketplace/how-it-works/index.md |
| the catalog | the `hacs/default` repository, which HACS and the Marketplace both read |
| an integration outside it | still added by anyone from its My link, Step 7, as a custom repository, which needs a GitHub connection in the Marketplace |
| refused outright | an integration that replaces a core one, or exists only to test a core integration's alpha or beta |
| the pull request | from a fork of `hacs/default`, on a branch off `master`, opened from a personal account rather than an organisation so the HACS team can edit it |
| the change | `owner/repository` in the `integration` file, a JSON list, in alphabetical order |
| its template | filled in completely: the checklist, a link to the latest release, and links to passing runs of the HACS action without `ignore` and of hassfest |
| closed without notice | an incomplete template, a statement that is not true, or a review requested from people |
| small problems | the pull request goes to draft; fix them, then mark it ready for review |
| the wait | months; the backlog is the open pull requests of `hacs/default`, oldest first |
| archiving the repository | the HACS team takes it out of the catalog; users who installed it keep it, get no more updates, and a repair tells them why |
| the catalog's Removed list | repositories no longer offered — abandoned, archived, breaking Home Assistant, stealing credentials or deleted; users who installed one get what the archiving row says |
| the catalog's Critical list | a harmful repository; the Marketplace uninstalls it from every Home Assistant that has it, at once, and restarts Home Assistant |
| deleting the repository later | first ask for its removal with the *Request for repository removal* issue template in `hacs/integration`; deleting one still in the catalog bars every future submission |

| Check | What's needed | Where to fix |
|---|---|---|
| Brands, Manifest, HACS validation, HACS manifest, Archived, Images, Repository | what the matching rows of *`HACS validation` is red — Step 9* need | that case |
| Releases | at least one release | `reference/versioning.md` |
| Owner | the submitter owns the repository, or is a major contributor | — |
| Lint | the catalog file the pull request changed is valid JSON, and sorted | the pull request |
