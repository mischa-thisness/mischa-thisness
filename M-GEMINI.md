# M-Gemini — Zero-Trust AI Systems Engineering

> **How one engineer ([Mischa](https://github.com/mischa-thisness)) and Gemini (via Google Antigravity), and since December 2026 also Claude (via Claude Code), design, formalize, and ship machine-checked systems — from mathematical physics and a SKY130A chip design to native MCP tools — while keeping AI strictly outside every Trusted Computing Base (TCB).**

---

## The Core Thesis: Asymmetric Verification

Most public discussion of AI-assisted engineering collapses into two extremes: *hide AI usage* or *ship unverified "vibe code."* Neither survives contact with a kernel, a silicon netlist, or a mathematical proof.

**M-Gemini** is built on a different operating principle — **Asymmetric Verification**:

- **AI is an extraordinary *proposer***: it can explore proof strategies in Lean 4, synthesize `#![no_std]` Rust, Verilog RTL, Swift, C#, and Python across a multi-repo stack, and audit thousands of lines of cross-repo drift at 10×–50× human typing speed.
- **AI is an untrusted *oracle***: any frontier model can subtly weaken a test assertion, smuggle a hidden assumption, overlook a hardware edge case, or hallucinate a metric.
- **Therefore, acceptance is strictly mechanical**: every accepted theorem, binary, silicon netlist, firmware monitor, and guard must pass deterministic mathematical kernels, formal equivalence checkers, and adversarial mutation kill gates — **with zero AI inside any TCB**.

```text
  [ Human Direction: Mischa ]          [ High-Throughput Synthesis: Gemini ]
  Architecture · Threat Models         Lean 4 Proofs · Rust / Verilog / Swift / C#
  TCB Boundaries · Physical HW         CEGIS / CROWN · Cross-Repo Audits & Docs
                \                                      /
                 v                                    v
         +----------------------------------------------------+
         |        UNTRUSTED CANDIDATE ARTIFACT STREAM         |
         +----------------------------------------------------+
                                   |
                                   v
    +==============================================================+
    |   DETERMINISTIC VERIFICATION FIREWALL (ZERO AI IN TCB)       |
    |   1. Lean v4.37 + Independent nanoda_lib 0.4.33 Wasm         |
    |   2. Zero Escape Hatches + Tracked Axiom & Scope Ledger      |
    |   3. 120+ Adversarial Mutant & Negative-Control CI Gates     |
    |   4. Yosys Formal LEC + SKY130A DRC/LVS + QEMU RV64GC Boot   |
    |   5. Live Cross-Repo Parity, SPDX & Zero-PII Hygiene CI      |
    +==============================================================+
                                   |
                                   v
            ACCEPTED PROOF / KERNEL / SILICON / RELEASE
```

---

## Who Made This

<!-- shared:authorship:start -->
PhysProof is made by Mischa (`mischa-thisness`) with AI models. Mischa directs the architecture, the trust rules and what is accepted. Gemini (through Google Antigravity) and Claude (through Claude Code) draft code, proofs and documentation under that direction, and the commit history names Claude as co-author where it contributed. Codex took part in early work. *M-Gemini* is the name of the partnership between Mischa and Gemini.

No statement counts as proved because an AI wrote it. A theorem counts only when the Lean kernel accepts it, and exported proofs are checked again by independent checkers. No human peer review is claimed.
<!-- shared:authorship:end -->

---

## Exact Division of Labor

This table describes the partnership between Mischa and Gemini, which most of the work comes from. Claude works under the same rules and gates as Gemini.

| Responsibility | Mischa ([`@mischa-thisness`](https://github.com/mischa-thisness)) | Gemini (Google Antigravity) |
| :--- | :--- | :--- |
| **System Architecture & TCB** | Defines mission, threat models, strict diamond / compilation-firewall boundaries, and what remains zero-Mathlib, pure `CIC_0`, or `#![forbid(unsafe_code)]`. | Drafts detailed specifications, translates boundaries into package/CI enforcement, and surfaces cross-layer coupling risks. |
| **Governance & Scope Discipline** | Calls Executive Council checkpoints, resolves trade-offs, consolidates overlapping efforts (e.g., `CNL-20261220-BC75`), and rejects unsafe shortcuts (e.g., `7/7` rejection of `NoCompiler`). | Runs structured multi-seat adversarial reviews, gathers primary-source evidence, and logs reproducible decision records. |
| **Implementation & Proofs** | Sets invariants, reviews diffs, enforces epistemic grading honesty (`whole` vs. `clauses` vs. `toy_model`), and steers proof/optimization strategy. | Composes Lean 4 modules, `#![no_std]` Rust crates, Verilog RTL, native macOS/Win11/Linux/Android apps, and off-kernel CROWN/CEGIS synthesizers. |
| **Real-Hardware Qualification** | Runs destructive & physical bring-up tests on Apple Silicon, Windows 11, macOS, and Android 17. | Builds reproducible test harnesses, chaos-soak suites, and automated CI regression gates. |
| **Communication & Transparency** | Owns plain-English clarity, upfront `M-Gemini` authorship disclosure, and zero-PII public hygiene. | Maintains synchronized documentation, 2× OLED diagrams, machine-readable `llms.txt` / Remote MCP manifests, and live drift checks. |

---

## Five Mechanical Firewalls (And What They Catch)

Rather than asking a reviewer to trust prose claims about quality, every flagship repository ships automated, inspectable gates designed specifically to catch subtle AI failure modes:

### 1. Independent Proof-Kernel Replay (No Single-Prover Trust)
- **Browser-Native Rust Verification ([`physproof-live`](https://github.com/mischa-thisness/physproof-live)):** **`152` exported `lean4export v3.1.0` proof closures** (`106` from [`PhysProof`](https://github.com/mischa-thisness/PhysProof) + `46` from [`physproof-system`](https://github.com/mischa-thisness/physproof-system)) are independently re-typechecked client-side inside the visitor's browser by unmodified Rust **`nanoda_lib v0.4.33` Wasm** in `<250 ms` with zero server trust.

### 2. Adversarial Mutation Kill Gates (Anti-Goodhart Defense)
A classic AI failure mode is writing tests or proof guards that look thorough while quietly allowing degenerate inputs. Every flagship repo pairs its verification suite with **deliberately sabotaged adversarial mutants** — and CI fails if even one mutant survives:

| Repository | Adversarial Mutant / Negative-Control Gate | Verified Result |
| :--- | :--- | :---: |
| [**`physproof-forge`**](https://github.com/mischa-thisness/physproof-forge) | `guards/guard_mutation.py` — single-guard weakenings across `56` guard & campaign modules + `spec_amendment_critic.py` + SPDX license firewall | **`331/331` killed** (`1,093` stdlib unit tests) |
| [**`physproof-system`**](https://github.com/mischa-thisness/physproof-system) | RTL & SKY130 CMOS fault mutants (`15` RTL + `6` CMOS), `PR-0b` RV64 Stage-0 VCG negative controls (`6`), symbolic PCBM mutants (`5`), and pure-`CIC_0` `Lrat0` mutants (`6`, constructively blocking `arXiv:2611.28704` dummy-CNF LRAT forgeries) | **`21/21` HW · `6/6` VCG · `5/5` PCBM · `6/6` LRAT killed** |

### 3. Zero Escape Hatches & Radical Epistemic Honesty
- **Hard-Blocked Escape Hatches:** CI enforces **`0` `sorry`**, **`0` `admit`**, **`0` `native_decide`**, **`0` `bv_decide`**, **`0` `Lean.ofReduceBool`**, **`0` `implemented_by`/`extern`**, and **`0` unauthorized kernel-environment primitives** across verified targets.
- **Transparent Scope & Axiom Ledger ([`PhysProof`](https://github.com/mischa-thisness/PhysProof)):** Rather than inflating headline counts, every one of the **`518` graded headlines** is explicitly classified (`143` `whole`, `150` `clauses`, `187` `special_case`, `0` `conditional_on`, `28` `toy_model`, `10` `refutes`), every assumption is tracked in a live axiom inventory (**`17` live / `106` retired**), and **`156` empirical predictions & `72` formal refutations** are anchored to **`833` locked DOIs**.

### 4. Compiler, Silicon & Bare-Metal Boundary Closure
- **Live Compiler Translation Validation ([`physproof-system`](https://github.com/mischa-thisness/physproof-system)):** Live `rustc` (`riscv64gc-unknown-none-elf`) compiled firmware helpers are translation-validated in Lean 4 (`PhysProofOS.RustcValidation`). `PhysProofOS.Stage0LratValidation` separately proves three small RV64 routines (`35` instructions) for the inner loop of an LRAT checker; they are a design study that `stage0-lrat-check` does not use.
- **Dual-Substrate Hardware Checks:** The emitted Verilog clears **`11/11` `yosys equiv`** checks against yosys's own generic synthesis. A guard/MAC demo tile is laid out as a **`5,692`-cell SKY130A GDSII** (`0` DRC / `0` LVS); it misses its `50 MHz` target, has not been fabricated, and nothing is proved about the layout. Meanwhile, consolidated bare-metal `metal/` (`18` zero-dependency Rust crates) boots `vm-stage0` & `vm-stage0-flight` live in `qemu-system-riscv64` in CI, confirming `STAGE0_TAMPER_REJECT_OK` before `STAGE0_VERIFIED_BOOT`.

### 5. Automated Cross-Repo Parity & Zero-PII Hygiene
- **Checked against live data:** [`scripts/audit_profile.py`](scripts/audit_profile.py) runs in CI on every pull request, on every push to `main`, and weekly. It compares the figures listed in its `CLAIMS` table with data generated from the source repositories, wherever this page, the [README](README.md) or the graphics state them, and fails if one differs. Once a day, [`refresh.yml`](.github/workflows/refresh.yml) writes the live values in, redraws the graphics and commits, but only if every check passes. They cover `PhysProof` module, declaration, headline, axiom, prediction, refutation and citation counts; proof closures (`152` closures on `physproof.thisness.us/proofs.json`); Remote MCP tools and resources; hardware and Forge mutant counts; Forge tests; and plugin and MCP tool counts.
- **Also checked:** every active public repository is linked from the README, every linked repository is public, no archived repository is linked, the graphics have their expected pixel dimensions, and the repository's text files contain no email addresses, local paths or private IP addresses.
- **Checked against the other repositories:** the authorship statement, strong hardware words ([`docs/CLAIMS.md`](docs/CLAIMS.md)) and links, by the same documentation gate that the PhysProof repositories run.
- **Not checked here:** figures with no reliable live source. These include the SKY130A cell count, `yosys equiv` results, the bare-metal crate count, timings, and any other text drawn inside the graphics. For those, rely on the linked repository, not on this audit.

---

## Verify Everything Yourself in 30 Seconds

Hiring managers and technical reviewers do not need to take any of the above on faith:

1. **In Your Browser (`<250 ms`, zero install):**
   - Open [**`physproof.thisness.us/#verify`**](https://physproof.thisness.us/#verify) and replay any of the **`152` exported Lean 4 proof closures** client-side in Rust `nanoda_lib 0.4.33` Wasm.
   - Open [**`physproof.thisness.us/#soc`**](https://physproof.thisness.us/#soc) to step the `240Hz` logic analyzer of the chip design, inspect the `5,692`-cell SKY130A die, and run the bare-metal `metal-smt.wasm` & `metal-trace.wasm` verifiers.
2. **Locally on Your Machine (zero third-party dependencies, Python `>= 3.10`):**
   ```bash
   # Prove zero-copy bare-metal PCBM state machine UNSAT + kill 5/5 adversarial mutants
   git clone https://github.com/mischa-thisness/physproof-system.git && python physproof-system/metal/scripts/verify_pcbm_demo.py --self-test

   # Kill every single-guard weakening mutant across the off-kernel Forge modules (takes a couple of minutes)
   git clone https://github.com/mischa-thisness/physproof-forge.git && cd physproof-forge && python -m guards.guard_mutation --repo .
   ```
3. **Query Directly From Your Own AI Agent (read-only Remote MCP, zero auth):**
   Point Claude Code, Google Antigravity, Cursor, or any Streamable HTTP MCP client at **`https://mcp.physproof.thisness.us/`** (`23` tools + `20` resources) to inspect live dossiers, axioms, predictions, and source files directly.

---

*Built & maintained by **Mischa** ([`@mischa-thisness`](https://github.com/mischa-thisness)) with **Gemini** and **Claude** · Back to [Portfolio Overview](README.md)*
