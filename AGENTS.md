# mischa-thisness — GitHub Profile Context

Public GitHub profile repository (`https://github.com/mischa-thisness/mischa-thisness`) showcasing the work of Mischa with Gemini and Claude and its principal formal & bare-metal systems program — end-to-end formal physics, off-kernel synthesis, Lean models of a RISC-V OS and a SKY130A chip design, consolidated commercial bare-metal `metal/` crates, and 240Hz Wasm observatory (`PhysProof`, `physproof-forge`, `physproof-system`, `physproof-live`) — alongside a native cross-OS MCP systems portfolio.

## Hard Rules
- **First-Name-Only & Zero PII (Public Repo):** Never include surnames, personal emails, local filesystem paths, private hostnames, private LAN/Tailscale IPs, private repository names, or internal account IDs anywhere in `README.md`, `CHANGELOG.md`, or `docs/assets/`.
- **Attribution & Epistemic Boundary:** The authorship statement in `M-GEMINI.md` is copied from `physproof-live/docs/shared/authorship.md`; change it there, and keep the short version in `README.md` in line with it. The section on papers, archive and ORCID iD in `README.md` is copied from `physproof-live/docs/shared/papers.md` in the same way. AI stays strictly outside every formal verification TCB.
- **Models, Not Hardware:** The proofs are about Lean models, and no chip has been made. `docs_gate.py` fails on wording that calls a model hardware, unless it has a row in `docs/CLAIMS.md`.
- **Active Public Repos Only & Live Accuracy:** Exclude archived repositories from `README.md` and `docs/assets/`. Verify every repo link, badge metric, theorem count, port, and archived/active status against the actual live repositories before editing.
- **Figures Refresh Themselves:** `.github/workflows/refresh.yml` runs `scripts/audit_profile.py --fix` and `scripts/render_assets.py` daily. Don't edit a covered figure by hand; run `--fix`, or start the workflow. A new figure needs a row in `CLAIMS`, and in `docs/assets/figures.json` if a graphic shows it.
- **Keep `CHANGELOG.md` Current:** Log notable profile updates under `CHANGELOG.md` (Keep a Changelog 1.1.0). Daily figure refreshes are not listed.
