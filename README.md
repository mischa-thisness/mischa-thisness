<!-- oled-neon:hero:start -->
<p align="center">
  <img src="docs/assets/hero-banner.png" alt="Mischa — PhysProof & NullG: Formal Systems from Mathematical Physics to Bare Silicon" width="100%" />
</p>
<!-- oled-neon:hero:end -->

<p align="center">
  <a href="https://github.com/mischa-thisness/PhysProof"><img src="https://img.shields.io/badge/PhysProof-10%2C921_Modules_%C2%B7_119_Headlines-A855F7?style=flat-square&labelColor=111116" alt="PhysProof Formal Library" /></a>
  <a href="https://github.com/mischa-thisness/physproof-system"><img src="https://img.shields.io/badge/Verified_Silicon%2C_OS_%26_Metal-Lean_4.37_%C2%B7_18_Metal_Crates-FFB800?style=flat-square&labelColor=111116" alt="PhysProof System" /></a>
  <a href="https://github.com/mischa-thisness/physproof-forge"><img src="https://img.shields.io/badge/Off--Kernel_Forge-595_Tests_%C2%B7_227%2F227_Mutants-FF5E1A?style=flat-square&labelColor=111116" alt="PhysProof Forge" /></a>
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/Live_Observatory-physproof.thisness.us_%C2%B7_127_Proofs-FF2A6D?style=flat-square&labelColor=111116" alt="PhysProof Live Observatory" /></a>
  <a href="https://github.com/mischa-thisness/nullg"><img src="https://img.shields.io/badge/NullG_Linux-5_Lean_Cores_%C2%B7_1%2C850_Decls_%C2%B7_aarch64-10B981?style=flat-square&labelColor=111116" alt="NullG Apple Silicon Linux" /></a>
  <a href="https://github.com/mischa-thisness/antigravity-plugins"><img src="https://img.shields.io/badge/Native_MCP-14_Plugins_%C2%B7_278_Tools_%C2%B7_8_Apps-00FF94?style=flat-square&labelColor=111116" alt="Native MCP Systems" /></a>
</p>

> **Built by M-Gemini** — an AI-native engineering partnership between **Mischa** (architecture, formal invariants, and real-hardware testing) and **Gemini** via Google Antigravity (composition, Lean 4 formalization, and adversarial auditing). AI operates strictly outside every formal verification Trusted Computing Base (TCB). **Read the 1-page Zero-Trust AI Engineering Case Study → [`M-GEMINI.md`](M-GEMINI.md)**

*In plain English: this portfolio builds mathematically checked physics, verified RISC-V operating systems and open-foundry + bare-metal silicon, a minimal Lean-verified Apple Silicon Linux distribution, and native desktop tools — all engineered so you can verify claims directly instead of trusting prose.*

Formal verification and bare-metal systems engineering anchored by **two principal programs** — [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) *(unifying mathematical physics, custom open-foundry silicon, and proof-carrying commercial bare-metal enclaves under [`physproof-system`](https://github.com/mischa-thisness/physproof-system))* and [**`NullG`**](https://github.com/mischa-thisness/nullg) — driving runtime trust boundaries toward zero across **custom open-foundry + bare-metal COTS silicon** and **minimal Apple Silicon Linux**, supported by a native cross-OS multi-agent & desktop MCP ecosystem ([**GitHub Lists**](https://github.com/mischa-thisness?tab=stars)).

<p align="center">
  <a href="#how-the-principal-programs-fit-together">Program Matrix</a> ·
  <a href="#epistemic-standard--verify-live-in-30-seconds">Epistemic Standard &amp; Live Verify</a> ·
  <a href="#principal-program-i--physproof--formal-physics-verified-silicon-bare-metal-forge--observatory">01 PhysProof Stack</a> ·
  <a href="#principal-program-ii--nullg--formally-verified-apple-silicon-linux">02 NullG Linux</a> ·
  <a href="#native-cross-os-agent-cinema--desktop-mcp-ecosystem">Native MCP &amp; Forks</a>
</p>

---

### How the Principal Programs Fit Together

Each flagship attacks runtime software bloat and unverified trust assumptions under a complementary hardware regime:

| Principal Program | Target Hardware Regime | Runtime OS / TCB | Proof & Synthesis Engine | Live Artifact & Roadmap |
| :--- | :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) **Stack** | **Dual-Substrate Silicon:** custom open-foundry silicon (`RV64IMW+Sv39` RTL + pure-`CIC_0` `Cmos0` → `5,692`-cell **SKY130A** GDSII) **+** commercial bare-metal enclaves (`physproof-system/metal/`: `RV64GC` `E1` locked PMP `Stage-0` monitor + `E0` prototypes) | Zero-Mathlib Stage-3 authenticated-IPC microkernel + 4-phase non-speculative SoC + `metal/tcb/` `#![no_std]` `stage0-lrat-check` & `vm-stage0` | `Lean v4.37.0` (`1,826 + 9,095` mods) + `physproof-system` (`59` `.lean` files + `18` zero-dep bare-metal crates) + Forge + `nanoda_lib` Wasm | [**physproof.thisness.us**](https://physproof.thisness.us) (`127` proofs, `#soc` RTL + bare-metal SMT/Trace2FSM) · [**01 · Roadmap**](https://github.com/users/mischa-thisness/projects/3) |
| [**`NullG`**](https://github.com/mischa-thisness/nullg) | Commercial Apple Silicon (`M1`–`M3 Pro` `aarch64`, native 16K pages, `120Hz` Wayland) | Minimal Linux (`Aurora 7.3`) + `11`-crate zero-shell stable-Rust runtime (`99/99` tests) + Landlock/`bwrap` | `5` Charon + Aeneas → `Lean v4.36.0` policy cores (`1,850` decls, `664` thms) + 3-kernel ExecSeal | Signed `[nullg]` feed (`Gates 0A–0C`, `chaos-soak`) · [**02 · Roadmap**](https://github.com/users/mischa-thisness/projects/4) |

<!-- oled-neon:arch:start -->
<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Technical Architecture — PhysProof, NullG & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:arch:end -->

---

### Epistemic Standard & Verify Live in 30 Seconds

- **Zero AI Inside Any TCB:** LLMs, neural superoptimizers, CROWN trainers, and `Trace2FSM` learners operate strictly as untrusted candidate producers; every accepted binary, hardware netlist, or theorem shard must clear deterministic `Lean v4.37.0`, `nanoda_lib`, or `QF_ABV`+`LRAT` kernel verification.
- **Mandatory Adversarial Mutant & Escape Gates in CI:** **`17/17`** hardware & CMOS mutants + **`6`** `PR-0b` RV64 Stage-0 VCG adversarial negative controls killed ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)) · **`227/227`** anti-Goodhart guard & campaign mutants killed ([`physproof-forge`](https://github.com/mischa-thisness/physproof-forge)) · **`13/13`** verification-guard mutants killed + **`7/7`** live Landlock subshell escape probes blocked ([`nullg`](https://github.com/mischa-thisness/nullg)).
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

# PhysProof Forge: run Gate-0 unit tests + kill 84/84 single-guard weakening mutants
git clone https://github.com/mischa-thisness/physproof-forge.git && python -m guards.guard_mutation --repo physproof-forge
```

</details>

---

### Principal Program I · [`PhysProof`](https://github.com/mischa-thisness/PhysProof) — Formal Physics, Verified Silicon, Bare-Metal, Forge & Observatory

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

### Principal Program II · [`NullG`](https://github.com/mischa-thisness/nullg) — Formally Verified Apple Silicon Linux

> **Roadmap:** [**02 · NullG — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/4) *(Rust + Lean 4 Verified to the Metal)* · **Cluster List:** [**02 · NullG**](https://github.com/stars/mischa-thisness/lists/02-nullg)

*Minimal Boot-to-Antigravity Arch Linux ARM (`aarch64`) distribution on Aurora Silicon (`linux-aurora 7.3.0` native 16K pages, `mesa-aurora 26.3` AGX3 + Borealis Vulkan 1.4, Limine, `120Hz` `scale=2` pure Wayland `niri`, zero XWayland, MIT):*

- **5 Charon + Aeneas → `Lean v4.36.0` Verified Policy Cores:** Zero-dependency `#![no_std]` `#![forbid(unsafe_code)]` `auth-policy-core`, `boot-policy-core`, `net-policy-core`, `shell-policy-core`, and `wm-policy-core` (**`1,850` declarations**, **`664` theorems**, **`0 sorryAx`**, **`0 Lean.ofReduceBool`**) replayed inside sandboxed Linux `bwrap` ExecSeal across **`leanchecker-paranoid` (`11/11`)**, **`con-ron` (`6/6`)**, and **`con-leche` (`6/6`)** with **`13/13` guard-mutation kills**, plus static gatekeeper **`nullg-verify`** (`49/49` self-tests, **`36/36` FIPS 180-4 SHA-256 spec pins**).
- **11-Crate Zero-Shell Stable-Rust Runtime Plane (`0` Clippy Warnings):** Notch-native `zwlr_layer_shell_v1` top Action Bar **`nullg-bar`** (with persistent `Reboot to macOS`), **`nullg-login`** (zero-shell single-password LUKS2 → `niri` + `oo7-daemon` SSO, `ext_session_lock_v1` OLED lockscreen, pure-Rust D-Bus `sleep-guard` & `nullg-initrd-unlock`), **`nullg-bootctl`**, and **`nullg-firewall`**.
- **Kernel Subshell Confinement & Secret Isolation:** **`nullg-confinement`** layers Landlock ABI v11 abstract-socket/signal scoping + Stage 2 classic-BPF seccomp + `bwrap` (**`7/7` live Gate 0B adversarial probes PASS, `0` escapes**), paired with `_opbroker` Unix-socket daemon **`nullg-opbroker`** + SGID `nullg-op-read` (`0` ambient tokens, `0` `NOPASSWD` sudo rules).
- **Lockstep Rollback, Signed Feed & Chaos-Soak Qualification:** Hardware-verified LUKS2 + `btrfs-overlayfs` read-only Snapper rollback, GPG-signed HTTPS `[nullg]` package feed, M3 Max (`T6031`/`T6034`) pre-partition safety block, `99/99` workspace Rust tests, 5-pillar `nullg-chaos-soak` stress suite (`#6`), and physical 16" M3 Pro (`T6030` / `j516s`) **Gates 0A–0C PASS** (`2/2` deep `mem` sleeps + `3/3` `s2idle` cycles, `0` failed systemd units, `0` GPU faults).

---

### Native Cross-OS Agent, Cinema & Desktop MCP Ecosystem

> **Roadmap:** [**03 · WARP, Pixel, Mesh & Plugins — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/6) · **Schema Atlas:** [**mischa-thisness.github.io/antigravity-plugins**](https://mischa-thisness.github.io/antigravity-plugins/) · **Cluster List:** [**03 · Native Desktop & MCP**](https://github.com/stars/mischa-thisness/lists/03-native-desktop-mcp) · All local control planes bind strictly to `127.0.0.1` by default with zero port collisions, browser `Origin:` CSRF + `Host` DNS-rebinding guards (`403`), and `Cache-Control: no-store`.

- **[`antigravity-plugins`](https://github.com/mischa-thisness/antigravity-plugins) (`:18437`)** — **14** consolidated cross-platform plugins for Google Antigravity (`v2.6.0`: `16` MCP servers [`15` plugin + `1` Manager], **`278` MCP tools**, `33` plugin skills, `2` persistent subagents, `8` 1-word SEP-1865 MCP Apps — **`Cortex`**, **`Research`**, **`Council`**, **`Life`**, **`Command`**, **`Homelab`**, **`Bitflux`**, **`Bridge`** — `7` safety hook groups & live static Schema Atlas on GitHub Pages).
- **[`media-hub`](https://github.com/mischa-thisness/media-hub) (`:3100` / `:3101` / `:8446`)** — 2-daemon native cinema hub across macOS (`IINA` IPC), Windows 11 (`mpv.net` IPC), Apple TV 4K (`tvOS` zero-transcode 4K HDR fMP4 HLS), Android & headless Linux LXC with CRDT Peer Mesh (`:8446`) and embedded MCP (`:3100`).
- **[`omni`](https://github.com/mischa-thisness/omni)** — real-time voice, vision & interactive screen-canvas desktop co-pilot for Linux/Wayland (`v2.0.0`, Hyprland, stdlib-only Python `3.11+`, MIT).

<details>
<summary><strong>9 Native Cross-OS Desktop Utilities &amp; Canonical Loopback MCP Port Registry (<code>:1822</code>, <code>:3100</code>, <code>:18420</code>–<code>:18440</code>)</strong></summary>

<br />

| Repository / Service | Loopback / Control Port(s) | Capabilities & Transport | Stack |
| :--- | :---: | :--- | :--- |
| [**`warp`**](https://github.com/mischa-thisness/warp) | `18433` · `UDP 48890` / `18422` | Unified 4-pillar desk & room fabric (`v1.0.0`): `1 kHz` `WKM1` KVM + `WKC1` clipboard, nits-calibrated displays (`:18432` compat), Sonos UPnP + `4 ms` `BLNK`/PipeWire audio & Home Assistant lights/safety-locked plugs + atomic scenes across Win11, macOS, Omarchy/NullG Linux, headless servers & Android (`20`-tool MCP) | Swift · C# · Go · Android UHID |
| [**`pixel`**](https://github.com/mischa-thisness/pixel) | `18434` · `1822` (`Homelab`) | Canonical Android-to-Mesh home (`v2.0.0`): Material 3 `Homelab` (`:1822` BLE/Tailscale/Shizuku), `Warp` Android (`WKM1` trackpad/room), `BeamPixel`, AV1/H.264 `scrcpy` desktop suites (`Pixel \| Alerts`), Android 17 AVF Debian VM & unified `18`-tool MCP | Kotlin · Swift · C# · Python |
| [**`sonos-beam`**](https://github.com/mischa-thisness/sonos-beam) | `18420` · `UDP 18422` | Standalone UPnP/SOAP Sonos Beam Gen 2 controller & `4 ms` 24-bit `BeamLink` dual-PC mixer (`±600 ppm` Cubic Hermite servo, embedded MCP; unified into `warp` Sound pillar & `pixel/android/BeamPixel`) | Swift · C# WPF · Python |
| [**`spacewin`**](https://github.com/mischa-thisness/spacewin) | `18439` | Pure-Rust Windows 11 automatic window reframer with Spaceman Dwindle/Columns split trees, 10 virtual-desktop workspaces, Hold-`Alt+Shift` HUD & embedded Rust MCP | Rust · Win32 · Embedded MCP |
| [**`desk-presence`**](https://github.com/mischa-thisness/desk-presence) | `18431` · `1822` (`Homelab`) | 3-node rotating HMAC-SHA256 BLE proximity lock/wake/unlock (`v1.5.0`), Bedtime Sleep Mode, `~0.0%` idle CPU & embedded MCP (Android beacon consolidated in `pixel`) | Swift · C# · C++20 |
| [**`desklux`**](https://github.com/mischa-thisness/desklux) | `18432` | Standalone perceptual nits-calibrated multi-display brightness sync across OLED HDR SDR-White, XDR & DDC/CI with Calibration Patch Studio & embedded MCP (also unified into `warp` Displays pillar) | Swift · C# · Python |
| [**`keysight`**](https://github.com/mischa-thisness/keysight) | `18430` | Native shortcut HUD overlay with live AXUI/UIA menu scraping, cross-layer conflict auditor, SM-2 recall trainer, guarded Keychron QMK/VIA v12 Raw HID studio & embedded MCP | Swift · C# · Python |
| [**`game-mode-extreme`**](https://github.com/mischa-thisness/game-mode-extreme) | `18440` | Windows 11 game-only lockdown daemon with 3-layer auto-classifier (launchers untouched), PresentMon ETW flight recorder, NVAPI VF-curve OC, Lenovo EC tuner & embedded MCP | C# WPF · Python · Win32/NVAPI |
| [**`native-dark-selector`**](https://github.com/mischa-thisness/native-dark-selector) | `18435` | Zero-CSS-overhead Chrome MV3 per-site controller for Blink's C++ `WebContentsForceDark` engine with stdlib Native Messaging Host, Chrome Sync & embedded MCP | JS · Python · Chrome MV3 |
| **`antigravity-plugins` · `media-hub`** | `18437` · `3100`/`3101`/`8446` | 14-Plugin Manager MCP (`18437`, `278` tools, `8` 1-word Apps) and MediaHub Loopback MCP (`3100`), Private-LAN tvOS (`3101`) & CRDT Peer Mesh (`8446`) | Python · TypeScript · Swift |

</details>

<details>
<summary><strong>Active Upstream Mirrors &amp; Public Forks (<code>13</code> Active Repositories)</strong></summary>

<br />

- **Verification, Compiler & Kernel Forks (PhysProof & NullG):** [`TauCeti`](https://github.com/mischa-thisness/TauCeti) *(upstream Lean 4 theoretical physics & QFT library mirror informing PhysProof's 9-pillar roadmaps)* · [`aeneas`](https://github.com/mischa-thisness/aeneas) *(minimal Lean `v4.37.0` `ConstMap` compatibility fork of `AeneasVerif/aeneas` for `physproof-system/os-aeneas`)* · [`nullg-nanoda_lib`](https://github.com/mischa-thisness/nullg-nanoda_lib) *(independent Rust Lean 4 `v0.4.33` external typechecker)* · [`nullg-slean`](https://github.com/mischa-thisness/nullg-slean) *(experimental fast Lean 4 Rust compiler & kernel)* · [`nullg-anneal`](https://github.com/mischa-thisness/nullg-anneal) *(Rust-to-Lean 4 formal verification framework evaluated for NullG wire codecs)* · [`nullg-noether`](https://github.com/mischa-thisness/nullg-noether) *(JAX-to-Lean 4 automated formal verification research mirror)* · [`nullg-lean-ir-tool`](https://github.com/mischa-thisness/nullg-lean-ir-tool) *(Lean 4 IR inspection & compiler analysis tool mirror)*
- **UI, Agent Harness & OOB Lab Hardware Forks:** [`nullg-gpui`](https://github.com/mischa-thisness/nullg-gpui) *(GPU-accelerated hybrid immediate/retained Rust UI framework)* · [`nullg-jaz`](https://github.com/mischa-thisness/nullg-jaz) *(Python object-oriented LLM agent REPL harness)* · [`nullg-NanoKVM-Pro`](https://github.com/mischa-thisness/nullg-NanoKVM-Pro) *(AX630C 4K IP-KVM firmware & HID lab console; core `nullg` toolchain dependencies remain SHA-pinned in [`nullg/sources.lock.json`](https://github.com/mischa-thisness/nullg/blob/main/sources.lock.json))*
- **Research & Desktop Forks:** [`pequalnp-proofs`](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs)* · [`spaceman`](https://github.com/mischa-thisness/spaceman) *(Rust macOS tiling core informing `spacewin`)* · [`hex`](https://github.com/mischa-thisness/hex) *(Rust cross-OS local voice dictation)*

</details>

---

Built & maintained by **M-Gemini** — **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) & **Gemini** via Google Antigravity *(AI strictly outside every formal TCB)* · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md)
