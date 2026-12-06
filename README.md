<p align="center">
  <img src="docs/assets/hero-banner.png" alt="Mischa — Formal Verification, Verified Silicon & Native MCP Systems" width="100%" />
</p>

<p align="center">
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/Live_Observatory-physproof.thisness.us-FF2A6D?style=flat-square" alt="PhysProof Live Observatory" /></a>
  <a href="https://physproof.thisness.us/#soc"><img src="https://img.shields.io/badge/Proof--to--Transistor-RV64IMW_%C2%B7_SKY130A-FFB800?style=flat-square" alt="PhysProof SoC" /></a>
  <a href="https://physproof.thisness.us/#riscv"><img src="https://img.shields.io/badge/Verified_OS-Lean_4_%C2%B7_RV64GC-A855F7?style=flat-square" alt="Lean OS" /></a>
  <img src="https://img.shields.io/badge/Wasm_Observatory-7_no__std_SIMD128_Cores-FF5E1A?style=flat-square" alt="7 Rust Wasm Cores" />
  <img src="https://img.shields.io/badge/Protocol-Streamable_MCP_%7C_REST_%7C_SSE-00E5FF?style=flat-square" alt="MCP" />
  <img src="https://img.shields.io/badge/Platforms-macOS_%C2%B7_Win11_%C2%B7_tvOS_%C2%B7_Android_%C2%B7_Linux-00FF94?style=flat-square" alt="Platforms" />
</p>

Engineering across two tightly coupled systems frontiers: **end-to-end formally verified computing** — spanning kernel-checked Lean 4 mathematical physics, a verified RV64GC microkernel, a Proof-to-Transistor RISC-V SoC targeting SKY130A silicon, and a bare-metal 240Hz Rust/Wasm verification observatory at [**physproof.thisness.us**](https://physproof.thisness.us) — alongside **native cross-OS hardware, cinema, and multi-agent MCP systems**. Every desktop utility ships native platform builds (Swift/AppKit, C#/WPF, Rust/Win32, Go, Kotlin), collision-free loopback Streamable HTTP MCP + REST + OpenAPI 3.1 + SSE APIs, and portable `SKILL.md` / `llms.txt` discovery.

<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Architecture — Formal Verification, Verified Silicon & Native MCP Systems" width="100%" />
</p>

---

### Flagship Stack: Theory → Verified OS → Silicon → Live Observatory

Four tightly coupled repositories trace machine-checked mathematical proofs all the way down to bare-metal firmware, synthesizable Verilog, open-source silicon, and an interactive in-browser kernel verifier:

| Repository | Layer | Highlights | Stack |
| :--- | :--- | :--- | :--- |
| [**`physproof-live`**](https://github.com/mischa-thisness/physproof-live) | Live Observatory · [physproof.thisness.us](https://physproof.thisness.us) | Single-URL bare-metal observatory: **7** `#![no_std]` Rust → Wasm SIMD128 cores, 240Hz WebGPU DAG, upstream `nanoda_lib` in-browser Lean 4 kernel verifier, live Google Colab compiler telemetry, `#riscv` & `#soc` cockpits on Cloudflare Workers/R2 | Rust Wasm · WebGPU · Cloudflare |
| [**`physproof-soc`**](https://github.com/mischa-thisness/physproof-soc) | Proof-to-Transistor SoC · [#soc](https://physproof.thisness.us/#soc) | Zero-Mathlib Lean 4 verified RISC-V SoC (`RV64IMW` + `Zicsr` + live 3-level Sv39 + 8-entry locked PMP + `CE`-gated Secret Vault SRAM + `custom-0` `pp.mac61`/`pp.zeroize` + Landauer erasure CSRs), `31` kernel theorems, `9/9` HW mutants rejected, Verilog-2005, `soc.wasm`, Lattice ECP5 & SKY130A | Lean 4 · Verilog-2005 · Rust Wasm · SKY130A |
| [**`lean-os`**](https://github.com/mischa-thisness/lean-os) | Verified RV64GC OS · [#riscv](https://physproof.thisness.us/#riscv) | Stage-3 live Sv39 two-domain authenticated-IPC microkernel (`148` kernel theorems, `0 sorry`, constant-time RV64M $\mathbb{F}_{2^{61}-1}$ Wegman–Carter MAC), Charon/Aeneas `#![no_std]` Rust refinement, real `rustc` RV64GC translation validation & 8 byte-identical QEMU `virt` / browser Wasm ROMs | Lean 4 · Rust · Charon/Aeneas · RV64GC |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Formal Physics Library | Pure standalone `Lean v4.36.0-rc2` + Mathlib formalization (**1,376** Lean modules + **53** vendored modules) of mathematical physics, quantum information, operator theory & algorithmic metatheory with kernel-checked axiom inventories, `PP-XXXX` tags & `HeadlineScopeLedger` | Lean 4 · Mathlib · CC0-1.0 |
| [**`lean-quantum-info`**](https://github.com/mischa-thisness/lean-quantum-info) | Quantum Info + Theorem MCP | PhysProof `Lean v4.32.2` compatibility fork of `Timeroot/Lean-QuantumInfo` (`82` modules, `2,110` decls) with `QuantumInfo.PhysProof` aggregator, Lean CI axiom/closure guards & zero-dependency theorem MCP (`:18438`) | Lean 4 · Mathlib · Python MCP |

*Research Lineage & Public Forks:* [**`physproof-site`**](https://github.com/mischa-thisness/physproof-site) *(archived — legacy Astro 5 monograph, superseded by `physproof-live`)* · [**`PhysProof-early`**](https://github.com/mischa-thisness/PhysProof-early) *(archived — 1,062-session historical research archive, journals & multi-agent provenance)* · [**`pequalnp-proofs`**](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs fork)* · [**`spaceman`**](https://github.com/mischa-thisness/spaceman) *(macOS tiling core powering `spacewin`)*.

---

### Agent Plugin Suite & Native Cinema Hub

| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`antigravity-plugins`**](https://github.com/mischa-thisness/antigravity-plugins) | **14 consolidated** cross-platform plugins for Google Antigravity (`16` MCP servers, `230+` tools, `32` skills, `14` specialist subagents, `8` interactive SEP-1865 MCP Apps, `7` deterministic safety hooks): Adversarial Executive Council & Decision Ledger, Deep Research & Evidence Ledger, Homelab Stack NOC + Peer Mesh + Tailscale, Cortex Memory 2.2, Life OS v3.0, Command Deck, Colab Cloud Hub, Grok Bot Bridge & native OS/hardware bridges + stdlib Plugin Manager MCP (`:18437`) | Python · Node.js · MCP Apps · MIT |
| [**`media-hub`**](https://github.com/mischa-thisness/media-hub) | 2-daemon multi-screen cinema hub across macOS (`IINA` IPC), Windows 11 (`mpv.net` IPC), Apple TV 4K (`tvOS` Liquid Glass + zero-transcode 4K HDR fMP4 HLS), Android & headless Linux NAS/LXC with CRDT Peer Mesh (`:8446`) and embedded MCP (`:3100`) | TypeScript · Swift · C# · tvOS · MIT |

---

### Native Cross-OS Desktop & Hardware Utilities

Nine native desktop utilities built for 1:1 macOS, Windows 11, and Android parity with embedded loopback MCP servers:

| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`sonos-beam`**](https://github.com/mischa-thisness/sonos-beam) | Local UPnP/SOAP Sonos Beam Gen 2 control center, 4 ms UDP `BeamLink` dual-PC mixer, optical/WASAPI fault recovery, `BeamPixel` & embedded MCP (`:18420`) | Swift · C# WPF · Kotlin · Python |
| [**`warpkm`**](https://github.com/mischa-thisness/warpkm) | 26-byte UDP (`WKM1`) software KVM + authenticated `WKC1` cross-OS clipboard sync over USB4 / LAN / Tailscale, Android `/dev/uhid` peer & embedded MCP (`:18433`) | Swift · C# · Go · Android UHID |
| [**`spacewin`**](https://github.com/mischa-thisness/spacewin) | Pure-Rust Windows 11 auto-tiling reframer with Spaceman split trees, native Win11 Virtual Desktops, 10 workspaces, Hold-`Alt+Shift` overlay & embedded Rust MCP (`:18439`) | Rust · Win32 · Embedded MCP |
| [**`desk-presence`**](https://github.com/mischa-thisness/desk-presence) | 3-node signed-HMAC BLE proximity lock/wake/unlock, Bedtime Sleep Mode, Tailscale Android HTTP bridge (`:1822`) & embedded MCP (`:18431`) | Swift · C# · C++20 · Android |
| [**`desklux`**](https://github.com/mischa-thisness/desklux) | Multi-display nits-calibrated OLED/XDR DDC/CI & HDR brightness sync, Calibration Patch Studio, keep-awake Display-Off & embedded MCP (`:18432`) | Swift · C# · Python |
| [**`pixel`**](https://github.com/mischa-thisness/pixel) | Cross-OS Android/Pixel companion suite with `scrcpy` AV1/H.264 mirroring, Flex Virtual Display, Wireless ADB self-heal, Bedtime Sleep, Termux mesh & embedded MCP (`:18434`) | Swift · C# · Shell · Python |
| [**`keysight`**](https://github.com/mischa-thisness/keysight) | Native shortcut HUD overlay, live menu/UIA scraper, conflict auditor, SM-2 trainer, guarded Keychron QMK/VIA Raw HID studio & embedded MCP (`:18430`) | Swift · C# · Python |
| [**`game-mode-extreme`**](https://github.com/mischa-thisness/game-mode-extreme) | Windows 11 game-only lockdown daemon, 3-layer auto-classifier, PresentMon ETW telemetry, NVAPI OC / Lenovo EC tuner, live GPU TDR pullback & embedded MCP (`:18440`) | C# WPF · Python · Win32/NVAPI |
| [**`native-dark-selector`**](https://github.com/mischa-thisness/native-dark-selector) | Zero-overhead Chrome MV3 per-site selector for native Blink Auto Dark Mode with cross-OS Native Messaging Host & MCP (`:18435`) | JS · Python · Chrome MV3 |

*Archived utility:* [**`bookcast`**](https://github.com/mischa-thisness/bookcast) *(archived — native macOS Apple Silicon 120Hz ScreenCaptureKit + VideoToolbox + WebCodecs PWA remote desktop server)*.

---

### Canonical Loopback MCP & Control Port Registry

All local control planes bind strictly to `127.0.0.1` by default with zero port collisions, browser `Origin:` CSRF rejection (`403`), and `Cache-Control: no-store`:

| Port | Service | Transport & Scope |
| :---: | :--- | :--- |
| `1822` | `DeskBridge` (`desk-presence` / `pixel`) | Tailscale-only Android Bearer HTTP bridge |
| `3100` / `3101` / `8446` | `media-hub` | Loopback API/Web/MCP (`3100`) · Private-LAN Apple TV (`3101`) · Peer Mesh (`8446`) |
| `18420` | `sonos-beam` | Local UPnP/SOAP controller + Embedded MCP + `BeamLink` (`UDP :18422`) |
| `18430` | `keysight` | Shortcut Overlay, Conflict Auditor & Keychron VIA Studio MCP |
| `18431` | `desk-presence` | Signed-HMAC BLE Proximity Daemon + Embedded MCP |
| `18432` | `desklux` | Multi-Display Nits Calibration & Brightness Sync MCP |
| `18433` | `warpkm` | 26-Byte UDP KVM + `WKC1` Clipboard MCP (`UDP :48890` / `TCP :48891`) |
| `18434` | `pixel` | Android/Pixel Companion Control MCP |
| `18435` | `native-dark-selector` | Chrome MV3 Native Messaging Host MCP |
| `18437` | `antigravity-plugins` | 14-Plugin Manager Stdio / Streamable HTTP MCP |
| `18438` | `lean-quantum-info` | Lean 4 Quantum Information Theorem & Axiom Audit MCP |
| `18439` | `spacewin` | Pure-Rust Win11 Auto-Tiling Reframer MCP |
| `18440` | `game-mode-extreme` | Win11 Game Lockdown & PresentMon Telemetry MCP |

---

Maintained by **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md)
