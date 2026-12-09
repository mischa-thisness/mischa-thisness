# Changelog

All notable changes to the **mischa-thisness** GitHub Profile README are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **Active Public Forks Refresh (`README.md`):** Added [`nullg-NoCompiler`](https://github.com/mischa-thisness/nullg-NoCompiler), [`nullg-slean`](https://github.com/mischa-thisness/nullg-slean), [`nullg-jaz`](https://github.com/mischa-thisness/nullg-jaz), and [`nullg-NanoKVM-Pro`](https://github.com/mischa-thisness/nullg-NanoKVM-Pro) alongside `nullg-nanoda_lib`, grouped cleanly by PhysProof/NullG verification, agent harness, and OOB hardware role, and updated `AGENTS.md` to reference `nullg` and `physproof-forge`.
- **NullG Grand Roadmap (`README.md`):** Linked [**02 · NullG — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/4) (Rust + Lean 4 Verified to the Metal) and the [**02 · NullG**](https://github.com/stars/mischa-thisness/lists/02-nullg) GitHub List, and synced live Step 4.8 metrics (`3` Lean 4 Aeneas policy cores, `1,134` decls, `369` theorems, zero-shell stable-Rust userspace, signed HTTPS `[nullg]` feed).
- **Off-Kernel Forge & Unified PhysProof Grand Roadmap (`README.md`):** Added [`physproof-forge`](https://github.com/mischa-thisness/physproof-forge) (Layer 6.5 — Q4.11 CROWN BaB, Gate 0 anti-Goodhart guards & Wave 2 MVW2), linked the unified multi-repo [**01 · PhysProof — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3) GitHub Project v2, and linked curated [**GitHub Lists**](https://github.com/mischa-thisness?tab=stars) grouping public repository clusters.

### Changed
- **Live Stack Metrics Refresh (`README.md`):** Synced `PhysProof` (`1,756` modules, `38` headlines, `99` `PP-XXXX` tags, `54` browser closures, Track 3 E4, Track 5A/5B, WP25/PDG 2026 baselines), `physproof-system` (`v0.7.0`, `322` CI axioms, `0` legacy Wasm pins, `11/11` HW mutants, `9/9` `yosys equiv`, `18` chain edges), and `physproof-live` (`v0.16.1`, `9` Rust Wasm cores, OLED Modular Frames, Remote MCP, split `PPLE v1`).
- Updated NullG showcase badge and table entry from `nullg-aurora` to the unified flagship monorepo [**`nullg`**](https://github.com/mischa-thisness/nullg) reflecting Phase 0 / Step 3 verification (`leanchecker` PASS, `0 sorryAx`, `nullg-verify`, and stable-Rust runtime plane).

### Removed
- Archived [`nullg-NoCompiler`](https://github.com/mischa-thisness/nullg-NoCompiler) read-only (Actions disabled) and removed it from the active forks list in `README.md` per Executive Council [`CNL-20261209-F1FD`](https://github.com/mischa-thisness/physproof-system/blob/main/docs/council/CNL-20261209-F1FD_nocompiler_rejection_epistemic_gates.md) (`physproof-system`) and [`CNL-20261209-893E`](https://github.com/mischa-thisness/nullg/blob/main/docs/council/CNL-20261209-893E_reject_nocompiler_integration.md) (`nullg`).
- Removed links to the 6 retired unpatched `nullg-*` upstream mirror forks (`nullg-charon`, `nullg-aeneas`, `nullg-lean4`, `nullg-rust`, `nullg-smithay`, `nullg-vane`), replaced by immutable upstream SHA pins in `nullg/sources.lock.json`.

## [1.2.0] - 2026-12-07

### Added
- **Unified Verified Systems Stack ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)):** Featured the consolidated zero-Mathlib `Lean v4.36.0` strict 4-package diamond (`isa/` `PhysProofISA` ← `{os/ PhysProofOS, silicon/ PhysProofSoC}` ← `integration/` + isolated `os-aeneas/`) with live metrics (`179` theorems, `0 sorry`, `16` compile-time `theoremToSiliconChain` edges, `9/9` killed HW mutants, `8/8` compositional `yosys equiv`, `5,692`-cell SKY130A `0` DRC/`0` LVS GDSII).
- **Minimal Apple Silicon Linux Distribution ([`nullg-aurora`](https://github.com/mischa-thisness/nullg-aurora)):** Added the Council-Hardened v3.2 Boot-to-Antigravity `aarch64` Arch Linux ARM distribution on Aurora Silicon (`120Hz` `scale=2` pure Wayland, LUKS2 + `btrfs-overlayfs` rollback, Landlock/`bwrap` confinement, and `2` Charon/Aeneas → Lean 4 verified policy cores).
- **Active Upstream Mirrors & Forks Section:** Added pinned verification/distro toolchain mirrors (`nullg-charon`, `nullg-aeneas`, `nullg-nanoda_lib`, `nullg-vane`, `nullg-smithay`, `nullg-lean4`, `nullg-rust`) and [`hex`](https://github.com/mischa-thisness/hex) alongside `pequalnp-proofs` and `spaceman`.
- **Agent Workspace Context (`AGENTS.md`):** Added public-safe root `AGENTS.md` enforcing first-name-only / zero-PII hygiene and live-verified badge accuracy.

### Changed
- **OLED × Google Neon Visual Suite Refresh (`docs/assets/`):** Re-rendered true `#000000` OLED Neon `hero-banner.png`, `social-preview.png`, and `ecosystem-map.png` to reflect the unified `physproof-system` diamond, `nullg-aurora`, `8` Rust Wasm cores, `26` client-side `nanoda_lib` closures, and updated `PhysProof` corpus metrics (`1,612 + 53` modules, `41,867` theorems).
- **Live Metrics & Technical Precision Pass (`README.md`):** Updated `PhysProof` (`Lean v4.36.0`, `1,612 + 53` modules, `748.6k` LOC, `41,867` theorems, `96.71%` local purity, `PP-0027`/`PP-0028` bridges), `physproof-live` (`8` Rust Wasm cores, `<20 ms` cold boot, `26` `nanoda_lib` closures, `#os`/`#soc` cockpits), and all `9` active desktop utilities (`sonos-beam`, `warpkm`, `pixel`, `keysight`, `game-mode-extreme`, `desklux`, `desk-presence`, `spacewin`, `native-dark-selector`).

### Removed
- **Archived Repositories Purged (`README.md`, `docs/assets/`):** Removed all archived repositories (`lean-os`, `physproof-soc`, `physproof-site`, `PhysProof-early`, `bookcast`) from the profile README, telemetry badges, and architecture schematic.

## [1.1.0] - 2026-12-05

### Added
- **Flagship Theory → Verified OS → Silicon → Live Observatory Tour (`README.md`):** Added `physproof-live` (`physproof.thisness.us`), `physproof-soc`, and `lean-os`, plus public forks (`pequalnp-proofs`, `spaceman`).
- **Profile Visual Suite (`docs/assets/`):** Generated 2x Retina `docs/assets/hero-banner.png` (`1600x520`), `docs/assets/social-preview.png` (`1280x640`), and `docs/assets/ecosystem-map.png` (`1600px` architecture blueprint).

### Changed
- **Up-to-Date Ecosystem Counts & Port Registry (`README.md`):** Reconciled every loopback port against each repository's live default (`keysight` `:18430`, `native-dark-selector` `:18435`, `antigravity-plugins` `:18437`, `lean-quantum-info` `:18438`, `media-hub` `:3100`/`:3101`/`:8446`, `sonos-beam` `:18420`/`UDP :18422`) and standardized asset paths under `docs/assets/`.

## [1.0.0] - 2026-12-04

### Added
- Created the GitHub Profile README (`README.md`) with a bespoke hero banner, Ecosystem Map, and Canonical Loopback MCP Port Registry.
