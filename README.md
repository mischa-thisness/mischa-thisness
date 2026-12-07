<!-- oled-neon:hero:start -->
<p align="center">
  <img src="docs/assets/hero-banner.png" alt="Mischa — Formal Verification, Verified Silicon & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:hero:end -->

<p align="center">
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/Live_Observatory-physproof.thisness.us-FF2A6D?style=flat-square&labelColor=111116" alt="PhysProof Live Observatory" /></a>
  <a href="https://github.com/mischa-thisness/physproof-system"><img src="https://img.shields.io/badge/Verified_System-Lean_4_%C2%B7_RV64GC_%C2%B7_SKY130A-FFB800?style=flat-square&labelColor=111116" alt="PhysProof System" /></a>
  <a href="https://github.com/mischa-thisness/PhysProof"><img src="https://img.shields.io/badge/Formal_Physics-1%2C612%2B53_Modules_%C2%B7_41.8k_Thms-A855F7?style=flat-square&labelColor=111116" alt="PhysProof Formal Library" /></a>
  <a href="https://github.com/mischa-thisness/nullg-aurora"><img src="https://img.shields.io/badge/Apple_Silicon_Linux-NullG_Aurora_%C2%B7_aarch64-00E5FF?style=flat-square&labelColor=111116" alt="NullG Aurora" /></a>
  <a href="https://github.com/mischa-thisness/physproof-live"><img src="https://img.shields.io/badge/Wasm_Observatory-8_Rust_Cores_%C2%B7_nanoda__lib-FF5E1A?style=flat-square&labelColor=111116" alt="8 Rust Wasm Cores" /></a>
  <a href="https://github.com/mischa-thisness/antigravity-plugins"><img src="https://img.shields.io/badge/Native_MCP-14_Plugins_%C2%B7_9_Desktop_Apps-00FF94?style=flat-square&labelColor=111116" alt="Native MCP Systems" /></a>
</p>

Systems engineering across three tightly coupled frontiers: **end-to-end formally verified computing** — linking kernel-checked Lean `v4.36.0` mathematical physics ([`PhysProof`](https://github.com/mischa-thisness/PhysProof)) through a zero-Mathlib verified RV64GC microkernel and signed-off SKY130A open-silicon SoC ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)) into a bare-metal 240Hz Rust/Wasm verification observatory at [**physproof.thisness.us**](https://physproof.thisness.us) — alongside a **minimal-TCB Apple Silicon Linux distribution** ([`nullg-aurora`](https://github.com/mischa-thisness/nullg-aurora)) and **native cross-OS desktop, cinema, and multi-agent MCP systems**. Every software suite ships native platform builds (Swift/AppKit, C#/WPF, Rust/Win32, Go, Kotlin), collision-free `127.0.0.1` Streamable HTTP MCP + REST + OpenAPI 3.1 + SSE APIs, and machine-readable `SKILL.md` / `llms.txt` contracts.

<!-- oled-neon:arch:start -->
<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Technical Architecture — Formal Verification, Verified Silicon, Apple Silicon Linux & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:arch:end -->

---

### Formal Verification, Verified Silicon & Live Observatory

A cohesion-aligned 3-repository stack tracing machine-checked mathematical physics (Layer 6) down through a verified RISC-V ISA, bare-metal Sv39 microkernel, and signed-off SKY130A open silicon (Layers 1–4) into an independent client-side Wasm verifier (Layers 5 & 7), paired with a standalone quantum information library:

| Repository | Layer | Technical Highlights | Stack |
| :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Layer 6 · Formal Physics | Pure standalone `Lean v4.36.0` + Mathlib formalization (**1,612** project + **53** vendored modules, `748.6k` LOC, **41,867** theorems, `96.71%` locally pure, `0` `sorry` in definitions) across mathematical physics, quantum information, operator theory & algorithmic metatheory; kernel-checked `HeadlineScopeLedger`, `PP-XXXX` tags, `0F5X` premise witnesses, and direct Layer 6 ↔ Layers 2–3 bridges (`LandauerSiliconBridge` `PP-0027`, `SourceCodingItsCryptoBridge` `PP-0028`) | Lean 4 · Mathlib · CC0-1.0 |
| [**`physproof-system`**](https://github.com/mischa-thisness/physproof-system) | Layers 1–4 · [#os](https://physproof.thisness.us/#os) · [#soc](https://physproof.thisness.us/#soc) | Unified zero-Mathlib `Lean v4.36.0` strict 4-package diamond (`isa/` `PhysProofISA` ← `{os/ PhysProofOS, silicon/ PhysProofSoC}` ← `integration/` + isolated `os-aeneas/`): **179** kernel-checked theorems (`135` core OS + `13` Charon/Aeneas `#![no_std]` Rust refinement + `31` SoC/integration, **`0 sorry`**), Stage-3 live Sv39 two-domain authenticated-IPC microkernel ($\mathbb{F}_{2^{61}-1}$ Wegman–Carter MAC, `rustc 1.100.0` RV64GC translation validation, `8` byte-identical QEMU `virt`/Wasm ROMs), verified RTL IR → Verilog-2005 (`15,935 B`), 8-entry locked PMP, `CE`-gated Secret Vault SRAM, `custom-0` (`pp.mac61`/`pp.zeroize`), Landauer erasure CSRs, **16** compile-time `theoremToSiliconChain` edges, **9/9** killed HW mutants, **8/8** compositional `yosys equiv`, **10** RTL-verified ROMs, `soc.wasm` & signed-off **SKY130A** LibreLane `3.0.17` GDSII (`185.5 × 196.2 µm`, `5,692` PPLS cells, `0` DRC / `0` LVS) | Lean 4 · Rust · Verilog-2005 · SKY130A · MIT |
| [**`physproof-live`**](https://github.com/mischa-thisness/physproof-live) | Layers 5 & 7 · [Observatory](https://physproof.thisness.us) | Single-URL bare-metal verification observatory: `<20 ms` single-RTT cold boot (`2,702 B` / `1,293 B` Brotli-11 inlined `physproof.wasm`), **8** Rust → WebAssembly cores (`7` `#![no_std]` SIMD128 + unmodified upstream `nanoda_lib v0.4.33` Web Worker independently checking **26** `lean4export v3.1.0` closures client-side in `<250 ms`), `240Hz` WebGPU (`WGSL`) dependency DAG, forever append-only Durable Objects + R2 CRC32 NDJSON live Colab compile telemetry, `#os` & `#soc` (`1×–16×` SKY130A die) cockpits | Rust Wasm · WebGPU · Cloudflare · MIT |
| [**`lean-quantum-info`**](https://github.com/mischa-thisness/lean-quantum-info) | Quantum Info + MCP | PhysProof `Lean v4.32.2` compatibility fork of `Timeroot/Lean-QuantumInfo` (`82` modules, `2,110` decls) with `QuantumInfo.PhysProof` aggregator, CI axiom/closure guards & zero-dependency theorem/audit MCP (`:18438`) | Lean 4 · Mathlib · Python MCP |

---

### Apple Silicon Linux, Agent Plugins & Native Cinema Hub

| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`nullg-aurora`**](https://github.com/mischa-thisness/nullg-aurora) | Minimal Boot-to-Antigravity Arch Linux ARM (`aarch64`) distribution for Apple Silicon built on Aurora Silicon (`linux-aurora 7.3.0` native 16K pages, `mesa-aurora 26.3` AGX3/Borealis Vulkan 1.4, Limine): `120Hz` `scale=2` pure Wayland (`niri`, `greetd`, `oo7`, `sudo-rs`, `ntpd-rs`, `uutils`), hardware-tested LUKS2 + `btrfs-overlayfs` read-only Snapper rollback, Landlock/`bwrap` agent-subshell confinement + `_opbroker` credential isolation, M3 Max (`T6031`/`T6034`) pre-partition hardware safety gate, and **2** Charon + Aeneas → Lean `v4.36.0` verified policy cores (`boot-policy-core`, `net-policy-core`, `0 sorryAx`) | Shell · Rust · Lean 4 · aarch64 · MIT |
| [**`antigravity-plugins`**](https://github.com/mischa-thisness/antigravity-plugins) | **14** consolidated cross-platform plugins for Google Antigravity (`16` MCP servers, `230+` tools, `32` skills, `14` specialist subagents, `8` interactive SEP-1865 MCP Apps, `7` deterministic `PreToolUse` safety hooks): Adversarial Executive Council & Decision Ledger, Deep Research & Evidence Ledger, Homelab Stack NOC + Peer Mesh + Tailscale, Cortex Memory 2.2, Life OS v3.0, Command Deck, Colab Cloud Hub, Grok Bot Bridge & native OS/hardware bridges + zero-dependency stdlib Plugin Manager MCP (`:18437`) | Python · Node.js · MCP Apps · MIT |
| [**`media-hub`**](https://github.com/mischa-thisness/media-hub) | 2-daemon native cinema hub across macOS (`IINA` IPC), Windows 11 (`mpv.net` IPC), Apple TV 4K (`tvOS` zero-transcode 4K HDR fMP4 HLS), Android & headless Linux LXC with CRDT Peer Mesh (`:8446`) and embedded MCP (`:3100`) | TypeScript · Swift · C# · tvOS · MIT |

---

### Native Cross-OS Desktop & Hardware Utilities

Nine active native desktop utilities built for 1:1 macOS, Windows 11, and Android parity with collision-free loopback MCP servers:

| Repository | Focus | Stack |
| :--- | :--- | :--- |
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

- **Verification & Distro Toolchain Mirrors:** [`nullg-charon`](https://github.com/mischa-thisness/nullg-charon) *(Rust MIR extractor)* · [`nullg-aeneas`](https://github.com/mischa-thisness/nullg-aeneas) *(Rust → Lean 4 verifier)* · [`nullg-nanoda_lib`](https://github.com/mischa-thisness/nullg-nanoda_lib) *(independent Rust Lean 4 kernel)* · [`nullg-vane`](https://github.com/mischa-thisness/nullg-vane) *(Apple Silicon ANE Lean 4 verifier)* · [`nullg-smithay`](https://github.com/mischa-thisness/nullg-smithay) *(Rust Wayland compositor toolkit)* · [`nullg-lean4`](https://github.com/mischa-thisness/nullg-lean4) · [`nullg-rust`](https://github.com/mischa-thisness/nullg-rust)
- **Research & Desktop Forks:** [`pequalnp-proofs`](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs)* · [`spaceman`](https://github.com/mischa-thisness/spaceman) *(Rust macOS tiling core informing `spacewin`)* · [`hex`](https://github.com/mischa-thisness/hex) *(Rust cross-OS local voice dictation)*

---

Maintained by **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md)
