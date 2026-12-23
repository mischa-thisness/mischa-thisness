<!-- oled-neon:hero:start -->
<p align="center">
  <img src="docs/assets/hero-banner.png" alt="Mischa — PhysProof: Formal Systems from Mathematical Physics to Bare Silicon" width="100%" />
</p>
<!-- oled-neon:hero:end -->

<p align="center">
  <a href="https://github.com/mischa-thisness/PhysProof"><img src="https://img.shields.io/badge/PhysProof-10%2C921_Modules_%C2%B7_119_Headlines-A855F7?style=flat-square&labelColor=111116" alt="PhysProof Formal Library" /></a>
  <a href="https://github.com/mischa-thisness/physproof-system"><img src="https://img.shields.io/badge/Verified_Silicon%2C_OS_%26_Metal-Lean_4.37_%C2%B7_18_Metal_Crates-FFB800?style=flat-square&labelColor=111116" alt="PhysProof System" /></a>
  <a href="https://github.com/mischa-thisness/physproof-forge"><img src="https://img.shields.io/badge/Off--Kernel_Forge-595_Tests_%C2%B7_227%2F227_Mutants-FF5E1A?style=flat-square&labelColor=111116" alt="PhysProof Forge" /></a>
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/Live_Observatory-physproof.thisness.us_%C2%B7_127_Proofs-FF2A6D?style=flat-square&labelColor=111116" alt="PhysProof Live Observatory" /></a>
  <a href="https://github.com/mischa-thisness/antigravity-plugins"><img src="https://img.shields.io/badge/Native_MCP-14_Plugins_%C2%B7_278_Tools_%C2%B7_8_Apps-00FF94?style=flat-square&labelColor=111116" alt="Native MCP Systems" /></a>
</p>

> **Built by M-Gemini** — an AI-native engineering partnership between **Mischa** (architecture, formal invariants, and real-hardware testing) and **Gemini** via Google Antigravity (composition, Lean 4 formalization, and adversarial auditing). AI operates strictly outside every formal verification Trusted Computing Base (TCB). **Read the 1-page Zero-Trust AI Engineering Case Study → [`M-GEMINI.md`](M-GEMINI.md)**

*In plain English: this portfolio builds mathematically checked physics, verified RISC-V operating systems, open-foundry + bare-metal silicon, and native MCP tools for AI agents — all engineered so you can verify claims directly instead of trusting prose.*

Formal verification and bare-metal systems engineering anchored by [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof), which unifies mathematical physics, custom open-foundry silicon, and proof-carrying commercial bare-metal enclaves under [`physproof-system`](https://github.com/mischa-thisness/physproof-system) — driving runtime trust boundaries toward zero across **custom open-foundry + bare-metal COTS silicon**, supported by a native cross-OS multi-agent MCP ecosystem ([**GitHub Lists**](https://github.com/mischa-thisness?tab=stars)).

<p align="center">
  <a href="#how-the-stack-fits-together">Stack Overview</a> ·
  <a href="#epistemic-standard--verify-live-in-30-seconds">Epistemic Standard &amp; Live Verify</a> ·
  <a href="#physproof--formal-physics-verified-silicon-bare-metal-forge--observatory">PhysProof Stack</a> ·
  <a href="#native-cross-os-agent--mcp-ecosystem">Native MCP &amp; Forks</a>
</p>

---

### How the Stack Fits Together

The stack attacks runtime software bloat and unverified trust assumptions on two kinds of silicon:

| Program | Target Hardware Regime | Runtime OS / TCB | Proof & Synthesis Engine | Live Artifact & Roadmap |
| :--- | :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) **Stack** | **Dual-Substrate Silicon:** custom open-foundry silicon (`RV64IMW+Sv39` RTL + pure-`CIC_0` `Cmos0` → `5,692`-cell **SKY130A** GDSII) **+** commercial bare-metal enclaves (`physproof-system/metal/`: `RV64GC` `E1` locked PMP `Stage-0` monitor + `E0` prototypes) | Zero-Mathlib Stage-3 authenticated-IPC microkernel + 4-phase non-speculative SoC + `metal/tcb/` `#![no_std]` `stage0-lrat-check` & `vm-stage0` | `Lean v4.37.0` (`1,826 + 9,095` mods) + `physproof-system` (`59` `.lean` files + `18` zero-dep bare-metal crates) + Forge + `nanoda_lib` Wasm | [**physproof.thisness.us**](https://physproof.thisness.us) (`127` proofs, `#soc` RTL + bare-metal SMT/Trace2FSM) · [**01 · Roadmap**](https://github.com/users/mischa-thisness/projects/3) |

<!-- oled-neon:arch:start -->
<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Technical Architecture — PhysProof & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:arch:end -->

---

### Epistemic Standard & Verify Live in 30 Seconds

- **Zero AI Inside Any TCB:** LLMs, neural superoptimizers, CROWN trainers, and `Trace2FSM` learners operate strictly as untrusted candidate producers; every accepted binary, hardware netlist, or theorem shard must clear deterministic `Lean v4.37.0`, `nanoda_lib`, or `QF_ABV`+`LRAT` kernel verification.
- **Mandatory Adversarial Mutant & Escape Gates in CI:** **`17/17`** hardware & CMOS mutants + **`6`** `PR-0b` RV64 Stage-0 VCG adversarial negative controls killed ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)) · **`227/227`** anti-Goodhart guard & campaign mutants killed ([`physproof-forge`](https://github.com/mischa-thisness/physproof-forge)).
- **Verify Directly in Your Browser (`<250 ms`, Zero Install):** [**`#verify`**](https://physproof.thisness.us/#verify) *(re-check `127` exported `lean4export 3.1.0` closures client-side via unmodified Rust `nanoda_lib 0.4.33` Wasm)* · [**`#os`**](https://physproof.thisness.us/#os) *(boot `8` interactive RV64GC ROMs & inject PMP/Sv39 faults)* · [**`#soc`**](https://physproof.thisness.us/#soc) *(step the `240Hz` `soc.wasm` logic analyzer, inspect the `5,692`-cell SKY130A die, and run consolidated bare-metal `metal-smt.wasm` & `metal-trace.wasm` verifiers)* · [**`#lab/silicon`**](https://physproof.thisness.us/#lab/silicon) *(pure-`CIC_0` SKY130 CMOS butterfly eye & `C1`–`C6` fault kill switches)* · [**`#control`**](https://physproof.thisness.us/#control) *(240Hz symplectic & `592`-cell `Q4.11` neural Lyapunov lab)* · [**`#lab`**](https://physproof.thisness.us/#lab) *(11-panel experimental verification suite: Bell `E4`, Landauer, Pi, Zeta, Quest & Empirical v2)* · [**`#engine`**](https://physproof.thisness.us/#engine) *(split-`PPLE v1` Wave 2 observatory)*.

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

### [`PhysProof`](https://github.com/mischa-thisness/PhysProof) — Formal Physics, Verified Silicon, Bare-Metal, Forge & Observatory

> **Unified Multi-Repo Tracker:** [**01 · PhysProof — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3) *(Grand Timeline · Execution Board · By Stack Layer · Pillar / Est. Sessions / Colab CU)* · **Roadmap Blueprint Portal:** [**mischa-thisness.github.io/PhysProof**](https://mischa-thisness.github.io/PhysProof/) · **Cluster List:** [**01 · PhysProof Stack**](https://github.com/stars/mischa-thisness/lists/01-physproof-stack)

*A cohesion-aligned 4-repository, 7-layer verified computing stack coupling machine-checked mathematical physics (Layer 6) and zero-trust off-kernel synthesis (Layer 6.5) directly to a verified RISC-V ISA, microkernel, custom SKY130A open silicon, and consolidated bare-metal commercial silicon enclaves (`physproof-system/metal/`, Layers 1–4) plus an in-browser independent Rust kernel & bare-metal SMT/Trace2FSM observatory (Layers 5 & 7):*

| Repository | Layer | Architecture & Live Verified Metrics | Stack |
| :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Layer 6 · Formal Physics | Standalone `Lean v4.37.0` + Mathlib + TauCeti formalization of mathematical physics, operator theory, clean-room `CC0-1.0` quantum information, symplectic mechanics & metatheory.<br>**Metrics:** **`1,826` project + `9,095` audited Apache-2.0 vendored = `10,921` modules** · `69,326` audited decls · **119** graded headlines · `192` `PP-XXXX` tags · `10` root linters · `0` escape hatches · **`262` predictions & `97` refutations** (`470` locked citations) · L6↔L1–L4 silicon bridges (`PP-0027`–`PP-0029`) & Tau Ceti 9-pillar roadmaps (`roadmaps/P1..P9`). | Lean 4.37 · Mathlib · CC0-1.0 |
| [**`physproof-system`**](https://github.com/mischa-thisness/physproof-system) | Layers 1–4 · [#os](https://physproof.thisness.us/#os) · [#soc](https://physproof.thisness.us/#soc) | Zero-Mathlib `Lean v4.37.0` strict diamond (`isa/` ← `{os/, silicon/}` ← `integration/` + `os-aeneas/`) **plus consolidated `metal/{tcb,experimental,synth,integration}/` (`18` zero-dep bare-metal Rust crates)**: Stage-3 Sv39 + 8-PMP microkernel, pure-`CIC_0` `Cmos0` + `Lrat0` + `Stage0LratValidation` spine, 4-phase RTL SoC, and `RV64GC` `E1` locked-PMP Stage-0 monitor (`PR-0b` VCG fixes, `metal-smt` `100k/100k` vs Z3, `Trace2FSM` Active `L*`).<br>**Metrics:** **`59` `.lean` files (`375` CI-gated + `150` `Cmos0` + `96` `Lrat0`/`Stage0` theorems)** (`0 sorry`, `0` escape hatches) · **`17/17`** killed HW mutants + **`6`** `PR-0b` VCG negative controls · **`9/9`** `yosys equiv` · **`43/43`** Wasm closures · **5,692-cell SKY130A** GDSII (`0` DRC / `0` LVS). | Lean 4.37 · Rust · Verilog · SKY130A · MIT |
| [**`physproof-forge`**](https://github.com/mischa-thisness/physproof-forge) | Layer 6.5 · Off-Kernel Forge | Zero-trust off-kernel GPU CEGIS, exact `Q4.11` / `2^20` `AffN` CROWN BaB certificate synthesis, Wave 2 SMEFT/WET + Real UV/BSM workbench & Waves 0–3 empirical grounding campaigns (`C1`–`C5`, `29` campaign modules, zero kernel authority).<br>**Metrics:** Certifies `PP-0034` (`592` cells) & 4D/6D/Symplectic/2-Qubit `.pcbm` payloads · **`595` stdlib unit tests (`60` files)** · Gate-0 `rsi_guard.py` + `spec_amendment_critic.py` + SPDX firewall · **`227/227` guard-mutation CI kills (`48` modules)** (autonomous RSI disabled by default). | Python · PyTorch · CROWN · MIT |
| [**`physproof-live`**](https://github.com/mischa-thisness/physproof-live) | Layers 5 & 7 · [Observatory](https://physproof.thisness.us) | Single-URL bare-metal Deep Obsidian OLED verification observatory & stateless read-only Remote MCP / WebMCP hub (`v0.19.30`, **Wheeler Turnstile Gaze `U + ⊢`** brand mark, `<20 ms` 1-RTT cold boot, zero frontend frameworks).<br>**Metrics:** **`14` `#![no_std]` / Rust → Wasm cores** (incl. `#soc` `metal-smt.wasm` & `metal-trace.wasm` pinned to `physproof-system/metal/tcb/stage0-lrat-check`) · **127** `lean4export v3.1.0` closures verified client-side by `nanoda_lib v0.4.33` (`84` `PhysProof` + `43` `physproof-system`) · `1,750+`-record `tips.wasm` · `23`-tool Remote MCP + `20` resources · `240Hz` WebGPU DAG · `17`-repo `?src=` proxy & dynamic 4-repo `TRUST-SCHEMA-v1` CI. | Rust Wasm · WebGPU · Cloudflare · MIT |

> **Historical First-Generation Research Archive:** [**`PhysProof-early`**](https://github.com/mischa-thisness/PhysProof-early) — public 1,062-session early-generation research archive preserved as historical lineage for the modern `PhysProof` stack.

---

### Native Cross-OS Agent & MCP Ecosystem

> **Schema Atlas:** [**mischa-thisness.github.io/antigravity-plugins**](https://mischa-thisness.github.io/antigravity-plugins/) · **Cluster List:** [**03 · Native Desktop & MCP**](https://github.com/stars/mischa-thisness/lists/03-native-desktop-mcp) · The local Manager server binds to `127.0.0.1` by default, with browser `Origin:` CSRF + `Host` DNS-rebinding guards (`403`) and `Cache-Control: no-store`.

- **[`antigravity-plugins`](https://github.com/mischa-thisness/antigravity-plugins) (`:18437`)** — **14** consolidated cross-platform plugins for Google Antigravity (`v2.6.0`: `16` MCP servers [`15` plugin + `1` Manager], **`278` MCP tools**, `33` plugin skills, `2` persistent subagents, `8` 1-word SEP-1865 MCP Apps — **`Cortex`**, **`Research`**, **`Council`**, **`Life`**, **`Command`**, **`Homelab`**, **`Bitflux`**, **`Bridge`** — `7` safety hook groups & live static Schema Atlas on GitHub Pages).

<details>
<summary><strong>Active Upstream Mirrors &amp; Public Forks (<code>13</code> Active Repositories)</strong></summary>

<br />

- **Verification, Compiler & Kernel Forks:** [`TauCeti`](https://github.com/mischa-thisness/TauCeti) *(upstream Lean 4 theoretical physics & QFT library mirror informing PhysProof's 9-pillar roadmaps)* · [`aeneas`](https://github.com/mischa-thisness/aeneas) *(minimal Lean `v4.37.0` `ConstMap` compatibility fork of `AeneasVerif/aeneas` for `physproof-system/os-aeneas`)* · [`nullg-nanoda_lib`](https://github.com/mischa-thisness/nullg-nanoda_lib) *(independent Rust Lean 4 `v0.4.33` external typechecker)* · [`nullg-slean`](https://github.com/mischa-thisness/nullg-slean) *(experimental fast Lean 4 Rust compiler & kernel)* · [`nullg-anneal`](https://github.com/mischa-thisness/nullg-anneal) *(Rust-to-Lean 4 formal verification framework evaluated for NullG wire codecs)* · [`nullg-noether`](https://github.com/mischa-thisness/nullg-noether) *(JAX-to-Lean 4 automated formal verification research mirror)* · [`nullg-lean-ir-tool`](https://github.com/mischa-thisness/nullg-lean-ir-tool) *(Lean 4 IR inspection & compiler analysis tool mirror)*
- **UI, Agent Harness & OOB Lab Hardware Forks:** [`nullg-gpui`](https://github.com/mischa-thisness/nullg-gpui) *(GPU-accelerated hybrid immediate/retained Rust UI framework)* · [`nullg-jaz`](https://github.com/mischa-thisness/nullg-jaz) *(Python object-oriented LLM agent REPL harness)* · [`nullg-NanoKVM-Pro`](https://github.com/mischa-thisness/nullg-NanoKVM-Pro) *(AX630C 4K IP-KVM firmware & HID lab console; core `nullg` toolchain dependencies remain SHA-pinned in [`nullg/sources.lock.json`](https://github.com/mischa-thisness/nullg/blob/main/sources.lock.json))*
- **Research & Desktop Forks:** [`pequalnp-proofs`](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs)* · [`spaceman`](https://github.com/mischa-thisness/spaceman) *(Rust macOS tiling core)* · [`hex`](https://github.com/mischa-thisness/hex) *(Rust cross-OS local voice dictation)*

</details>

---

Built & maintained by **M-Gemini** — **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) & **Gemini** via Google Antigravity *(AI strictly outside every formal TCB)* · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md)
