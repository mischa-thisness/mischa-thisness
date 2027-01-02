<!-- oled-neon:hero:start -->
<p align="center">
  <img src="docs/assets/hero-banner.png" alt="Mischa — PhysProof: Formal Systems from Mathematical Physics to Bare Silicon" width="100%" />
</p>
<!-- oled-neon:hero:end -->

<p align="center">
  <a href="https://github.com/mischa-thisness/PhysProof"><img src="https://img.shields.io/badge/PhysProof-17%2C864_Modules_%C2%B7_518_Headlines-A855F7?style=flat-square&labelColor=111116" alt="PhysProof Formal Library" /></a>
  <a href="https://github.com/mischa-thisness/physproof-system"><img src="https://img.shields.io/badge/Chip%2C_OS_%26_Metal_Models-Lean_4.37_%C2%B7_18_Metal_Crates-FFB800?style=flat-square&labelColor=111116" alt="PhysProof System" /></a>
  <a href="https://github.com/mischa-thisness/physproof-forge"><img src="https://img.shields.io/badge/Off--Kernel_Forge-1%2C093_Tests_%C2%B7_331%2F331_Mutants-FF5E1A?style=flat-square&labelColor=111116" alt="PhysProof Forge" /></a>
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/Live_Observatory-physproof.thisness.us_%C2%B7_152_Proofs-FF2A6D?style=flat-square&labelColor=111116" alt="PhysProof Live Observatory" /></a>
  <a href="https://github.com/mischa-thisness/antigravity-plugins"><img src="https://img.shields.io/badge/Native_MCP-13_Plugins_%C2%B7_278_Tools_%C2%B7_8_Apps-00FF94?style=flat-square&labelColor=111116" alt="Native MCP Systems" /></a>
  <a href="https://orcid.org/0009-0007-6862-8864"><img src="https://img.shields.io/badge/ORCID-0009--0007--6862--8864-A6CE39?style=flat-square&labelColor=111116&logo=orcid&logoColor=A6CE39" alt="ORCID iD of Mischa: 0009-0007-6862-8864" /></a>
  <a href="https://zenodo.org/communities/physproof/"><img src="https://img.shields.io/badge/Zenodo-PhysProof_Community-1682D4?style=flat-square&labelColor=111116&logo=zenodo&logoColor=white" alt="PhysProof Zenodo Community" /></a>
  <a href="#papers-archive-and-orcid-id"><img src="https://img.shields.io/badge/Papers-Preprints_on_Zenodo-38BDF8?style=flat-square&labelColor=111116" alt="Papers: preprints on Zenodo, not peer reviewed" /></a>
</p>

> **Built by M-Gemini and Claude:** **Mischa** sets the architecture and the invariants and tests on real machines. **Gemini** (through Google Antigravity) and **Claude** (through Claude Code) draft code, proofs and documentation. AI operates strictly outside every formal verification Trusted Computing Base (TCB). **Read the 1-page Zero-Trust AI Engineering Case Study → [`M-GEMINI.md`](M-GEMINI.md)**

*In plain English: this portfolio builds mathematically checked physics, Lean models of a RISC-V operating system and a chip design, bare-metal code, and native MCP tools for AI agents — all engineered so you can verify claims directly instead of trusting prose.*

Formal verification and bare-metal systems engineering anchored by [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof), which unifies mathematical physics, a custom open-foundry chip design, and proof-carrying commercial bare-metal enclaves under [`physproof-system`](https://github.com/mischa-thisness/physproof-system) — driving runtime trust boundaries toward zero across **an open-foundry chip design + commercial chips**, supported by a native cross-OS multi-agent MCP ecosystem ([**GitHub Lists**](https://github.com/mischa-thisness?tab=stars)).

<p align="center">
  <a href="#how-the-stack-fits-together">Stack Overview</a> ·
  <a href="#epistemic-standard--verify-live-in-30-seconds">Epistemic Standard &amp; Live Verify</a> ·
  <a href="#physproof--formal-physics-chip-design-bare-metal-forge--observatory">PhysProof Stack</a> ·
  <a href="#papers-archive-and-orcid-id">Papers &amp; ORCID iD</a> ·
  <a href="#native-cross-os-agent--mcp-ecosystem">Native MCP &amp; Forks</a>
</p>

---

### How the Stack Fits Together

The stack attacks runtime software bloat and unverified trust assumptions on two kinds of silicon:

| Program | Target Hardware Regime | Runtime OS / TCB | Proof & Synthesis Engine | Live Artifact & Roadmap |
| :--- | :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) **Stack** | **Dual-Substrate Silicon:** open-foundry chip design (Lean model of an `RV64I+Sv39` core with four `M` instructions + pure-`CIC_0` `Cmos0`; separate `5,692`-cell **SKY130A** guard/MAC demo layout, not fabricated) **+** commercial bare-metal enclaves (`physproof-system/metal/`: `RV64GC` `E1` locked PMP `Stage-0` monitor + `E0` prototypes) | Zero-Mathlib Stage-3 authenticated-IPC microkernel + 4-phase non-speculative SoC + `metal/tcb/` `#![no_std]` `stage0-lrat-check` & `vm-stage0` | `Lean v4.37.0` (`2,323 + 15,541` mods) + `physproof-system` (`155` `.lean` files + `18` zero-dep bare-metal crates) + Forge + `nanoda_lib` Wasm | [**physproof.thisness.us**](https://physproof.thisness.us) (`152` proofs, `#soc` RTL + bare-metal SMT/Trace2FSM) · [**01 · Roadmap**](https://github.com/users/mischa-thisness/projects/3) |

<!-- oled-neon:arch:start -->
<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Technical Architecture — PhysProof & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:arch:end -->

---

### Epistemic Standard & Verify Live in 30 Seconds

- **Zero AI Inside Any TCB:** LLMs, neural superoptimizers, CROWN trainers, and `Trace2FSM` learners operate strictly as untrusted candidate producers; every accepted binary, hardware netlist, or theorem shard must clear deterministic `Lean v4.37.0`, `nanoda_lib`, or `QF_ABV`+`LRAT` kernel verification.
- **Mandatory Adversarial Mutant & Escape Gates in CI:** **`21/21`** hardware & CMOS mutants + **`6`** `PR-0b` RV64 Stage-0 VCG adversarial negative controls killed ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)) · **`331/331`** anti-Goodhart guard & campaign mutants killed ([`physproof-forge`](https://github.com/mischa-thisness/physproof-forge)).
- **Verify Directly in Your Browser (`<250 ms`, Zero Install):** [**`#verify`**](https://physproof.thisness.us/#verify) *(re-check `152` exported `lean4export 3.1.0` closures client-side via unmodified Rust `nanoda_lib 0.4.33` Wasm)* · [**`#os`**](https://physproof.thisness.us/#os) *(boot `9` interactive RV64GC ROMs & inject PMP/Sv39 faults)* · [**`#soc`**](https://physproof.thisness.us/#soc) *(step the `240Hz` `soc.wasm` logic analyzer, inspect the `5,692`-cell SKY130A die, and run consolidated bare-metal `metal-smt.wasm` & `metal-trace.wasm` verifiers)* · [**`#lab/silicon`**](https://physproof.thisness.us/#lab/silicon) *(pure-`CIC_0` SKY130 CMOS butterfly eye & `C1`–`C6` fault kill switches)* · [**`#control`**](https://physproof.thisness.us/#control) *(240Hz symplectic & `592`-cell `Q4.11` neural Lyapunov lab)* · [**`#lab`**](https://physproof.thisness.us/#lab) *(13-panel experimental verification suite: Bell `E4`, Landauer, Pi, Zeta, Quest & Empirical v2)* · [**`#engine`**](https://physproof.thisness.us/#engine) *(split-`PPLE v1` Wave 2 observatory)*.

<details>
<summary><strong>Connect Any AI Coding Agent (Read-Only Remote MCP, Zero Auth) or Run Zero-Dependency CLI Mutant Gates</strong></summary>

<br />

Connect Claude Code, Google Antigravity, OpenCode, Cursor, or any Streamable HTTP MCP client directly to the read-only verification observatory (`23` tools + `20` resources, zero auth; machine dossiers at [`/llms.txt`](https://physproof.thisness.us/llms.txt) and [`/llms-full.txt`](https://physproof.thisness.us/llms-full.txt)):

```json
{
  "mcpServers": {
    "physproof": { "url": "https://mcp.physproof.thisness.us/" }
  }
}
```

Run standalone zero-third-party-dependency Python `>= 3.10` symbolic & anti-Goodhart mutant gates locally:

```bash
# PhysProof System (metal/): prove zero-copy PCBM state machine UNSAT + kill 5/5 adversarial mutants
git clone https://github.com/mischa-thisness/physproof-system.git && python physproof-system/metal/scripts/verify_pcbm_demo.py --self-test

# PhysProof Forge: kill every single-guard weakening mutant (takes a couple of minutes)
git clone https://github.com/mischa-thisness/physproof-forge.git && cd physproof-forge && python -m guards.guard_mutation --repo .
```

</details>

---

<a id="physproof--formal-physics-verified-silicon-bare-metal-forge--observatory"></a>

### [`PhysProof`](https://github.com/mischa-thisness/PhysProof) — Formal Physics, Chip Design, Bare-Metal, Forge & Observatory

> **Unified Multi-Repo Tracker:** [**01 · PhysProof — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3) *(Grand Timeline · Execution Board · By Stack Layer · Pillar / Est. Sessions / Colab CU)* · **Roadmap Blueprint Portal:** [**mischa-thisness.github.io/PhysProof**](https://mischa-thisness.github.io/PhysProof/) · **Cluster List:** [**01 · PhysProof Stack**](https://github.com/stars/mischa-thisness/lists/01-physproof-stack)

*A cohesion-aligned 4-repository, 7-layer stack coupling machine-checked mathematical physics (Layer 6) and zero-trust off-kernel synthesis (Layer 6.5) directly to Lean models of a RISC-V ISA, a microkernel and a chip design, and to consolidated bare-metal enclaves for commercial chips (`physproof-system/metal/`, Layers 1–4) plus an in-browser independent Rust kernel & bare-metal SMT/Trace2FSM observatory (Layers 5 & 7):*

| Repository | Layer | Architecture & Live Verified Metrics | Stack |
| :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Layer 6 · Formal Physics | Standalone `Lean v4.37.0` + Mathlib + TauCeti formalization of mathematical physics, operator theory, clean-room `CC0-1.0` quantum information, symplectic mechanics & metatheory.<br>**Metrics:** **`2,323` project + `15,541` audited Apache-2.0 vendored = `17,864` modules** · `94,677` audited decls · **518** graded headlines · `518` `PP-XXXX` tags · `11` root linters · `0` escape hatches · **`156` predictions & `72` refutations** (`833` locked citations) · L6↔L1–L4 silicon bridges (`PP-0027`–`PP-0029`) & Tau Ceti 9-pillar roadmaps (`roadmaps/P1..P9`). | Lean 4.37 · Mathlib · CC0-1.0 |
| [**`physproof-system`**](https://github.com/mischa-thisness/physproof-system) | Layers 1–4 · [#os](https://physproof.thisness.us/#os) · [#soc](https://physproof.thisness.us/#soc) | Zero-Mathlib `Lean v4.37.0` strict diamond (`isa/` ← `{os/, silicon/}` ← `integration/` + `os-aeneas/`) **plus consolidated `metal/{tcb,experimental,synth,integration}/` (`18` zero-dep bare-metal Rust crates)**: Stage-3 Sv39 + 8-PMP microkernel, pure-`CIC_0` `Cmos0` + `Lrat0` + `Stage0LratValidation` spine, 4-phase RTL SoC, and `RV64GC` `E1` locked-PMP Stage-0 monitor (`PR-0b` VCG fixes, `metal-smt` `100k/100k` vs Z3, `Trace2FSM` Active `L*`).<br>**Metrics:** **`155` `.lean` files, every theorem axiom-checked and kernel-replayed in CI (`150` `Cmos0` theorems)** (`0 sorry`, `0` escape hatches) · **`21/21`** killed HW mutants + **`6`** `PR-0b` VCG negative controls · **`11/11`** `yosys equiv` · **`46/46`** Wasm closures · **5,692-cell SKY130A** GDSII demo tile (`0` DRC / `0` LVS, not fabricated). | Lean 4.37 · Rust · Verilog · SKY130A · MIT |
| [**`physproof-forge`**](https://github.com/mischa-thisness/physproof-forge) | Layer 6.5 · Off-Kernel Forge | Zero-trust off-kernel GPU CEGIS, exact `Q4.11` / `2^20` `AffN` CROWN BaB certificate synthesis, Wave 2 SMEFT/WET + Real UV/BSM workbench & Waves 0–3 empirical grounding campaigns (`C1`–`C5`, `33` campaign modules, zero kernel authority).<br>**Metrics:** Certifies `PP-0034` (`592` cells) & 4D/6D/Symplectic/2-Qubit `.pcbm` payloads · **`1,093` stdlib unit tests (`110` files)** · Gate-0 `rsi_guard.py` + `spec_amendment_critic.py` + SPDX firewall · **`331/331` guard-mutation CI kills (`56` modules)** (autonomous RSI disabled by default). | Python · PyTorch · CROWN · MIT |
| [**`physproof-live`**](https://github.com/mischa-thisness/physproof-live) | Layers 5 & 7 · [Observatory](https://physproof.thisness.us) | Single-URL bare-metal Deep Obsidian OLED verification observatory & stateless read-only Remote MCP / WebMCP hub (**Wheeler Turnstile Gaze `U + ⊢`** brand mark, `<20 ms` 1-RTT cold boot, zero frontend frameworks).<br>**Metrics:** **`28` `#![no_std]` / Rust → Wasm cores** (incl. `#soc` `metal-smt.wasm` & `metal-trace.wasm` pinned to `physproof-system/metal/tcb/stage0-lrat-check`) · **152** `lean4export v3.1.0` closures verified client-side by `nanoda_lib v0.4.33` (`106` `PhysProof` + `46` `physproof-system`) · `1,750+`-record `tips.wasm` · `23`-tool Remote MCP + `20` resources · `240Hz` WebGPU DAG · `17`-repo `?src=` proxy & dynamic 4-repo `TRUST-SCHEMA-v1` CI. | Rust Wasm · WebGPU · Cloudflare · MIT |

> **Historical First-Generation Research Archive:** [**`PhysProof-early`**](https://github.com/mischa-thisness/PhysProof-early) — public 1,062-session early-generation research archive preserved as historical lineage for the modern `PhysProof` stack.

---

### Papers, Archive and ORCID iD

<!-- shared:papers:start -->
Mischa's ORCID iD is [0009-0007-6862-8864](https://orcid.org/0009-0007-6862-8864). That page lists the three papers and the four archived repositories below.

**Papers.** All three are preprints of 1 January 2027 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). They have not been submitted to a journal or peer reviewed, and nobody outside the project has checked them. AI systems drafted the text, the calculations and the proofs. Mischa asked the questions and decided on publication.

| Paper | What it reports | Read it |
| :--- | :--- | :--- |
| Two programs kept apart, proved down to the processor's Verilog text | A small RISC-V system that switches between two programs. Lean proofs say that what a program finds in its registers and memory before each of its instructions does not depend on the other program, except through one mailbox by which the first can send the second a message. The proofs are about the processor's Verilog text, as read by our own Lean model of Verilog. They do not cover timing, the serial port can reveal secrets, and no hardware has been built | [10.5281/zenodo.25858984](https://doi.org/10.5281/zenodo.25858984) · [PDF](https://physproof.thisness.us/papers/two-programs-kept-apart.pdf) · [summary](https://github.com/mischa-thisness/physproof-live/blob/main/docs/papers/two-programs-kept-apart.md) |
| What a proof checker does not check: an audit of our own Lean library | AI readers compared 275 headline theorems of this library with the texts about them and recorded 338 findings. In 209 of them the text said more than is proved. They found no proof that is empty or circular as a whole. Another AI system judged a random sample of 50, and both of its readers agreed on 44 before they saw our explanations. No person has checked the texts, so this is not a measured error rate, and it says nothing about other libraries | [10.5281/zenodo.25883744](https://doi.org/10.5281/zenodo.25883744) · [PDF](https://physproof.thisness.us/papers/library-audit-paper.pdf) · [summary](https://github.com/mischa-thisness/physproof-live/blob/main/docs/papers/library-audit.md) |
| Is dark energy nothing but counting noise? A converged Bayesian test of Everpresent Λ (Model 1) with DESI DR2 and supernovae | One version of the idea that dark energy is only the noise in a count of spacetime's grains, tested against published measurements. The data favour dark energy that stays constant, least clearly with the Union3 supernovae. Several unreviewed studies came to the same main conclusion before. It is a test against data, not a proof | [10.5281/zenodo.25858954](https://doi.org/10.5281/zenodo.25858954) · [PDF](https://physproof.thisness.us/papers/dark-energy.pdf) · [summary](https://github.com/mischa-thisness/physproof-live/blob/main/docs/papers/dark-energy-counting-noise.md) |

**Archived software.** Zenodo keeps all three preprints and the releases of all four repositories in the [PhysProof Zenodo Community](https://zenodo.org/communities/physproof/). Each DOI stands for all archived versions, and its page gives the DOI of each one: [`PhysProof`](https://doi.org/10.5281/zenodo.25855823) 10.5281/zenodo.25855823, [`physproof-system`](https://doi.org/10.5281/zenodo.25855609) 10.5281/zenodo.25855609, [`physproof-forge`](https://doi.org/10.5281/zenodo.25855667) 10.5281/zenodo.25855667, [`physproof-live`](https://doi.org/10.5281/zenodo.25628749) 10.5281/zenodo.25628749.
<!-- shared:papers:end -->

---

### Native Cross-OS Agent & MCP Ecosystem

> **Schema Atlas:** [**mischa-thisness.github.io/antigravity-plugins**](https://mischa-thisness.github.io/antigravity-plugins/) · The local Manager server binds to `127.0.0.1` by default, with browser `Origin:` CSRF + `Host` DNS-rebinding guards (`403`) and `Cache-Control: no-store`.

- **[`antigravity-plugins`](https://github.com/mischa-thisness/antigravity-plugins) (`:18437`)** — **13** consolidated cross-platform plugins for Google Antigravity (`v2.6.0`: `15` MCP servers [`14` plugin + `1` Manager], **`278` MCP tools**, `36` plugin skills, `2` persistent subagents, `8` 1-word SEP-1865 MCP Apps — **`Cortex`**, **`Research`**, **`Council`**, **`Life`**, **`Command`**, **`Homelab`**, **`Bitflux`**, **`Bridge`** — `8` safety hook groups & live static Schema Atlas on GitHub Pages).

<details>
<summary><strong>Active Upstream Mirrors &amp; Public Forks (<code>5</code> Active Repositories)</strong></summary>

<br />

- **Verification, Compiler & Kernel Forks:** [`TauCeti`](https://github.com/mischa-thisness/TauCeti) *(upstream Lean 4 theoretical physics & QFT library mirror informing PhysProof's 9-pillar roadmaps)* · [`aeneas`](https://github.com/mischa-thisness/aeneas) *(minimal Lean `v4.37.0` `ConstMap` compatibility fork of `AeneasVerif/aeneas` for `physproof-system/os-aeneas`)*
- **Research & Desktop Forks:** [`pequalnp-proofs`](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs)* · [`hex`](https://github.com/mischa-thisness/hex) *(Rust cross-OS local voice dictation)* · [`treegen-native`](https://github.com/mischa-thisness/treegen-native) *(C library that grows trees, flowers, crops, fungi and rocks from recipes)*

</details>

---

Built & maintained by **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) with **Gemini** and **Claude** *(AI strictly outside every formal TCB)* · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md) · Licence of this profile: [CC0 1.0](LICENSE)
