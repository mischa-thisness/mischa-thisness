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

Formal verification and bare-metal systems engineering anchored by **three principal programs** — [**`Verified Metal`**](https://github.com/mischa-thisness/verified-metal), [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof), and [**`NullG`**](https://github.com/mischa-thisness/nullg) — driving runtime trust boundaries toward zero across **commercial multi-ISA silicon**, **custom open-foundry hardware**, and **minimal Apple Silicon Linux**, supported by a native cross-OS multi-agent & desktop MCP ecosystem ([**GitHub Lists**](https://github.com/mischa-thisness?tab=stars)).

<p align="center">
  <a href="#how-the-three-principal-programs-fit-together">Three-Program Matrix</a> ·
  <a href="#epistemic-standard--verify-live-in-30-seconds">Epistemic Standard &amp; Live Verify</a> ·
  <a href="#principal-program-i--verified-metal--zero-os-proof-carrying-bare-metal">01 Verified Metal</a> ·
  <a href="#principal-program-ii--physproof--formal-physics-verified-silicon-forge--observatory">02 PhysProof Stack</a> ·
  <a href="#principal-program-iii--nullg--formally-verified-apple-silicon-linux">03 NullG Linux</a> ·
  <a href="#native-cross-os-agent-cinema--desktop-mcp-ecosystem">Native MCP &amp; Forks</a>
</p>

---

### How the Three Principal Programs Fit Together

Each flagship attacks runtime software bloat and unverified trust assumptions under a complementary hardware regime:

| Principal Program | Target Hardware Regime | Runtime OS / TCB | Proof & Synthesis Engine | Live Artifact & Roadmap |
| :--- | :--- | :--- | :--- | :--- |
| [**`Verified Metal`**](https://github.com/mischa-thisness/verified-metal) | Existing COTS silicon (`x86_64`, `M1`–`M4` & Snapdragon `ARM64`, `RV64GC`, 100G NICs) | **Zero OS** — `< 2,500`-LoC `Stage-0` monitor + `DART`/`SMMUv3`/`VT-d`/`PMP` locks | Stage-2/`EPT` `Trace2FSM` (`L*` `.hcd`) + Total `VM-IR` CEGIS + `QF_ABV` (`Bitwuzla`/`Z3`) | `16–256 KB` `.pcbm` (`< 5 ms` swap) · [**03 · Roadmap**](https://github.com/users/mischa-thisness/projects/5) |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) **Stack** | Custom verified open silicon (`RV64IMW+Sv39` RTL → `5,692`-cell **SKY130A** GDSII) | Zero-Mathlib Stage-3 authenticated-IPC microkernel + 4-phase non-speculative SoC | `Lean v4.36.0` (`1,761` modules + `322` system thms) + `Q4.11` CROWN Forge + Rust `nanoda_lib` Wasm | [**physproof.thisness.us**](https://physproof.thisness.us) (`56` proofs) · [**01 · Roadmap**](https://github.com/users/mischa-thisness/projects/3) |
| [**`NullG`**](https://github.com/mischa-thisness/nullg) | Commercial Apple Silicon (`M1`–`M3 Pro` `aarch64`, native 16K pages, `120Hz` Wayland) | Minimal Linux (`Aurora 7.3`) + `11`-crate zero-shell stable-Rust runtime + Landlock/`bwrap` | `5` Charon + Aeneas → `Lean v4.36.0` policy cores (`1,850` decls, `664` thms) + 3-kernel ExecSeal | Signed `[nullg]` feed (`Gates 0A–0C`) · [**02 · Roadmap**](https://github.com/users/mischa-thisness/projects/4) |

<!-- oled-neon:arch:start -->
<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="Mischa Full-Stack Technical Architecture — Verified Metal, PhysProof, NullG & Native MCP Systems" width="100%" />
</p>
<!-- oled-neon:arch:end -->

---

### Epistemic Standard & Verify Live in 30 Seconds

- **Zero AI Inside Any TCB:** LLMs, neural superoptimizers, CROWN trainers, and `Trace2FSM` learners operate strictly as untrusted candidate producers; every accepted binary, hardware netlist, or theorem shard must clear deterministic `Lean v4.36.0`, `nanoda_lib`, or `QF_ABV` kernel verification.
- **Mandatory Adversarial Mutant & Escape Gates in CI:** **`5/5`** `QF_ABV` PCBM mutants killed ([`verified-metal`](https://github.com/mischa-thisness/verified-metal)) · **`11/11`** RTL hardware & timing mutants killed ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)) · **`21/21`** anti-Goodhart guard mutants killed ([`physproof-forge`](https://github.com/mischa-thisness/physproof-forge)) · **`13/13`** verification-guard mutants killed + **`7/7`** live Landlock subshell escape probes blocked ([`nullg`](https://github.com/mischa-thisness/nullg)).
- **Verify Directly in Your Browser (`<250 ms`, Zero Install):** [**`#verify`**](https://physproof.thisness.us/#verify) *(re-check `56` exported `lean4export 3.1.0` closures client-side via unmodified Rust `nanoda_lib 0.4.33` Wasm)* · [**`#os`**](https://physproof.thisness.us/#os) *(boot `8` Stage-1..3 RV64GC ROMs & inject PMP/Sv39 faults)* · [**`#soc`**](https://physproof.thisness.us/#soc) *(step the `240Hz` `soc.wasm` logic analyzer & inspect the `5,692`-cell SKY130A die)* · [**`#control`**](https://physproof.thisness.us/#control) *(240Hz symplectic & `592`-cell `Q4.11` neural Lyapunov lab)* · [**`#lab`**](https://physproof.thisness.us/#lab) *(in-RAM Hensen 2015 `E4` Bell test & Landauer calorimeter)* · [**`#engine`**](https://physproof.thisness.us/#engine) *(split-`PPLE v1` Wave 2 observatory)*.

<details>
<summary><strong>Connect Any AI Coding Agent (Read-Only Remote MCP, Zero Auth) or Run Zero-Dependency CLI Mutant Gates</strong></summary>

<br />

Connect Claude Code, Google Antigravity, OpenCode, Cursor, or any Streamable HTTP MCP client directly to the read-only verification observatory (`9` tools + `7` resources, zero auth; machine dossiers at [`/llms.txt`](https://physproof.thisness.us/llms.txt) and [`/llms-full.txt`](https://physproof.thisness.us/llms-full.txt)):

```json
{
  "mcpServers": {
    "physproof": { "url": "https://mcp.physproof.thisness.us/" }
  }
}
```

Run standalone zero-third-party-dependency Python `>= 3.10` symbolic & anti-Goodhart mutant gates locally:

```bash
# Verified Metal: prove zero-copy PCBM state machine UNSAT + kill 5/5 adversarial mutants
git clone https://github.com/mischa-thisness/verified-metal.git && python verified-metal/scripts/verify_pcbm_demo.py --self-test

# PhysProof Forge: run 74/74 Gate-0 unit tests + kill 21/21 single-guard weakening mutants
git clone https://github.com/mischa-thisness/physproof-forge.git && python -m guards.guard_mutation --repo physproof-forge
```

</details>

---

### Principal Program I · [`Verified Metal`](https://github.com/mischa-thisness/verified-metal) — Zero-OS Proof-Carrying Bare Metal

> **Roadmap:** [**03 · Verified Metal — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/5) *(Grand Timeline · Execution Board · By Pipeline Stage)* · **Cluster List:** [**00 · Verified Metal**](https://github.com/stars/mischa-thisness/lists/00-verified-metal)

*Moves software modularity out of 40M+ lines of runtime OS, container, and C driver sediment into compile-time formal specifications across commercial silicon that powers on today (`v0.1.0`, MIT, zero BootROM exploits):*

- **Stage 1 · `ICC` Intent-to-Capability Compiler *(Outside TCB)*:** Lowers operator policies or goals into a typed dataflow DAG with an explicit physical capability envelope `(W_RAM, W_MMIO, W_DMA, E_net, T_WCET)`; unrequired microphones, cameras, disks, and PCIe functions stay physically unmapped.
- **Stage 2 · `Trace2FSM` Hypervisor Peripheral Learning *(Silicon Discovery)*:** Boots vendor drivers once inside a thin ARM64 `EL2` Stage-2 (`m1n1` / Snapdragon) or `x86_64` `EPT`/`NPT` trap hypervisor and applies active `L*` automata induction to emit deterministic Mealy **`.hcd`** hardware contracts.
- **Stage 3 · Total Bounded `VM-IR`, Multi-ISA CEGIS & `QF_ABV` Refutation:** Fuses TLS/WireGuard/QUIC framing, binary parsers, and DMA ring state machines into zero-heap, ranking-witness WCET-bounded native `AVX-512`/`AVX2`, ARM `NEON`/`SVE2`, or `RVV 1.0` machine code verified across all `2^N` inputs by `Bitwuzla` / `Z3` (**`5/5` adversarial mutants killed** in CI).
- **Stage 4 · `16–256 KB` `.pcbm` Bundles & `< 2,500`-LoC `Stage-0` Monitor:** Verifies `LRAT` / `Alethe` / Lean proof certificates in **`< 5 ms`**, locks Apple `DART`, ARM `SMMUv3`, Intel `VT-d` / `AMD-Vi` IOMMUs & Stage-2/`EPT`/NAPOT `PMP` firewalls, and jumps a physical core straight into `.text` across **Apple Silicon (`M1`–`M4`)**, **Intel/AMD `x86_64`**, **Snapdragon/`ARM64`**, **`RV64GC`**, and **100G/400G ConnectX/E810 NICs**.

---

### Principal Program II · [`PhysProof`](https://github.com/mischa-thisness/PhysProof) — Formal Physics, Verified Silicon, Forge & Observatory

> **Unified Multi-Repo Tracker:** [**01 · PhysProof — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/3) *(Grand Timeline · Execution Board · By Stack Layer · Council Gates)* · **Cluster List:** [**01 · PhysProof Stack**](https://github.com/stars/mischa-thisness/lists/01-physproof-stack)

*A cohesion-aligned 7-layer verified computing stack coupling machine-checked mathematical physics (Layer 6) and zero-trust off-kernel synthesis (Layer 6.5) directly to a verified RISC-V ISA, microkernel, and signed-off open silicon (Layers 1–4) plus an in-browser independent Rust kernel verifier (Layers 5 & 7):*

| Repository | Layer | Architecture & Live Verified Metrics | Stack |
| :--- | :--- | :--- | :--- |
| [**`PhysProof`**](https://github.com/mischa-thisness/PhysProof) | Layer 6 · Formal Physics | Standalone `Lean v4.36.0` + Mathlib + TauCeti formalization of mathematical physics, operator theory, quantum information, symplectic mechanics & metatheory.<br>**Metrics:** **`1,667` + `94` = `1,761` modules** · `63,722` linted decls · **38** graded headlines (`whole=15`) · `99` `PP-XXXX` tags · `8` root linters · `0` escape hatches · **`262` predictions & `95` refutations** (`346` locked citations) · L6↔L2/L3 silicon bridges (`PP-0027`–`PP-0029`), Track 3 `E4` (`PP-0035`), Track 5A/5B (`PP-0030`–`PP-0036`) & Wave 2 Class A `TheoryCerts`. | Lean 4 · Mathlib · CC0-1.0 |
| [**`physproof-system`**](https://github.com/mischa-thisness/physproof-system) | Layers 1–4 · [#os](https://physproof.thisness.us/#os) · [#soc](https://physproof.thisness.us/#soc) | Zero-Mathlib `Lean v4.36.0` strict 4-package diamond (`isa/` ← `{os/, silicon/}` ← `integration/` + `os-aeneas/`, `v0.7.0`): Stage-3 Sv39 + 8-PMP authenticated-IPC microkernel (`GF(2^61 − 1)` MAC) & 4-phase non-speculative RTL SoC.<br>**Metrics:** **`322` CI theorems** (`0 sorry`, `0` escape hatches) · Aeneas + live `rustc 1.100.0` RV64GC TV (`12/12`) · offline & CEGIS RV64IM CT superopt + ROM splicing · `pp_ct_mul_ctrl` 4-cycle CT mul · **`18`** chain edges · **`11/11`** HW mutants · **`9/9`** `yosys equiv` · **`33/33`** 1T Wasm closures (`0` legacy pins) · **5,692-cell SKY130A** GDSII (`0` DRC / `0` LVS). | Lean 4 · Rust · Verilog · SKY130A · MIT |
| [**`physproof-forge`**](https://github.com/mischa-thisness/physproof-forge) | Layer 6.5 · Off-Kernel Forge | Zero-trust off-kernel GPU CEGIS, exact `Q4.11` / `2^20` `Aff2` CROWN BaB certificate synthesis, Wave 1A α/SDP-CROWN dual-witness generators & Wave 2 pure-MIT SMEFT/WET + Real UV/BSM workbench (zero kernel authority).<br>**Metrics:** Certifies `PP-0034` (`592` cells / `16` shards) & `Mvw2Pilot`/`UvZPrimeLeptoquark` Class A certs · Gate 0 `rsi_guard.py` + kernel `lean4export 3.1.0` NDJSON cone pinning (`ndjson_pin.py`) · **`21/21` guard-mutation CI kills** · `74/74` stdlib tests (autonomous RSI disabled by default). | Python · PyTorch · CROWN · MIT |
| [**`physproof-live`**](https://github.com/mischa-thisness/physproof-live) | Layers 5 & 7 · [Observatory](https://physproof.thisness.us) | Single-URL bare-metal Deep Obsidian OLED verification observatory & stateless read-only Remote MCP hub (`v0.17.6`, `<20 ms` 1-RTT cold boot, zero frontend frameworks).<br>**Metrics:** **`10` `#![no_std]` / Rust → Wasm cores** (`9` repo crates + `soc.wasm`) · **56** `lean4export v3.1.0` closures verified client-side by `nanoda_lib v0.4.33` (`<250 ms`) · `240Hz` WebGPU DAG (`PPLG v3`) · paired Dossier + Lean 4/Markdown Viewers · `#os`, `#soc`, `#control`, 4-tab `#lab`, `#journal`, `#telemetry` histograms, `#engine` & Ed25519 attestation. | Rust Wasm · WebGPU · Cloudflare · MIT |
| [**`lean-quantum-info`**](https://github.com/mischa-thisness/lean-quantum-info) | Quantum Info + MCP | PhysProof `Lean v4.32.2` compatibility fork of `Timeroot/Lean-QuantumInfo` (`82` modules, `2,110` decls) with `QuantumInfo.PhysProof` aggregator, CI axiom/closure guards & stdlib theorem/audit MCP (`:18438`). | Lean 4 · Mathlib · Python MCP |

---

### Principal Program III · [`NullG`](https://github.com/mischa-thisness/nullg) — Formally Verified Apple Silicon Linux

> **Roadmap:** [**02 · NullG — Grand Roadmap**](https://github.com/users/mischa-thisness/projects/4) *(Rust + Lean 4 Verified to the Metal)* · **Cluster List:** [**02 · NullG**](https://github.com/stars/mischa-thisness/lists/02-nullg)

*Minimal Boot-to-Antigravity Arch Linux ARM (`aarch64`) distribution on Aurora Silicon (`linux-aurora 7.3.0` native 16K pages, `mesa-aurora 26.3` AGX3 + Borealis Vulkan 1.4, Limine, `120Hz` `scale=2` pure Wayland `niri`, zero XWayland, MIT):*

- **5 Charon + Aeneas → `Lean v4.36.0` Verified Policy Cores:** Zero-dependency `#![no_std]` `#![forbid(unsafe_code)]` `auth-policy-core`, `boot-policy-core`, `net-policy-core`, `shell-policy-core`, and `wm-policy-core` (**`1,850` declarations**, **`664` theorems**, **`0 sorryAx`**, **`0 Lean.ofReduceBool`**) replayed inside sandboxed Linux `bwrap` ExecSeal across **`leanchecker-paranoid` (`11/11`)**, **`con-ron` (`6/6`)**, and **`con-leche` (`6/6`)** with **`13/13` guard-mutation kills**, plus static gatekeeper **`nullg-verify`** (`49/49` self-tests, **`36/36` FIPS 180-4 SHA-256 spec pins**).
- **11-Crate Zero-Shell Stable-Rust Runtime Plane (`0` Clippy Warnings):** Notch-native `zwlr_layer_shell_v1` top Action Bar **`nullg-bar`** (with persistent `Reboot to macOS`), **`nullg-login`** (zero-shell single-password LUKS2 → `niri` + `oo7-daemon` SSO, `ext_session_lock_v1` OLED lockscreen, pure-Rust D-Bus `sleep-guard` & `nullg-initrd-unlock`), **`nullg-bootctl`**, and **`nullg-firewall`**.
- **Kernel Subshell Confinement & Secret Isolation:** **`nullg-confinement`** layers Landlock ABI v11 abstract-socket/signal scoping + Stage 2 classic-BPF seccomp + `bwrap` (**`7/7` live Gate 0B adversarial probes PASS, `0` escapes**), paired with `_opbroker` Unix-socket daemon **`nullg-opbroker`** + SGID `nullg-op-read` (`0` ambient tokens, `0` `NOPASSWD` sudo rules).
- **Lockstep Rollback, Signed Feed & Hardware Qualification:** Hardware-verified LUKS2 + `btrfs-overlayfs` read-only Snapper rollback, GPG-signed HTTPS `[nullg]` package feed, M3 Max (`T6031`/`T6034`) pre-partition safety block, and physical 16" M3 Pro (`T6030` / `j516s`) **Gates 0A–0C PASS** (`2/2` deep `mem` sleeps + `3/3` `s2idle` cycles, `0` failed systemd units, `0` GPU faults).

---

### Native Cross-OS Agent, Cinema & Desktop MCP Ecosystem

> **Cluster List:** [**03 · Sovereign Desktop & MCP**](https://github.com/stars/mischa-thisness/lists/03-sovereign-desktop-mcp) · All local control planes bind strictly to `127.0.0.1` by default with zero port collisions, browser `Origin:` CSRF rejection (`403`), and `Cache-Control: no-store`.

- **[`antigravity-plugins`](https://github.com/mischa-thisness/antigravity-plugins) (`:18437`)** — **14** consolidated cross-platform plugins for Google Antigravity (`16` MCP servers, `230+` tools, `32` skills, `14` subagents, `8` interactive SEP-1865 MCP Apps, `7` `PreToolUse` safety hooks: Executive Council, Deep Research, Homelab NOC + Peer Mesh, Cortex Memory 2.2, Life OS v3.0, Command Deck, Colab Hub, Grok Bridge & stdlib Plugin Manager MCP).
- **[`media-hub`](https://github.com/mischa-thisness/media-hub) (`:3100` / `:3101` / `:8446`)** — 2-daemon native cinema hub across macOS (`IINA` IPC), Windows 11 (`mpv.net` IPC), Apple TV 4K (`tvOS` zero-transcode 4K HDR fMP4 HLS), Android & headless Linux LXC with CRDT Peer Mesh (`:8446`) and embedded MCP (`:3100`).

<details>
<summary><strong>9 Native Cross-OS Desktop Utilities &amp; Canonical Loopback MCP Port Registry (<code>:1822</code>, <code>:3100</code>, <code>:18420</code>–<code>:18440</code>)</strong></summary>

<br />

| Repository / Service | Loopback / Control Port(s) | Capabilities & Transport | Stack |
| :--- | :---: | :--- | :--- |
| [**`sonos-beam`**](https://github.com/mischa-thisness/sonos-beam) | `18420` · `UDP 18422` | Direct UPnP/SOAP Sonos Beam Gen 2 controller, `4 ms` 24-bit `BeamLink` dual-PC mixer (`±600 ppm` Cubic Hermite servo), `BeamPixel` & embedded MCP | Swift · C# WPF · Kotlin · Python |
| [**`warpkm`**](https://github.com/mischa-thisness/warpkm) | `18433` · `UDP 48890` / `TCP 48891` | 26-byte binary UDP (`WKM1`) software KVM + authenticated `WKC1` clipboard sync across macOS, Win11, Linux & Android (`/dev/uhid`, USB4 → LAN → Tailscale failover) & MCP | Swift · C# · Go · Android UHID |
| [**`spacewin`**](https://github.com/mischa-thisness/spacewin) | `18439` | Pure-Rust Windows 11 automatic window reframer with Spaceman Dwindle/Columns split trees, 10 virtual-desktop workspaces, Hold-`Alt+Shift` HUD & embedded Rust MCP | Rust · Win32 · Embedded MCP |
| [**`desk-presence`**](https://github.com/mischa-thisness/desk-presence) | `18431` · `1822` (`DeskBridge`) | 3-node rotating HMAC-SHA256 BLE proximity lock/wake/unlock, Bedtime Sleep Mode, Tailscale Android Bearer HTTP bridge (`:1822`), `~0.0%` idle CPU & embedded MCP | Swift · C# · C++20 · Android |
| [**`desklux`**](https://github.com/mischa-thisness/desklux) | `18432` | Perceptual nits-calibrated multi-display brightness sync across OLED HDR SDR-White, XDR & DDC/CI (macOS + Win11), Calibration Patch Studio, Display-Off & embedded MCP | Swift · C# · Python |
| [**`pixel`**](https://github.com/mischa-thisness/pixel) | `18434` / `18432` | Cross-OS Android/Pixel suite: AV1/H.264 `scrcpy` mirroring, Flex Virtual Display, 1080p60 webcam, DeskBeacon Wireless ADB self-heal, unified Displays nits tab & dual MCP | Swift · C# · Shell · Python |
| [**`keysight`**](https://github.com/mischa-thisness/keysight) | `18430` | Native shortcut HUD overlay with live AXUI/UIA menu scraping, cross-layer conflict auditor, SM-2 recall trainer, guarded Keychron QMK/VIA v12 Raw HID studio & embedded MCP | Swift · C# · Python |
| [**`game-mode-extreme`**](https://github.com/mischa-thisness/game-mode-extreme) | `18440` | Windows 11 game-only lockdown daemon with 3-layer auto-classifier (launchers untouched), PresentMon ETW flight recorder, NVAPI VF-curve OC, Lenovo EC tuner & embedded MCP | C# WPF · Python · Win32/NVAPI |
| [**`native-dark-selector`**](https://github.com/mischa-thisness/native-dark-selector) | `18435` | Zero-CSS-overhead Chrome MV3 per-site controller for Blink's C++ `WebContentsForceDark` engine with stdlib Native Messaging Host, Chrome Sync & embedded MCP | JS · Python · Chrome MV3 |
| **`antigravity-plugins` · `lean-quantum-info` · `media-hub`** | `18437` · `18438` · `3100`/`3101`/`8446` | 14-Plugin Manager MCP (`18437`), Lean 4 QuantumInfo Theorem Audit MCP (`18438`), and MediaHub Loopback MCP (`3100`), Private-LAN tvOS (`3101`) & CRDT Peer Mesh (`8446`) | Python · TypeScript · Lean 4 |

</details>

<details>
<summary><strong>Active Upstream Mirrors &amp; Public Forks (<code>9</code> Active Repositories)</strong></summary>

<br />

- **Verification, Compiler & Kernel Forks (PhysProof & NullG):** [`nullg-nanoda_lib`](https://github.com/mischa-thisness/nullg-nanoda_lib) *(independent Rust Lean 4 `v0.4.33` external typechecker)* · [`nullg-slean`](https://github.com/mischa-thisness/nullg-slean) *(experimental fast Lean `v4.36.0` Rust compiler & kernel)* · [`nullg-anneal`](https://github.com/mischa-thisness/nullg-anneal) *(Rust-to-Lean 4 formal verification framework evaluated for NullG wire codecs)*
- **UI, Agent Harness & OOB Lab Hardware Forks:** [`nullg-gpui`](https://github.com/mischa-thisness/nullg-gpui) *(GPU-accelerated hybrid immediate/retained Rust UI framework)* · [`nullg-jaz`](https://github.com/mischa-thisness/nullg-jaz) *(Python object-oriented LLM agent REPL harness)* · [`nullg-NanoKVM-Pro`](https://github.com/mischa-thisness/nullg-NanoKVM-Pro) *(AX630C 4K IP-KVM firmware & HID lab console; core `nullg` toolchain dependencies remain SHA-pinned in [`nullg/sources.lock.json`](https://github.com/mischa-thisness/nullg/blob/main/sources.lock.json))*
- **Research & Desktop Forks:** [`pequalnp-proofs`](https://github.com/mischa-thisness/pequalnp-proofs) *(Lean 4 complexity proofs)* · [`spaceman`](https://github.com/mischa-thisness/spaceman) *(Rust macOS tiling core informing `spacewin`)* · [`hex`](https://github.com/mischa-thisness/hex) *(Rust cross-OS local voice dictation)*

</details>

---

Maintained by **Mischa** ([@mischa-thisness](https://github.com/mischa-thisness)) · Live Observatory: [physproof.thisness.us](https://physproof.thisness.us) · Release history: [CHANGELOG.md](CHANGELOG.md)
