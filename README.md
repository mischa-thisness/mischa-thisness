<p align="center">
  <img src="assets/hero-banner.png" alt="Mischa · Sovereign Studio — Local-First Desktop, AI-Native MCP & Formal Physics" width="100%" />
</p>

<p align="center">
  <a href="https://physproof.thisness.us"><img src="https://img.shields.io/badge/PhysProof-physproof.thisness.us-E11D48?style=flat-square" alt="PhysProof" /></a>
  <img src="https://img.shields.io/badge/Architecture-100%25%20Local--First-10B981?style=flat-square" alt="Local-First" />
  <img src="https://img.shields.io/badge/Protocol-Streamable%20MCP%20%7C%20REST%20%7C%20SSE-6366F1?style=flat-square" alt="MCP" />
  <img src="https://img.shields.io/badge/Platforms-macOS%20%C2%B7%20Win11%20%C2%B7%20Android%20%C2%B7%20Linux-0EA5E9?style=flat-square" alt="Platforms" />
</p>

Building a **local-first, zero-cloud desktop continuity suite**, **AI-native MCP control planes**, and **kernel-checked Lean 4 mathematical physics**. Every desktop utility ships native platform builds (Swift/AppKit, C#/WPF, Rust/Win32, Go, Kotlin), loopback-first embedded Streamable HTTP MCP + REST + OpenAPI 3.1 + SSE APIs, portable `SKILL.md` / `llms.txt` discovery, and zero external cloud accounts.

---

### Sovereign Ecosystem Map

#### 1. Desktop & Hardware Continuity
| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`sonos-beam`**](https://github.com/mischa-thisness/sonos-beam) | Local UPnP/SOAP Sonos Beam Gen 2 control, 4 ms UDP `BeamLink` dual-PC mixer, optical/WASAPI recovery & `BeamPixel` | Swift · C# WPF · Kotlin · Python |
| [**`warpkm`**](https://github.com/mischa-thisness/warpkm) | 26-byte UDP (`WKM1`) KVM + authenticated `WKC1` cross-OS clipboard sync over USB4 / LAN / Tailscale | Swift · C# · Go · Android UHID |
| [**`spacewin`**](https://github.com/mischa-thisness/spacewin) | Pure-Rust Windows 11 auto-tiling reframer with Spaceman split trees, Win11 Virtual Desktops, 10 workspaces & Hold-`Alt+Shift` overlay | Rust · Win32 · Embedded MCP |
| [**`desk-presence`**](https://github.com/mischa-thisness/desk-presence) | 3-node signed-HMAC BLE proximity lock/wake/unlock, Bedtime Sleep Mode & Tailscale Android HTTP bridge (`:1822`) | Swift · C# · C++20 CP · Android |
| [**`desklux`**](https://github.com/mischa-thisness/desklux) | Multi-display nits-calibrated DDC/CI brightness sync, Calibration Patch Studio & instant display-off | Swift · C# · Python |
| [**`pixel`**](https://github.com/mischa-thisness/pixel) | Cross-OS Android/Pixel companion suite with `scrcpy`, Wireless ADB self-heal, Bedtime Sleep & Termux mesh | Swift · C# · Shell · Python |
| [**`keysight`**](https://github.com/mischa-thisness/keysight) | Native shortcut overlay, spaced-repetition trainer & guarded Keychron QMK/VIA studio | Swift · C# · Python |
| [**`game-mode-extreme`**](https://github.com/mischa-thisness/game-mode-extreme) | Windows 11 game-only lockdown daemon, 3-layer auto-classifier, PresentMon ETW telemetry & mid-session GPU TDR safety net | C# WPF · Python · Win32/NVAPI |
| [**`native-dark-selector`**](https://github.com/mischa-thisness/native-dark-selector) | Zero-overhead Chrome MV3 per-site Auto Dark Mode selector with cross-OS Native Messaging Host | JS · Python · Chrome MV3 |

#### 2. AI Agent Suite & Media
| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`antigravity-plugins`**](https://github.com/mischa-thisness/antigravity-plugins) | Consolidated 11-plugin cross-platform sovereign suite (Cortex Memory 2.0, Life OS v3.0, Command Deck, Pixel Bridge, Sonos, Beeper, Fastmail, Colab Hub, Grok Bot Bridge) | Python · Node.js · MCP Apps |
| [**`media-hub`**](https://github.com/mischa-thisness/media-hub) | Multi-screen cinema hub across macOS (`IINA`), Windows 11 (`mpv.net`), Apple TV 4K (`Liquid Glass`), Android & headless Linux NAS/LXC | TypeScript · Swift · C# · tvOS |

#### 3. Formal Physics & Quantum Information (Lean 4 + Mathlib)
| Repository | Focus | Stack |
| :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Pure standalone `Lean v4.36.0-rc2` + Mathlib library (`1,369` + `53` vendored modules) with kernel-checked axiom & statement-honesty ledgers | Lean 4 · Mathlib · CC0-1.0 |
| [**`physproof-site`**](https://github.com/mischa-thisness/physproof-site) | Astro 5 Swiss Architectural Monograph ([physproof.thisness.us](https://physproof.thisness.us)), 32-shard Lean reader, `/llms.txt` & corpus MCP server | Astro 5 · TypeScript · Python |
| [**`lean-quantum-info`**](https://github.com/mischa-thisness/lean-quantum-info) | PhysProof compatibility fork of `Timeroot/Lean-QuantumInfo` with `QuantumInfo.PhysProof` aggregator, Lean CI & AI-native theorem MCP | Lean 4 · Python |
| [**`PhysProof-early`**](https://github.com/mischa-thisness/PhysProof-early) *(archived)* | Complete 1,062-session historical research archive, journals & multi-agent provenance | Lean 4 · Python · CC0-1.0 |

---

### Canonical Loopback MCP & Control Port Registry

All local control planes bind strictly to `127.0.0.1` by default with zero port collisions, `Origin:` CSRF rejection, and `Cache-Control: no-store`:

| Port | Service | Transport & Scope |
| :---: | :--- | :--- |
| `1822` | `DeskBridge` (`desk-presence` / `pixel`) | Tailscale-only Android Bearer HTTP bridge |
| `3100` / `3101` | `media-hub` | Loopback API/Web (`3100`) · LAN/mDNS Apple TV (`3101`) |
| `18420` | `sonos-beam` | Local UPnP/SOAP controller + Embedded MCP + `BeamLink` |
| `18431` | `desk-presence` | BLE Proximity Daemon + Embedded MCP |
| `18432` | `desklux` | Multi-Display Brightness & Calibration MCP |
| `18433` | `warpkm` | Software KVM + `WKC1` Clipboard MCP (`UDP :48890` / `TCP :48891`) |
| `18434` | `pixel` | Android/Pixel Companion Control MCP |
| `18435` | `keysight` | Shortcut Overlay & Keychron Studio MCP |
| `18436` | `physproof-site` | Local Monograph & Lean Corpus MCP |
| `18437` | `native-dark-selector` | Chrome MV3 Native Messaging Host MCP |
| `18439` | `spacewin` | Pure-Rust Win11 Auto-Tiling Reframer MCP |
| `18440` | `game-mode-extreme` | Win11 Game Lockdown & Telemetry MCP |

---

<p align="center">
  <sub>Maintained by <b>Mischa</b> (<a href="https://github.com/mischa-thisness">@mischa-thisness</a>) · <a href="CHANGELOG.md">CHANGELOG.md</a></sub>
</p>
