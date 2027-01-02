# Changelog

All notable changes to the **mischa-thisness** GitHub Profile README are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.12.3] - 2027-01-02

### Changed
- **Third Paper (`README.md`):** synced the shared `papers` block from `physproof-live/docs/shared/papers.md`, which now lists *What a proof checker does not check: an audit of our own Lean library* (Zenodo `10.5281/zenodo.25883744`).

## [1.12.2] - 2027-01-01

### Changed
- **Shared Papers & Archive Block (`README.md`):** synced the shared `papers` block from `physproof-live/docs/shared/papers.md` linking the [PhysProof Zenodo Community](https://zenodo.org/communities/physproof/).

## [1.12.1] - 2027-01-01

### Added
- **Zenodo Community Badge (`README.md`):** linked the [PhysProof Zenodo Community](https://zenodo.org/communities/physproof/) alongside the ORCID and Papers badges.

## [1.12.0] - 2027-01-01

### Added
- **Papers, Archive and ORCID iD (`README.md`):** Mischa's ORCID iD, the two preprints and the Zenodo DOIs of the four PhysProof repositories, with two badges and a link in the table of contents. The text says that the papers are not peer reviewed and that AI systems drafted them. It is copied from `physproof-live/docs/shared/papers.md` and checked like the authorship statement.

## [1.11.0] - 2026-12-27

### Added
- **Daily Refresh (`.github/workflows/refresh.yml`, `scripts/audit_profile.py --fix`):** writes the live figures into the texts and the graphics, and commits only if every check passes. It stops without a change when a source is missing or a figure falls by nine tenths or more.
- **Graphics (`docs/assets/figures.json`, `scripts/render_assets.py`):** figures with a live source come from one data file. Each graphic records the figures it was drawn from, and the audit compares them.

### Fixed
- **Audit (`scripts/audit_profile.py`):** three patterns stopped matching once the number beside the figure passed 999.

## [1.10.6] - 2026-12-27

### Fixed
- **Figures (`README.md`, `M-GEMINI.md`, `scripts/render_assets.py`, `docs/assets/`):** brought up to date with the live data of `physproof.thisness.us`, in the text and in the graphics. Two counts went down: `156` predictions (was `262`) and `72` refutations (was `97`).

### Added
- **Audit (`scripts/audit_profile.py`):** also checks the prediction count and the headlines graded `refutes`.
- **`treegen-native` (`README.md`):** listed among the public forks.
- **`CLAUDE.md`:** points Claude Code to `AGENTS.md`.

## [1.10.5] - 2026-12-24

### Fixed
- **Figures (`README.md`, `M-GEMINI.md`, `scripts/render_assets.py`, `docs/assets/`):** brought up to date with the PhysProof repositories and `antigravity-plugins`, in the text and in the graphics. A count of CI-gated theorems without a live source is gone.
- **Hardware Wording:** "verified silicon" and "verified RISC-V operating systems" now say that the proofs are about Lean models. The old section link still works.

### Added
- **Authorship:** the statement that the PhysProof repositories share, which also names Claude.
- **Documentation Gate (`.github/workflows/docs.yml`, `docs/docs-gate.json`, `docs/CLAIMS.md`):** checks shared texts, strong words and links, and plants deliberate errors to test itself.
- **Licence (`LICENSE`, `README.md`):** this repository is now dedicated to the public domain under `CC0-1.0`. The projects it links to keep their own licences.

## [1.10.4] - 2026-12-23

### Removed
- **`physproof-live` Version Number (`README.md`, `docs/assets/ecosystem-map.png`, `scripts/audit_profile.py`):** It went out of date with every release of the site and failed the live audit, so the profile no longer states it. The graphic also now shows `69,672` audited declarations, as the README does.

## [1.10.3] - 2026-12-23

### Changed
- **Names of Non-Public Projects (`CHANGELOG.md`):** Older entries now describe these projects without naming them.

## [1.10.2] - 2026-12-23

### Fixed
- **`physproof-live` Version (`README.md`):** `v0.19.32`, which the live audit now reports.

## [1.10.1] - 2026-12-23

### Fixed
- **Hardware Wording (`README.md`, `M-GEMINI.md`):** The processor core is a Lean model, and the SKY130A tile is a separate demo layout that has not been fabricated. `yosys equiv` compares the Verilog with yosys's own synthesis, not with the layout. `stage0-lrat-check` does not use the validated LRAT routines. `Lrat0` mutants are `6/6`.

## [1.10.0] - 2026-12-23

### Removed
- **Projects Without a Public Repository & Retired Star List (`README.md`, `M-GEMINI.md`, `AGENTS.md`, `docs/assets/`):** Removed the text, badges, roadmap links, retired desktop Star List link, and graphics for projects whose repositories are no longer public, and synced live `PhysProof` audited declaration count (`69,672`). The profile now centers on the PhysProof stack and `antigravity-plugins`.

### Added
- **Dead Repository Link Check (`scripts/audit_profile.py`):** The live audit now fails if `README.md` or `M-GEMINI.md` links to one of this account's repositories that visitors cannot open.

## [1.9.3] - 2026-12-23

### Changed
- **Wider Live Audit (`scripts/audit_profile.py`, `.github/workflows/ci.yml`):** Replaced the three PhysProof count checks with a table of 42 figures, each compared with generated live data at every place `README.md` or `M-GEMINI.md` states it. Added `M-GEMINI.md` to the personal-information, archived-repository and figure checks. Added `--self-test`, which breaks each covered figure in turn and confirms that the audit fails.
- **Accurate Audit Claim (`M-GEMINI.md`):** Firewall 5 now says which figures the audit checks and which it does not, instead of claiming that it checks every metric.

## [1.9.2] - 2026-12-23

### Fixed
- **Forge Reproducer Command (`README.md`, `M-GEMINI.md`):** Added the missing `cd physproof-forge`; without it `python -m guards.guard_mutation` fails with `ModuleNotFoundError: No module named 'guards'`. Dropped the fixed mutant count and the unit-test claim from the command's comment, since the live suite has grown and this command runs only the mutation gate.

## [1.9.1] - 2026-12-23

### Changed
- **Live Figure Sync (`README.md`, `M-GEMINI.md`, `scripts/render_assets.py`, `docs/assets/`):** Updated every out-of-date figure and badge, and regenerated the three graphics.
  - `PhysProof`: `1,826 + 9,095 = 10,921` modules, `69,326` audited declarations, `119` graded headlines (`65` `whole`, `33` `clauses`, `1` `special_case`, `1` `conditional_on`, `19` `toy_model`), `192` tags, `10` root linters, `67` live / `56` retired axioms, `470` locked citations.
  - `physproof-live` `v0.19.30`: `127` browser proof closures (`84` `PhysProof` + `43` `physproof-system`), `14` Wasm cores, `23` MCP tools, `20` resources, `17`-repo source proxy.
  - `physproof-system`: `59` `.lean` files, `375` CI-gated theorems, `18` bare-metal crates.
  - `physproof-forge`: `227/227` guard mutants across `48` modules, `595` unit tests in `60` files, `29` campaign modules.
  - `antigravity-plugins`: `14` plugins, `16` MCP servers, `278` tools, `33` skills, `7` hook groups.

## [1.9.0] - 2026-12-20

### Added
- **Zero-Trust AI Engineering Case Study (`M-GEMINI.md`):** Published a 1-page hiring-manager and technical-reviewer engineering case study documenting the **M-Gemini** partnership model (asymmetric verification, exact human-vs-AI division of labor, 5 mechanical verification firewalls with `120+` CI-enforced adversarial mutants, and 30-second live verification reproducers), linked directly from the `README.md` opener.

### Changed
- **GitHub Stars List & Profile Refresh (`README.md`):** Updated the desktop cluster list link to the cleaned `03 · Native Desktop & MCP` (`03-native-desktop-mcp`) list after retiring empty legacy lists, completing the 6-repo pinned showcase (`antigravity-plugins` added as pin #6), and re-uploading all 7 refreshed 2× OpenGraph Social Previews.

## [1.8.0] - 2026-12-19

### Added
- **Upfront `M-Gemini` Team Attribution & Plain-English Opener (`README.md`, `AGENTS.md`, `docs/assets/`):** Added prominent upfront `M-Gemini` (**Mischa** + **Gemini** via Google Antigravity; AI strictly outside every formal verification TCB) attribution and a plain-English portfolio opener across `README.md`, `AGENTS.md`, and all three regenerated 2x OLED × Google Neon graphics (`hero-banner.png`, `social-preview.png`, `ecosystem-map.png`).

### Changed
- **Portfolio-Wide Live Metric & Asset Sync (`README.md`, `scripts/render_assets.py`, `docs/assets/`):**
  - Synced live telemetry badges, tables, and graphics to `PhysProof` (`10,873` modules, `102` headlines, `262` predictions, `Lean v4.37.0`), `physproof-system` (`50` `.lean` files, `12` bare-metal crates, `41/41` Wasm closures incl. `Lrat0`/`Stage0LratValidation`), `physproof-forge` (`231/231` stdlib tests across `28` files, `84/84` guard-mutation kills across `21` modules, `18` campaign modules), `physproof-live` (`v0.18.89`, `112` live `nanoda_lib 0.4.33` closures synced on `physproof.thisness.us/proofs.json`, `1,720`-record `tips.wasm`), and `antigravity-plugins` (`13` plugins, `15` MCP servers, `270` tools, `8` 1-word MCP Apps: `Cortex`, `Research`, `Council`, `Life`, `Command`, `Homelab`, `Bitflux`, `Bridge`).
  - Fixed Project `#6` link title to match its renamed roadmap.

## [1.7.1] - 2026-12-19

### Changed
- **Preserved Public Historical `PhysProof-early` & Synced `physproof-live` `v0.18.88` (`README.md`, `scripts/audit_profile.py`):** Added unarchived public historical research archive [`PhysProof-early`](https://github.com/mischa-thisness/PhysProof-early) under the PhysProof stack section, synced `physproof-live` metrics to `v0.18.88` (`16`-repo `?src=` proxy, 4-repo `TRUST-SCHEMA-v1`), and added `"lean-quantum-info"` to `LEGACY_RENAMED_REPOS` in `scripts/audit_profile.py`.

## [1.7.0] - 2026-12-19

### Changed
- **Consolidated `Verified Metal` into `PhysProof` (`README.md`, `AGENTS.md`, `scripts/audit_profile.py` — `CNL-20261220-BC75`):** Reorganized the profile from three principal programs to two (`PhysProof` — Dual-Substrate Formal Physics, Custom Open Silicon + Bare-Metal `physproof-system/metal/`, Forge & Observatory — and a Linux distribution), removed archived `verified-metal`, `metal.thisness.us`, and retired Project `#5` links, updated live `physproof-live` (`v0.18.87`, `13` Wasm cores, `112` browser proofs), and added `"verified-metal"` to `LEGACY_RENAMED_REPOS` in `scripts/audit_profile.py`.

## [1.6.0] - 2026-12-16

### Added
- **Desktop & Plugins Grand Roadmap & Live GitHub Pages Portals (`README.md`, `docs/assets/ecosystem-map.png`):** Linked public Project `#6`, the live static OLED 9-Pillar [`PhysProof` Roadmap Blueprint](https://mischa-thisness.github.io/PhysProof/), and the live 13-Plugin / 270-Tool [`antigravity-plugins` Schema Atlas](https://mischa-thisness.github.io/antigravity-plugins/).

### Changed
- **Desktop Utility Releases & 1-Word MCP Apps (`README.md`, `scripts/render_assets.py`, `scripts/audit_profile.py`):**
  - Renamed one desktop utility at its `v1.0.0` release (unified 4-pillar `Inputs · Displays · Sound · Room` plane across Windows 11, macOS, Linux, headless servers & Android, `20`-tool MCP) and added its old name to `LEGACY_RENAMED_REPOS` in `scripts/audit_profile.py`.
  - Updated two more desktop utilities to `v2.0.0` (canonical Android-to-Mesh home, pure 2-tab app, `18`-tool MCP) and `v1.5.0` (Android beacon consolidated).
  - Synced [`antigravity-plugins`](https://github.com/mischa-thisness/antigravity-plugins) to `v2.6.0` (`13` plugins, `16` MCP servers, `270` tools, `8` 1-word SEP-1865 MCP Apps: `Cortex`, `Research`, `Council`, `Life`, `Command`, `Messages`, `Homelab`, `Bitflux`; `pixel-bridge v2.0.0`; retired `beeper-bridge`).

## [1.5.0] - 2026-12-16

### Added
- **Active Public Forks Parity (`README.md`):** Added the 3 newly active public forks — [`aeneas`](https://github.com/mischa-thisness/aeneas) (`Lean v4.37.0` `ConstMap` compatibility fork for `physproof-system/os-aeneas`) and two Lean 4 tooling mirrors — bringing active public forks coverage to `12/12`.

### Changed
- **Full Portfolio Live Metrics & Toolchain Sync (`README.md`, `scripts/render_assets.py`, `docs/assets/ecosystem-map.png`):**
  - `PhysProof` (`Lean v4.36.0`): synced to `1,759` project + `9,095` audited Apache-2.0 vendored = `10,854` modules (`43,296` theorems), `66,881` audited declarations, `98` graded headlines (`whole=56`), `167` `PP-XXXX` tags (`PP-0001`–`PP-0229`), `9` root linters, `261` empirical predictions / `97` refutations (`407` locked citations), `41/41` `openai/math` unification cones, and Stratum-0 pure-`CIC_0` cell-probe (`PP-0210`–`PP-0211`).
  - `physproof-system` (`Lean v4.37.0`): synced to `325` CI-gated + `150` `SOC-014` pure-`CIC_0` `Cmos0` theorems (`1,579` core theorems), `17/17` killed hardware mutants (`11` RTL + `6` CMOS), `18` chain edges (`SOC-001`–`SOC-014`), and `39/39` 1T Wasm closures.
  - `physproof-forge`: synced to `150/150` stdlib unit tests, `69/69` guard-mutation CI kills across `16` modules, `--tier zero_axiom` NDJSON pins, SPDX clean-room firewall, and Waves 0–3 empirical campaigns (`C1`–`C5`).
  - `physproof-live` (`v0.18.61`): synced to `96` live `nanoda_lib 0.4.33` closures (`57` PhysProof + `39` system), `16`-tool Remote/WebMCP + `11` resources, `9`-panel `#lab` (incl. `#lab/silicon`), `119`-term Glossary, `972`-record `tips.wasm`, and Wheeler Turnstile Gaze (`U + ⊢`) brand mark.
  - `verified-metal` (`v0.3.0`), the Linux distribution (`99/99` workspace tests + chaos-soak suite `#6`), `antigravity-plugins` (`v2.5.0`: `14` plugins, `16` MCP servers, `286` tools, `Homelab v2.7`, `Cortex v2.6`, `Bitflux v2.0`, `Command Deck v2.3`), and two desktop utilities (`v1.6.0` and `v0.6.1`).

### Removed
- **Archived Repository Purged (`README.md`, `scripts/render_assets.py`, `docs/assets/ecosystem-map.png`):** Removed all references to archived `lean-quantum-info` (archived `2026-12-15`, rolled into `PhysProof`) per Active-Only Policy (`AGENTS.md` Hard Rule #2).

## [1.4.0] - 2026-12-09

### Added
- **Three-Program Architectural Comparison Matrix (`README.md`):** Added a top-level matrix contrasting target hardware regime, runtime TCB, proof/synthesis engine, and live artifacts across [`verified-metal`](https://github.com/mischa-thisness/verified-metal), the [`PhysProof`](https://github.com/mischa-thisness/PhysProof) stack, and the Linux distribution, plus an inline section jump bar.
- **Shared Epistemic Standard & 30-Second Live Verification Strip (`README.md`):** Spotlighted the cross-program zero-AI-in-TCB invariant, mandatory CI mutant & confinement kill gates (`5/5` `QF_ABV`, `11/11` RTL, `21/21` Forge guard, `13/13` Linux guard + `7/7` Landlock), direct `<250 ms` browser verification deep-links (`#verify`, `#os`, `#soc`, `#control`, `#lab`, `#engine`), and an expandable Remote MCP (`mcp.physproof.thisness.us`) + zero-dependency CLI reproducer drawer.
- **03 · Verified Metal — Grand Roadmap (`README.md`):** Created and linked the public GitHub Project v2 [**03 · Verified Metal — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/5) (`Grand Timeline`, `Execution Board`, `By Pipeline Stage`, Phases `0`–`4` & Council Gate `G1`) and updated the 6 GitHub profile Pinned Repositories exclusively to the principal flagships (`PhysProof`, `physproof-system`, `physproof-live`, `physproof-forge`, `verified-metal`, and the Linux distribution).
- **Automated Zero-PII & Live Drift CI Gate (`scripts/audit_profile.py`, `scripts/render_assets.py`, `.github/workflows/ci.yml`, `docs/assets/crystal-*.png`):** Committed the idempotent 2x OLED-Neon asset generator (`scripts/render_assets.py` + source crystal layers) alongside a zero-dependency profile auditor and weekly/on-push GitHub Actions workflow verifying zero PII, 100% active public repo coverage, zero archived repo mentions, PNG Retina dimensions, and live `physproof.thisness.us` corpus parity.

### Changed
- **Editorial Scannability & Above-the-Fold Rebalancing (`README.md`):** Replaced single-row mega-tables in `Verified Metal` and the Linux distribution with scannable 4-bullet stage/subsystem breakdowns, formatted `PhysProof`'s 5-row table into clean 2-line architecture + metric cells, merged loopback MCP ports directly into a unified collapsible `<details>` desktop/port table, and folded active upstream forks into a collapsible `<details>` drawer.

## [1.3.0] - 2026-12-09

### Added
- **Principal Program I — Verified Metal (`README.md`, `docs/assets/`, `AGENTS.md`):** Added [`verified-metal`](https://github.com/mischa-thisness/verified-metal) (`v0.1.0`) as a principal flagship pillar (`ICC` capability envelopes, Stage-2/`EPT` `Trace2FSM` + active `L*` `.hcd` peripheral contracts, Total Bounded `VM-IR` + multi-ISA CEGIS + `QF_ABV` `Bitwuzla`/`Z3` symbolic refutation with `5/5` killed mutants, and `< 2,500`-LoC `Stage-0` `< 5 ms` `16–256 KB` `.pcbm` admission across `x86_64`, Apple Silicon/Snapdragon `ARM64`, `RV64GC`, and 100G/400G NICs), plus the [**00 · Verified Metal**](https://github.com/stars/mischa-thisness/lists/00-verified-metal) GitHub List.
- **Active Public Forks Refresh (`README.md`):** Added five more public forks alongside the existing `nanoda_lib` fork.
- **Linux Distribution Grand Roadmap (`README.md`):** Linked its Grand Roadmap and GitHub List.
- **Off-Kernel Forge & Unified PhysProof Grand Roadmap (`README.md`):** Added [`physproof-forge`](https://github.com/mischa-thisness/physproof-forge) (Layer 6.5), linked [**01 · PhysProof — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3), and linked curated [**GitHub Lists**](https://github.com/mischa-thisness?tab=stars).

### Changed
- **Three-Pillar Principal Profile Descriptor & Visual Suite (`README.md`, `docs/assets/`, GitHub About):** Rewrote the profile lead descriptor, GitHub repository `About` description, and 2x-supersampled `#000000` OLED-Neon visual suite (`hero-banner.png`, `social-preview.png`, `ecosystem-map.png`) around the three principal engineering programs: **`Verified Metal`**, **`PhysProof`**, and a Linux distribution.
- **Full Live Ecosystem Metrics Audit (`README.md`, `docs/assets/ecosystem-map.png`):**
  - `PhysProof`: synced to **`1,667` project + `94` vendored = `1,761` modules**, `63,722` linted declarations, `38` graded headlines, `99` `PP-XXXX` tags, **`8` root linters**, `262` empirical predictions & `95` formal refutations (`346` locked citations), Wave 2 Class A `TheoryCerts` (`Mvw2Pilot`, `UvZPrimeLeptoquark`), and `piso-audit` (`PP-0161`).
  - `physproof-system`: synced `v0.7.0` (`322` CI axiom-gated theorems, live `rustc 1.100.0` RV64GC TV `12/12`, `pp_ct_mul_ctrl` 4-cycle CT multiplier, `18` chain edges, `11/11` HW mutants, `9/9` `yosys equiv`, `33/33` 1T Wasm-gated closures with `0` legacy pins, `5,692`-cell SKY130A `0` DRC / `0` LVS).
  - `physproof-forge`: synced Wave 1A α-CROWN (`-36.4%` width) & rational SDP-CROWN synthesizers, kernel-level `lean4export 3.1.0` NDJSON cone pinning (`ndjson_pin.py`), **`21/21` guard-mutation CI gate**, `74/74` stdlib unit tests, and Wave 2 Real UV/BSM sweep (`G0`–`G2-Phase2` readiness cleared).
  - `physproof-live`: synced **`v0.17.6`**, **`10` `#![no_std]` / Rust → Wasm cores** (`9` repo crates + synced `soc.wasm`), **`56` client-side `nanoda_lib v0.4.33` closures**, paired Module Dossier + Beautified Lean 4 & Markdown Viewers, `ui.wasm` telemetry histograms, split-`PPLE v1` `#engine` Wave 2 observatory, and Remote MCP (`9` tools + `7` resources).
  - Linux distribution: promoted to dedicated Principal Program III section and synced Step 4.11 + `NC-2` ExecSeal metrics (**`5` Charon + Aeneas → `Lean v4.36.0` verified policy cores**, **`1,850` declarations**, **`664` theorems**, `leanchecker-paranoid` `11/11` + `con-ron`/`con-leche` `6/6` replay, `0 sorryAx`, `13/13` guard-mutation kills, `49/49` static-gatekeeper self-tests, `36/36` SHA-256 pins, and **`11`-crate** zero-shell stable-Rust runtime plane including the top bar & pure-Rust D-Bus `sleep-guard`).

### Removed
- Removed all residual mentions of an archived compiler fork from `README.md` (and removed it from the active GitHub List) per Executive Council [`CNL-20261209-F1FD`](https://github.com/mischa-thisness/physproof-system/blob/main/docs/council/CNL-20261209-F1FD_nocompiler_rejection_epistemic_gates.md) (`physproof-system`) and a matching decision in the Linux distribution.
- Removed links to the 6 retired unpatched upstream mirror forks, replaced by immutable upstream SHA pins.

## [1.2.0] - 2026-12-07

### Added
- **Unified Verified Systems Stack ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)):** Featured the consolidated zero-Mathlib `Lean v4.36.0` strict 4-package diamond (`isa/` `PhysProofISA` ← `{os/ PhysProofOS, silicon/ PhysProofSoC}` ← `integration/` + isolated `os-aeneas/`) with live metrics (`179` theorems, `0 sorry`, `16` compile-time `theoremToSiliconChain` edges, `9/9` killed HW mutants, `8/8` compositional `yosys equiv`, `5,692`-cell SKY130A `0` DRC/`0` LVS GDSII).
- **Minimal Apple Silicon Linux Distribution:** Added the Council-Hardened v3.2 Boot-to-Antigravity `aarch64` Arch Linux ARM distribution on Aurora Silicon (`120Hz` `scale=2` pure Wayland, LUKS2 + `btrfs-overlayfs` rollback, Landlock/`bwrap` confinement, and `2` Charon/Aeneas → Lean 4 verified policy cores).
- **Active Upstream Mirrors & Forks Section:** Added pinned verification/distro toolchain mirrors and [`hex`](https://github.com/mischa-thisness/hex) alongside `pequalnp-proofs` and a macOS tiling fork.
- **Agent Workspace Context (`AGENTS.md`):** Added public-safe root `AGENTS.md` enforcing first-name-only / zero-PII hygiene and live-verified badge accuracy.

### Changed
- **OLED × Google Neon Visual Suite Refresh (`docs/assets/`):** Re-rendered true `#000000` OLED Neon `hero-banner.png`, `social-preview.png`, and `ecosystem-map.png` to reflect the unified `physproof-system` diamond, the Linux distribution, `8` Rust Wasm cores, `26` client-side `nanoda_lib` closures, and updated `PhysProof` corpus metrics (`1,612 + 53` modules, `41,867` theorems).
- **Live Metrics & Technical Precision Pass (`README.md`):** Updated `PhysProof` (`Lean v4.36.0`, `1,612 + 53` modules, `748.6k` LOC, `41,867` theorems, `96.71%` local purity, `PP-0027`/`PP-0028` bridges), `physproof-live` (`8` Rust Wasm cores, `<20 ms` cold boot, `26` `nanoda_lib` closures, `#os`/`#soc` cockpits), and all `9` active desktop utilities.

### Removed
- **Archived Repositories Purged (`README.md`, `docs/assets/`):** Removed all archived repositories (`lean-os`, `physproof-soc`, `physproof-site`, `PhysProof-early`, `bookcast`) from the profile README, telemetry badges, and architecture schematic.

## [1.1.0] - 2026-12-05

### Added
- **Flagship Theory → Verified OS → Silicon → Live Observatory Tour (`README.md`):** Added `physproof-live` (`physproof.thisness.us`), `physproof-soc`, and `lean-os`, plus public forks (`pequalnp-proofs` and a macOS tiling fork).
- **Profile Visual Suite (`docs/assets/`):** Generated 2x Retina `docs/assets/hero-banner.png` (`1600x520`), `docs/assets/social-preview.png` (`1280x640`), and `docs/assets/ecosystem-map.png` (`1600px` architecture blueprint).

### Changed
- **Up-to-Date Ecosystem Counts & Port Registry (`README.md`):** Reconciled every loopback port against each repository's live default (including `antigravity-plugins` `:18437` and `lean-quantum-info` `:18438`) and standardized asset paths under `docs/assets/`.

## [1.0.0] - 2026-12-04

### Added
- Created the GitHub Profile README (`README.md`) with a bespoke hero banner, Ecosystem Map, and Canonical Loopback MCP Port Registry.
