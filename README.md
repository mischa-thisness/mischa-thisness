<!-- oled-neon:hero:start -->
<p align="center">
  <img src="docs/assets/hero-banner.png" alt="Mischa — Verified Metal, PhysProof & NullG: Formal Systems from Mathematical Physics to Bare Silicon" width="100%" />
</p>
<!-- oled-neon:hero:end -->

<p align="center">
  <a href="https://github.com/mischa-thisness/verified-metal"><img src="https://img.shields.io/badge/Verified_Metal-.pcbm_%C2%B7_x86__64_%2F_ARM64_%2F_RV64GC-00E5FF?style=flat-square&labelColor=111116" alt="Verified Metal" /></a>
  <a href="https://github.com/mischa-thisness/PhysProof"><img src="https://img.shields.io/badge/PhysProof-1%2C761_Modules_%C2%B7_38_Headlines-A855F7?style=flat-square&labelColor=111116" alt="PhysProof Formal Library" /></a>
  <a href="https://github.com/mischa-thisness/physproof-system"><img src="https://img.shields.io/badge/Verified_Silicon_%26_OS-322_Thms_%C2%B7_RV64GC_%C2%B7_SKY130A-FFB800?style=flat-square&labelColor=111116" alt="PhysProof System" /></a>
  <a href="https://github.com/mischa-thisness/physproof-forge"><img src="https://img.shields.io/badge/Off--Kernel_Forge-CROWN_BaB_%C2%B7_21%2F21_Guard_Mutants-FF5E1A?style=flat-square&labelColor=111116" alt="PhysProof Forge" /></a>
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/Live_Observatory-physproof.thisness.us_%C2%B7_56_Proofs-FF2A6D?style=flat-square&labelColor=111116" alt="PhysProof Live Observatory" /></a>
  <a href="https://github.com/mischa-thisness/nullg"><img src="https://img.shields.io/badge/NullG_Linux-5_Lean_Cores_%C2%B7_1%2C850_Decls_%C2%B7_aarch64-10B981?style=flat-square&labelColor=111116" alt="NullG Apple Silicon Linux" /></a>
  <a href="https://github.com/mischa-thisness/antigravity-plugins"><img src="https://img.shields.io/badge/Native_MCP-14_Plugins_%C2%B7_9_Desktop_Apps-00FF94?style=flat-square&labelColor=111116" alt="Native MCP Systems" /></a>
</p>

Formal verification and bare-metal systems engineering anchored by **three principal programs** that drive runtime trust boundaries toward zero — from machine-checked mathematical physics down to custom open silicon and commercial bare metal:

- **[`Verified Metal`](https://github.com/mischa-thisness/verified-metal) — Zero-OS Proof-Carrying Bare-Metal Synthesis:** Collapsing the 40M-line OS, driver, runtime, and networking stack on commercial **`x86_64`**, **`ARM64`** (Apple Silicon `M1`–`M4` & Snapdragon), **`RV64GC`**, and **100G/400G line-rate NIC** silicon via hypervisor Stage-2/`EPT` **`Trace2FSM`** peripheral learning, multi-ISA CEGIS superoptimization, **`QF_ABV`** symbolic bitvector-array refutation (`Bitwuzla` / `Z3`), and **`< 2,500`-LoC `Stage-0`** **`16–256 KB` `.pcbm`** admission in `< 5 ms`.
- **[`PhysProof`](https://github.com/mischa-thisness/PhysProof) — Proof-to-Silicon Physics, Off-Kernel Forge & 240Hz Wasm Observatory:** A cohesion-aligned verified computing stack linking **`1,761`-module** `Lean v4.36.0` mathematical physics ([`PhysProof`](https://github.com/mischa-thisness/PhysProof)) and zero-trust GPU CEGIS / exact `Q4.11` CROWN certificate synthesis ([`physproof-forge`](https://github.com/mischa-thisness/physproof-forge)) down through a **`322`-theorem** zero-Mathlib RV64GC Sv39 microkernel and signed-off **SKY130A** GDSII SoC ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)) into a **`10`-core** `#![no_std]` Rust/Wasm observatory & client-side `nanoda_lib` verifier at [**physproof.thisness.us**](https://physproof.thisness.us) ([**01 · Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3)).
- **[`NullG`](https://github.com/mischa-thisness/nullg) — Formally Verified Minimal-TCB Apple Silicon Linux (`aarch64`):** Boot-to-Antigravity Arch Linux ARM distribution on Aurora Silicon (`linux-aurora 7.3.0` native 16K pages, `mesa-aurora 26.3` Vulkan 1.4, `120Hz` pure Wayland) pairing an **`11`-crate** zero-shell stable-Rust runtime plane (`nullg-bar`, `nullg-login`, `nullg-bootctl`, `nullg-firewall`, `nullg-opbroker`, `nullg-confinement`, LUKS2 `btrfs-overlayfs` rollback) with **`5` Charon + Aeneas → `Lean v4.36.0` verified policy cores** (**`1,850` decls**, **`664` theorems**, `0 sorryAx`) ([**02 · Grand Roadmap**](https://github.com/users/mischa-thisness/projects/4)).

Supported by a **native cross-OS multi-agent & desktop MCP ecosystem** ([`antigravity-plugins`](https://github.com/mischa-thisness/antigravity-plugins), [`media-hub`](https://github.com/mischa-thisness/media-hub), and `9` native Swift/WPF/Rust/Kotlin utilities) shipping collision-free `127.0.0.1` Streamable HTTP MCP + REST + OpenAPI 3.1 + SSE control planes and machine-readable `SKILL.md` / `llms.txt` contracts (browsable by cluster via [**GitHub Lists**](https://github.com/mischa-thisness?tab=stars)).

<!-- oled-neon:arch:start -->
<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Technical Architecture — Verified Metal, PhysProof, NullG & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:arch:end -->

---

### Principal Program I · `Verified Metal` — Zero-OS Synthesis & Proof-Carrying Bare Metal

> **Cluster List:** [**00 · Verified Metal**](https://github.com/stars/mischa-thisness/lists/00-verified-metal)

Moving software modularity out of runtime OS/container/driver indirection and into compile-time formal specifications across commercial and consumer hardware that powers on today (requiring zero BootROM exploits and placing every neural model strictly outside the Trusted Computing Base):

| Repository | Scope | Technical Highlights | Stack |
| :--- | :--- | :--- | :--- |
| [**`verified-metal`**](https://github.com/mischa-thisness/verified-metal) | Zero-OS `.pcbm` Synthesis (`v0.1.0`) | 4-stage intent-to-bare-metal pipeline: **(1) `ICC` Intent-to-Capability Compiler** deriving minimal physical capability envelopes $\mathcal{C} = (W_{\text{RAM}}, W_{\text{MMIO}}, W_{\text{DMA}}, E_{\text{net}}, T_{\text{WCET}})$ with unrequired peripherals physically unmapped; **(2) `Trace2FSM` Hypervisor Peripheral Learning** trapping vendor OS MMIO/IRQ/IOMMU traces under ARM64 `EL2` Stage-2 (`m1n1` / Snapdragon) or `x86_64` `EPT`/`NPT` + active $L^*$ induction into deterministic Mealy **`.hcd`** hardware contracts; **(3) Total Bounded `VM-IR` & Multi-ISA CEGIS** (`AVX-512`/`AVX2`, ARM `NEON`/`SVE2`, `RVV 1.0`, zero dynamic heap, ranking-witness WCET) discharged across all $2^N$ inputs via **`QF_ABV` symbolic bitvector-array refutation** (`Bitwuzla` / `Z3`, **`5/5` adversarial mutants killed** in CI); and **(4) `16–256 KB` `.pcbm` Bundles** admitted in **`< 5 ms`** by a **`< 2,500`-LoC `Stage-0` Resident Monitor** locking Apple `DART`, ARM `SMMUv3`, Intel `VT-d` / `AMD-Vi` IOMMUs & Stage-2/`EPT`/NAPOT `PMP` firewalls across **Apple Silicon (`M1`–`M4`)**, **Intel/AMD `x86_64`**, **Snapdragon/`ARM64`**, **`RV64GC`** & **100G/400G ConnectX/E810 NICs** | Z3 / Bitwuzla `QF_ABV` · x86_64 · ARM64 · RV64GC · MIT |

---

### Principal Program II · `PhysProof` — Formal Physics, Verified Silicon, Forge & Observatory

> **Unified Multi-Repo Tracker:** [**01 · PhysProof — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3) *(Grand Timeline · Execution Board · By Stack Layer · Council Gates)* · **Cluster List:** [**01 · PhysProof Stack**](https://github.com/stars/mischa-thisness/lists/01-physproof-stack)

A cohesion-aligned verified computing stack tracing machine-checked mathematical physics (Layer 6) and zero-trust off-kernel synthesis (Layer 6.5) down through a verified RISC-V ISA, bare-metal Sv39 microkernel, and signed-off SKY130A open silicon (Layers 1–4) into an independent client-side Wasm verifier (Layers 5 & 7), paired with a standalone quantum information library:

| Repository | Layer | Technical Highlights | Stack |
| :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Layer 6 · Formal Physics | Pure standalone `Lean v4.36.0` + Mathlib + TauCeti formalization (**1,667** project + **94** vendored = **1,761** modules, `63,722` linted declarations, **38** graded headlines [`whole=15`, `clauses=4`, `conditional_on=1`, `toy_model=18`], **99** `PP-XXXX` tags, `0` errors across all **`8`** root linters, `0` forbidden escape hatches, `0` sorry-carrying defs) across mathematical physics, operator theory, quantum information, Track 3 `E4` raw-data Bell bridge (`PP-0035`), Track 5A/5B symplectic & 592-cell neural control (`PP-0030`–`PP-0034`), α/SDP-CROWN (`PP-0036`, `PP-0155`, `PP-0156`), QKD-M1 (`PP-0037`), Riesz–Fredholm (`PP-0038`), Wave 2 Class A `TheoryCerts` (`Mvw2Pilot`, `UvZPrimeLeptoquark`), `piso-audit` (`PP-0161`), **262** empirical predictions & **95** formal refutations (`346` locked citations), and direct L6 ↔ L2/L3 silicon bridges (`PP-0027`–`PP-0029`) | Lean 4 · Mathlib · CC0-1.0 |
| [**`physproof-system`**](https://github.com/mischa-thisness/physproof-system) | Layers 1–4 · [#os](https://physproof.thisness.us/#os) · [#soc](https://physproof.thisness.us/#soc) | Unified zero-Mathlib `Lean v4.36.0` strict 4-package diamond (`isa/` `PhysProofISA` ← `{os/ PhysProofOS, silicon/ PhysProofSoC}` ← `integration/` + isolated `os-aeneas/`, `v0.7.0`): **322** CI axiom-gated theorems (`258` ISA/OS + `13` Aeneas + `47` SoC/integration + `4` `Custom0Lowering`, **`0 sorry`**, **`0` escape hatches**), Charon+Aeneas & live `rustc 1.100.0` RV64GC translation validation (`12/12`), Stage-3 Sv39 + 8-entry locked PMP authenticated-IPC microkernel ($\mathbb{F}_{2^{61}-1}$ Wegman–Carter MAC, offline & CEGIS RV64IM CT superoptimizers + 5-kernel ROM splicing, `11` QEMU `virt` / `10` RTL ROMs), verified RTL IR → Verilog-2005 (`pp_ct_mul_ctrl` 4-cycle CT mul, `CE`-gated Vault SRAM, `pp.mac61`/`pp.zeroize`), **18** `theoremToSiliconChain` edges, **11/11** killed HW mutants, **9/9** `yosys equiv`, **33/33** 1T Wasm-gated closures (**`0` legacy pins**) & signed-off **5,692-cell SKY130A** LibreLane `3.0.17` GDSII (`0` DRC / `0` LVS) | Lean 4 · Rust · Verilog-2005 · SKY130A · MIT |
| [**`physproof-forge`**](https://github.com/mischa-thisness/physproof-forge) | Layer 6.5 · Off-Kernel Forge | Zero-trust off-kernel synthesis & anti-Goodhart quarantine workbench (zero kernel authority): bit-identical `Q4.11` / `2^20` `Aff2` CROWN BaB mirror + GPU CEGIS certifying **`PP-0034`** (`592` gap-free cells / `16` Lean shards), Wave 1A asymmetric α-CROWN (`-36.4%` width) & rational SDP-CROWN dual-witness synthesizers, Gate 0 `rsi_guard.py` (`IMMUTABLE_PATHS` + `v2` transitive `statement_and_defs_sha256` cone pins) + kernel-level `lean4export 3.1.0` NDJSON Merkle-DAG cone pinning (`ndjson_pin.py`) + **`21/21` guard-mutation CI gate** + `spdx_audit.py` + 3-mode blind-review gate (`74/74` stdlib tests), and Wave 2 native Win11 pure-MIT SMEFT/WET + Real UV/BSM sweep (`Mvw2Pilot` & `UvZPrimeLeptoquark` Class A certs; all `G0`–`G2-Phase2` readiness gates cleared, autonomous RSI disabled by default) | Python · PyTorch · CROWN · MIT |
| [**`physproof-live`**](https://github.com/mischa-thisness/physproof-live) | Layers 5 & 7 · [Observatory](https://physproof.thisness.us) | Single-URL bare-metal Deep Obsidian OLED verification observatory (`v0.17.6`): `<20 ms` 1-RTT cold boot, **10** `#![no_std]` / Rust → WebAssembly cores (`9` repo crates: `physproof.wasm`, `edge.wasm`, `ui.wasm`, `log.wasm`, `graph.wasm`, `riscv.wasm`, `control.wasm`, `tips.wasm`, `kernel.wasm` + synced `soc.wasm`, with unmodified upstream `nanoda_lib v0.4.33` checking **56** `lean4export v3.1.0` closures client-side in `<250 ms`), `240Hz` WebGPU DAG (`PPLG v3`), paired Module Dossier + Beautified Lean 4 & Markdown Viewers, `#os`, `#soc`, `#control`, 4-tab `#lab`, `#journal`, `#telemetry` `ui.wasm` histograms, split-`PPLE v1` `#engine` Wave 2 observatory, stateless Remote MCP (`9` tools + `7` resources at `mcp.physproof.thisness.us`), `/llms-full.txt` & air-gapped Ed25519 attestation | Rust Wasm · WebGPU · Cloudflare · MIT |
| [**`lean-quantum-info`**](https://github.com/mischa-thisness/lean-quantum-info) | Quantum Info + MCP | PhysProof `Lean v4.32.2` compatibility fork of `Timeroot/Lean-QuantumInfo` (`82` modules, `2,110` decls) with `QuantumInfo.PhysProof` aggregator, CI axiom/closure guards & zero-dependency theorem/audit MCP (`:18438`) | Lean 4 · Mathlib · Python MCP |

---

### Principal Program III · `NullG` — Formally Verified Minimal-TCB Apple Silicon Linux

> **NullG Tracker:** [**02 · NullG — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/4) *(Rust + Lean 4 Verified to the Metal)* · **Cluster List:** [**02 · NullG**](https://github.com/stars/mischa-thisness/lists/02-nullg)

| Repository | Scope | Technical Highlights | Stack |
| :--- | :--- | :--- | :--- |
| [**`nullg`**](https://github.com/mischa-thisness/nullg) | Apple Silicon Linux (`aarch64`, v3.2 Council-Hardened) | Minimal Boot-to-Antigravity Arch Linux ARM distribution on Aurora Silicon (`linux-aurora 7.3.0` native 16K pages, `mesa-aurora 26.3` AGX3 + Borealis Vulkan 1.4, Limine, `120Hz` `scale=2` pure Wayland `niri`, zero XWayland): **5 Charon + Aeneas → `Lean v4.36.0` verified `#![no_std]` `#![forbid(unsafe_code)]` policy cores** (`auth-policy-core`, `boot-policy-core`, `net-policy-core`, `shell-policy-core`, `wm-policy-core` — **`1,850` decls**, **`664` theorems**, Linux `bwrap` ExecSeal multi-kernel replay across `leanchecker-paranoid` **11/11** + `con-ron`/`con-leche` **6/6**, **`0 sorryAx`**, **`0 Lean.ofReduceBool`**, **`13/13`** guard-mutation kills) + static gatekeeper **`nullg-verify`** (`49/49` self-tests, **`36/36`** FIPS 180-4 SHA-256 spec pins); **11-crate zero-shell stable-Rust runtime plane** (`0` clippy warnings: notch-native `zwlr_layer_shell_v1` top Action Bar `nullg-bar` w/ `Reboot to macOS`, `nullg-login` single-password LUKS2 → `niri` + `oo7-daemon` SSO + `ext_session_lock_v1` lockscreen + pure-Rust D-Bus `sleep-guard` & `nullg-initrd-unlock`, `nullg-bootctl` LUKS2 + `btrfs-overlayfs` RO Snapper rollback, `nullg-firewall`, `nullg-opbroker` + SGID `nullg-op-read`, `nullg-confinement` Landlock ABI v11 + Stage 2 seccomp-BPF + `bwrap`); GPG-signed HTTPS `[nullg]` feed, M3 Max (`T6031`/`T6034`) pre-partition block & physical 16" M3 Pro (`T6030` / `j516s`) **Gates 0A–0C PASS** | Rust · Lean 4 · aarch64 · MIT |

---

### Multi-Agent Plugins, Native Cinema Hub & Cross-OS Desktop Utilities

> **Cluster List:** [**03 · Sovereign Desktop & MCP**](https://github.com/stars/mischa-thisness/lists/03-sovereign-desktop-mcp)

Multi-agent orchestration plugins, a zero-transcode 4K HDR cinema mesh, and nine active native desktop utilities built for 1:1 macOS, Windows 11, and Android parity with collision-free loopback MCP servers:

| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`antigravity-plugins`**](https://github.com/mischa-thisness/antigravity-plugins) | **14** consolidated cross-platform plugins for Google Antigravity (`16` MCP servers, `230+` tools, `32` skills, `14` specialist subagents, `8` interactive SEP-1865 MCP Apps, `7` deterministic `PreToolUse` safety hooks): Adversarial Executive Council & Decision Ledger, Deep Research & Evidence Ledger, Homelab Stack NOC + Peer Mesh + Tailscale, Cortex Memory 2.2, Life OS v3.0, Command Deck, Colab Cloud Hub, Grok Bot Bridge & native OS/hardware bridges + zero-dependency stdlib Plugin Manager MCP (`:18437`) | Python · Node.js · MCP Apps · MIT |
| [**`media-hub`**](https://github.com/mischa-thisness/media-hub) | 2-daemon native cinema hub across macOS (`IINA` IPC), Windows 11 (`mpv.net` IPC), Apple TV 4K (`tvOS` zero-transcode 4K HDR fMP4 HLS), Android & headless Linux LXC with CRDT Peer Mesh (`:8446`) and embedded MCP (`:3100`) | TypeScript · Swift · C# · tvOS · MIT |
| [**`sonos-beam`**](https://github.com/mischa-thisness/sonos-beam) | Direct UPnP/SOAP Sonos Beam Gen 2 controller, `4 ms` 24-bit UDP `BeamLink` dual-PC mixer with 4-pt Cubic Hermite `±600 ppm` drift servo, optical/WASAPI fault recovery, `BeamPixel` & embedded MCP (`:18420`) | Swift · C# WPF · Kotlin · Python |
| [**`warpkm`**](https://github.com/mischa-thisness/warpkm) | 26-byte binary UDP (`WKM1`) software KVM + authenticated `WKC1` cross-OS clipboard sync across macOS, Win11, Linux & Android (`/dev/uhid`) with automatic USB4 → LAN → Tailscale failover & embedded MCP (`:18433`) | Swift · C# · Go · Android UHID |
| [**`spacewin`**](https://github.com/mischa-thisness/spacewin) | Pure-Rust Windows 11 automatic window reframer with Spaceman Dwindle/Columns split trees, native Win11 Virtual Desktops, 10 workspaces, Hold-`Alt+Shift` HUD & embedded Rust MCP (`:18439`) | Rust · Win32 · Embedded MCP |
| [**`desk-presence`**](https://github.com/mischa-thisness/desk-presence) | 3-node rotating HMAC-SHA256 BLE proximity lock/wake/unlock, Bedtime Sleep Mode, Tailscale Android HTTP bridge (`:1822`) with `~0.0%` idle CPU & embedded MCP (`:18431`) | Swift · C# · C++20 · Android |
| [**`desklux`**](https://github.com/mischa-thisness/desklux) | Perceptual nits-calibrated multi-display brightness sync across OLED HDR SDR-White, XDR & DDC/CI (macOS + Win11), Calibration Patch Studio, keep-awake Display-Off & embedded MCP (`:18432`) | Swift · C# · Python |
| [**`pixel`**](https://github.com/mischa-thisness/pixel) | Cross-OS Android/Pixel desktop suite: AV1/H.264 `scrcpy` mirroring, Flex Virtual Display, 1080p60 webcam, DeskBeacon Wireless ADB self-heal, unified Displays nits tab & dual embedded MCP (`:18434` / `:18432`) | Swift · C# · Shell · Python |
| [**`keysight`**](https://github.com/mischa-thisness/keysight) | Native shortcut HUD overlay with live AXUI/UIA menu scraping, cross-layer conflict auditor, SM-2 recall trainer, guarded Keychron QMK/VIA v12 Raw HID studio & embedded MCP (`:18430`) | Swift · C# · Python |
| [**`game-mode-extreme`**](https://github.com/mischa-thisness/game-mode-extreme) | Windows 11 game-only lockdown daemon with 3-layer auto-classifier (launchers untouched), PresentMon ETW flight recorder, NVAPI VF-curve OC, Lenovo EC tuner, GPU TDR pullback & embedded MCP (`:18440`) | C# WPF · Python · Win32/NVAPI |
| [**`native-dark-selector`**](https://github.com/mischa-thisness/native-dark-selector) | Zero-CSS-overhead Chrome MV3 per-site controller for Blink's C++ `WebContentsForceDark` engine with stdlib Native Messaging Host, Chrome Sync & embedded MCP (`:18435`) | JS · Python · Chrome MV3 |

---

### Canonical Loopback MCP & Control Port Registry

All local control planes bind strictly to `127.0.0.1` by default with zero port collisions, browser `Origin:` CSRF rejection (`403`), and `Cache-Control: no-store`:

| Port | Service | Transport & Scope |
| :---: | :--- | :--- |
| `1822` | `DeskBridge` (`desk-presence` / `pixel`) | Tailscale-only Android Bearer HTTP bridge |
| `3100` / `3101` / `8446` | `media-hub` | Loopback API/Web/MCP (`3100`) · Private-LAN Apple TV (`3101`) · CRDT Peer Mesh (`8446`) |
| `18420` | `sonos-beam` | Local UPnP/SOAP controller + Embedded MCP + `BeamLink` (`UDP :18422`) |
| `18430` | `keysight` | Shortcut Overlay, Conflict Auditor & Keychron VIA v12 Studio MCP |
| `18431` | `desk-presence` | Rotating HMAC-SHA256 BLE Proximity Daemon + Embedded MCP |
| `18432` | `desklux` | Perceptual Nits Calibration & Multi-Display Brightness Sync MCP |
| `18433` | `warpkm` | 26-Byte UDP KVM + `WKC1` Clipboard MCP (`UDP :48890` / `TCP :48891`) |
| `18434` | `pixel` | Android/Pixel Companion Control MCP |
| `18435` | `native-dark-selector` | Chrome MV3 Blink Auto Dark Native Messaging Host MCP |
| `18437` | `antigravity-plugins` | 14-Plugin Manager Stdio / Streamable HTTP MCP |
| `18438` | `lean-quantum-info` | Lean 4 Quantum Information Theorem & Axiom Audit MCP |
| `18439` | `spacewin` | Pure-Rust Win11 Auto-Tiling Reframer MCP |
| `18440` | `game-mode-extreme` | Win11 Game Lockdown, PresentMon ETW & NVAPI Telemetry MCP |

---

### Active Upstream Mirrors & Public Forks

- **Verification, Compiler & Kernel Forks (PhysProof & NullG):** [`nullg-nanoda_lib`](https://github.com/mischa-thisness/nullg-nanoda_lib) *(independent Rust Lean 4 `v0.4.33` external typechecker)* · [`nullg-slean`](https://github.com/mischa-thisness/nullg-slean) *(experimental fast Lean `v4.36.0` Rust compiler & kernel)* · [`nullg-anneal`](https://github.com/mischa-thisness/nullg-anneal) *(Rust-to-Lean 4 formal verification framework evaluated for NullG wire codecs)*
- **UI, Agent Harness & OOB Lab Hardware Forks:** [`nullg-gpui`](https://github.com/mischa-thisness/nullg-gpui) *(GPU-accelerated hybrid immediate/retained Rust UI framework)* · [`nullg-jaz`](https://github.com/mischa-thisness/nullg-jaz) *(Python object-oriented LLM agent REPL harness)* · [`nullg-NanoKVM-Pro`](https://github.com/mischa-thisness/nullg-NanoKVM-Pro) *(AX630C 4K IP-KVM firmware & HID lab console)* *(core `nullg` toolchain dependencies remain SHA-pinned in [`nullg/sources.lock.json`](https://github.com/mischa-thisness/nullg/blob/main/sources.lock.json))*
- **Research & Desktop Forks:** [`pequalnp-proofs`](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs)* · [`spaceman`](https://github.com/mischa-thisness/spaceman) *(Rust macOS tiling core informing `spacewin`)* · [`hex`](https://github.com/mischa-thisness/hex) *(Rust cross-OS local voice dictation)*

---

Maintained by **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md)
