#!/usr/bin/env python3
"""
Zero-dependency profile auditor for mischa-thisness.

Enforces:
  1. First-Name-Only & Zero PII across all tracked text files (AGENTS.md Hard Rule #1).
  2. Active Public Repos Only & 100% repo link coverage against GitHub's live API (Hard Rule #2).
  3. Live parity for every figure in CLAIMS, wherever README.md or M-GEMINI.md states it.
     Figures that CLAIMS does not list have no reliable live source and are not checked.
  4. PNG signature & exact 2x Retina dimensions for docs/assets/*.png. Text drawn inside
     the images is not read.

Run with --self-test to prove, without network access, that a wrong value in any covered
place fails the audit.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import struct
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
GITHUB_USER = "mischa-thisness"

EXPECTED_PNG_DIMS: dict[str, tuple[int, int]] = {
    "docs/assets/hero-banner.png": (1600, 520),
    "docs/assets/social-preview.png": (1280, 640),
    "docs/assets/ecosystem-map.png": (1600, 920),
    "docs/assets/crystal-hero.png": (724, 488),
    "docs/assets/crystal-social.png": (548, 564),
}

PII_PATTERNS: list[tuple[str, str]] = [
    ("email address", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    ("Windows drive path", r"\b[A-Za-z]:\\"),
    ("macOS user path", r"/Users/[A-Za-z0-9._-]+"),
    ("Linux home path", r"/home/[a-z0-9._-]+"),
    (
        "private LAN or Tailscale IPv4",
        r"\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}\.\d{1,3}\b",
    ),
]

LEGACY_RENAMED_REPOS = {"nullg-aurora", "warpkm", "verified-metal", "lean-quantum-info"}

OBSERVATORY = "https://physproof.thisness.us"
JSON_SOURCES: dict[str, str] = {
    "meta": f"{OBSERVATORY}/meta.json",
    "proofs": f"{OBSERVATORY}/proofs.json",
    "counts": f"{OBSERVATORY}/counts.json",
    "tags": f"{OBSERVATORY}/tags.json",
    "forge": f"{OBSERVATORY}/forge-status.json",
    "plugins": f"https://{GITHUB_USER}.github.io/antigravity-plugins/catalog.json",
    "nullg_crates": f"https://api.github.com/repos/{GITHUB_USER}/nullg/contents/crates",
}
NULLG_SPEC_PINS_URL = f"https://raw.githubusercontent.com/{GITHUB_USER}/nullg/main/spec-pins.sha256"

_TRUST = "meta.trust_contracts.repos"


class Claim(NamedTuple):
    """A figure the profile states, and the live value it must equal.

    `sources` are dotted paths into the fetched documents; several paths are summed.
    Every captured group of every match of every pattern must equal the live value, and
    every pattern must match somewhere, so rewording a claim cannot silently drop it.
    Patterns run on the output of normalize(), which has no Markdown emphasis or backticks.
    """

    label: str
    sources: tuple[str, ...]
    patterns: tuple[str, ...]


# A whole number: the lookbehind stops "CIC_0 Cmos0" from reading as "0 Cmos0".
N = r"(?<![\w.,])(\d[\d,]*)"

# Only add a source that is regenerated from the current code. Hand-written README figures
# and receipts of old runs (soc.json, metal-status.json) do not qualify.
CLAIMS: tuple[Claim, ...] = (
    # PhysProof
    Claim("PhysProof project modules", ("meta.stats.project_modules",), (rf"{N} project \+", rf"\({N} \+ [\d,]+ mods\)")),
    Claim(
        "PhysProof vendored modules",
        ("meta.stats.audited_vendored_modules",),
        (rf"{N} audited Apache-2\.0 vendored", rf"\([\d,]+ \+ {N} mods\)"),
    ),
    Claim(
        "PhysProof total modules",
        ("meta.stats.project_modules", "meta.stats.audited_vendored_modules"),
        (rf"= {N} modules", rf"PhysProof-{N} Modules"),
    ),
    Claim("PhysProof audited declarations", ("meta.trust_surface.physproof.audited_decls",), (rf"{N} audited decls",)),
    Claim("PhysProof graded headlines", ("meta.stats.scope_headlines",), (rf"{N} graded headlines", rf"{N} Headlines")),
    Claim("Headlines graded whole", ("meta.scope_counts.whole",), (rf"{N} whole\b",)),
    Claim("Headlines graded clauses", ("meta.scope_counts.clauses",), (rf"{N} clauses\b",)),
    Claim("Headlines graded special_case", ("meta.scope_counts.special_case",), (rf"{N} special_case\b",)),
    Claim("Headlines graded conditional_on", ("meta.scope_counts.conditional_on",), (rf"{N} conditional_on\b",)),
    Claim("Headlines graded toy_model", ("meta.scope_counts.toy_model",), (rf"{N} toy_model\b",)),
    Claim("PhysProof live axioms", (f"{_TRUST}.physproof.contract_pins.live_project_axioms",), (rf"{N} live / \d+ retired",)),
    Claim("PhysProof retired axioms", (f"{_TRUST}.physproof.contract_pins.retired_axioms",), (rf"\d+ live / {N} retired",)),
    Claim("PhysProof root linters", (f"{_TRUST}.physproof.live_actuals.root_linters",), (rf"{N} root linters",)),
    Claim("PhysProof PP-XXXX tags", ("tags.count",), (rf"{N} PP-XXXX tags",)),
    Claim("PhysProof refutations", ("counts.refutations",), (rf"{N} (?:formal )?refutations",)),
    Claim("PhysProof locked citations", ("counts.citations",), (rf"{N} locked (?:DOIs|citations)",)),
    # physproof-live
    Claim(
        "Exported proof closures",
        ("proofs.proofs",),
        (
            rf"{N} exported (?:lean4export|Lean 4 proof closures)",
            rf"{N} lean4export v3",
            rf"{N} closures on physproof\.thisness\.us/proofs\.json",
            rf"{N} proofs, #soc",
            rf"physproof\.thisness\.us · {N} Proofs",
        ),
    ),
    Claim("Closures from PhysProof", ("counts.proofs_physproof",), (rf"\({N} (?:from \[)?PhysProof\b",)),
    Claim(
        "Closures from physproof-system",
        ("counts.proofs_system",),
        (rf"\+ {N} (?:from \[)?physproof-system\b", rf"{N}/{N} Wasm closures"),
    ),
    Claim("physproof-live version", ("counts.version",), (r"observatory & stateless [^(]*\(v([\d.]+)",)),
    Claim("physproof-live Wasm cores", (f"{_TRUST}.live.live_actuals.wasm_cores",), (rf"{N} #!\[no_std\] / Rust → Wasm cores",)),
    Claim(
        "Remote MCP tools",
        (f"{_TRUST}.live.live_actuals.mcp_tools",),
        (rf"{N} tools \+ \d+ resources", rf"{N}-tool Remote MCP \+"),
    ),
    Claim(
        "Remote MCP resources",
        (f"{_TRUST}.live.live_actuals.mcp_resources",),
        (rf"\d+ tools \+ {N} resources", rf"-tool Remote MCP \+ {N} resources"),
    ),
    Claim("Source proxy repositories", (f"{_TRUST}.live.live_actuals.allowlisted_source_repos",), (rf"{N}-repo \?src= proxy",)),
    # physproof-system
    Claim("physproof-system Lean files", ("meta.trust_surface.system.lean_files",), (rf"{N} \.lean files",)),
    Claim(
        "Cmos0 theorems",
        tuple(f"{_TRUST}.system.live_actuals.{k}_theorems" for k in ("cmos0", "cmos_mutants", "cmos_bridge")),
        (rf"{N} Cmos0 ",),
    ),
    Claim(
        "Hardware mutants killed",
        (f"{_TRUST}.system.live_actuals.hardware_mutants_killed",),
        (rf"{N}/{N} HW\b", rf"{N}/{N} hardware & CMOS mutants", rf"{N}/{N} killed HW mutants"),
    ),
    Claim("RTL mutants", (f"{_TRUST}.system.live_actuals.rtl_mutants_killed",), (rf"{N} RTL \+ \d+ CMOS",)),
    Claim("CMOS mutants", (f"{_TRUST}.system.live_actuals.cmos_mutants_killed",), (rf"\d+ RTL \+ {N} CMOS",)),
    Claim("Interactive ROMs", (f"{_TRUST}.system.live_actuals.wasm_roms",), (rf"{N} interactive RV64GC ROMs",)),
    # physproof-forge
    Claim("Forge unit tests", ("forge.counts.test_cases",), (rf"(?:{N}/)?{N} stdlib unit tests", rf"Forge-{N} Tests")),
    Claim("Forge test files", ("forge.counts.test_files",), (rf"stdlib unit tests \({N} files\)",)),
    Claim("Forge campaign modules", ("forge.counts.campaign_modules",), (rf"{N} campaign modules",)),
    Claim(
        "Forge guard mutants",
        ("forge.counts.guard_mutants_defined",),
        (
            rf"{N}/{N} killed \(",
            rf"{N}/{N} Mutants\b",
            rf"{N}/{N} anti-Goodhart",
            rf"{N}/{N} guard-mutation CI kills",
        ),
    ),
    # antigravity-plugins. "tools" and "mcp_servers" include the Manager's own.
    Claim("Plugins", ("plugins.totals.plugins",), (rf"{N} consolidated cross-platform plugins", rf"{N}[- ]Plugins? (?:·|Manager)")),
    Claim("Plugin MCP tools", ("plugins.totals.tools",), (rf"{N} MCP tools", rf"{N} tools, \d+ 1-word", rf"· {N} Tools ·")),
    Claim("Plugin MCP servers", ("plugins.totals.mcp_servers",), (rf"{N} MCP servers \[",)),
    Claim("Plugin-owned MCP servers", ("plugins.totals.plugin_mcp_servers",), (rf"\[{N} plugin \+ 1 Manager\]",)),
    Claim("Plugin skills", ("plugins.totals.skills",), (rf"{N} plugin skills",)),
    Claim("Plugin subagents", ("plugins.totals.agents",), (rf"{N} persistent subagents",)),
    Claim("Plugin MCP Apps", ("plugins.totals.apps",), (rf"{N} 1-word (?:SEP-1865 MCP )?Apps", rf"· {N} Apps\b")),
    Claim("Plugin hook groups", ("plugins.totals.hooks",), (rf"{N} safety hook groups",)),
    # nullg
    Claim("NullG policy cores", ("nullg.policy_cores",), (rf"{N} Charon \+ Aeneas", rf"{N} Lean Cores")),
    Claim("NullG crates", ("nullg.crates",), (rf"{N}-[Cc]rate [Zz]ero-[Ss]hell",)),
    Claim("NullG SHA-256 spec pins", ("nullg.spec_pins",), (rf"{N}/{N} FIPS 180-4 SHA-256 spec pins",)),
)


def read_png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"{path.relative_to(ROOT)} is not a valid PNG file")
    w, h = struct.unpack(">II", data[16:24])
    return int(w), int(h)


def fetch_text(url: str, token: str | None = None) -> str:
    headers = {
        "Accept": "application/json",
        "User-Agent": "mischa-thisness-profile-audit/1.0",
    }
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def fetch_json(url: str, token: str | None = None) -> object:
    return json.loads(fetch_text(url, token=token))


def check_zero_pii() -> list[str]:
    errors: list[str] = []
    text_globs = ["*.md", "scripts/*.py", ".github/workflows/*.yml"]
    checked = 0
    for pattern in text_globs:
        for file_path in sorted(ROOT.glob(pattern)):
            if not file_path.is_file():
                continue
            checked += 1
            content = file_path.read_text(encoding="utf-8")
            rel = file_path.relative_to(ROOT)
            for label, regex in PII_PATTERNS:
                match = re.search(regex, content)
                if match:
                    errors.append(f"[PII] {rel} matched {label}: {match.group(0)!r}")
    if checked == 0:
        errors.append("[PII] No tracked files were scanned.")
    return errors


def check_assets() -> list[str]:
    errors: list[str] = []
    icon_path = ROOT / "docs/assets/icon.png"
    if not icon_path.exists():
        errors.append("[ASSET] Missing docs/assets/icon.png")
    else:
        try:
            read_png_dimensions(icon_path)
        except ValueError as exc:
            errors.append(f"[ASSET] {exc}")

    for rel_str, expected in EXPECTED_PNG_DIMS.items():
        p = ROOT / rel_str
        if not p.exists():
            errors.append(f"[ASSET] Missing {rel_str}")
            continue
        try:
            actual = read_png_dimensions(p)
            if actual != expected:
                errors.append(f"[ASSET] {rel_str} dimensions {actual} != expected {expected}")
        except ValueError as exc:
            errors.append(f"[ASSET] {exc}")
    return errors


def check_repo_links(docs: dict[str, str], agents: str, token: str | None) -> list[str]:
    errors: list[str] = []
    repos_url = f"https://api.github.com/users/{GITHUB_USER}/repos?per_page=100&type=owner"
    try:
        raw_repos = fetch_json(repos_url, token=token)
    except (OSError, ValueError) as exc:
        return [f"[SOURCE] Could not read {repos_url}: {exc}"]
    if not isinstance(raw_repos, list):
        return ["[GITHUB] Unexpected response from users/mischa-thisness/repos"]

    archived_names = {r["name"] for r in raw_repos if r.get("archived")} | LEGACY_RENAMED_REPOS
    active_names = {
        r["name"]
        for r in raw_repos
        if not r.get("archived") and not r.get("private") and r.get("name") != GITHUB_USER
    }

    link_pattern = rf"https://github\.com/{re.escape(GITHUB_USER)}/([A-Za-z0-9_.-]+)"
    missing = sorted(active_names - set(re.findall(link_pattern, docs["README.md"])))
    if missing:
        errors.append(f"[REPOS] Active public repos missing from README.md: {missing}")

    for name, text in docs.items():
        linked_archived = sorted(set(re.findall(link_pattern, text)) & archived_names)
        if linked_archived:
            errors.append(f"[REPOS] Archived repos linked in {name}: {linked_archived}")

    for name, text in {**docs, "AGENTS.md": agents}.items():
        for arch in sorted(archived_names):
            if re.search(rf"\b{re.escape(arch)}\b", text, re.IGNORECASE):
                errors.append(f"[REPOS] Archived/retired repo name {arch!r} appears in {name}")
    return errors


def normalize(text: str) -> str:
    """Drop Markdown emphasis and backticks, and decode shields.io badge labels."""
    text = re.sub(
        r"https://img\.shields\.io/badge/[^\s\"?)]+",
        lambda m: urllib.parse.unquote(m.group(0)).replace("_", " "),
        text,
    )
    return text.replace("*", "").replace("`", "")


def fetch_sources(token: str | None) -> tuple[dict[str, object], list[str]]:
    sources: dict[str, object] = {}
    errors: list[str] = []
    for name, url in JSON_SOURCES.items():
        try:
            sources[name] = fetch_json(url, token=token)
        except (OSError, ValueError) as exc:
            errors.append(f"[SOURCE] Could not read {url}: {exc}")

    nullg: dict[str, object] = {}
    crates = sources.pop("nullg_crates", None)
    if isinstance(crates, list):
        names = [c["name"] for c in crates if c.get("type") == "dir"]
        nullg["crates"] = len(names)
        nullg["policy_cores"] = sum(n.endswith("-policy-core") for n in names)
    try:
        lines = fetch_text(NULLG_SPEC_PINS_URL).splitlines()
        nullg["spec_pins"] = sum(bool(line.strip()) and not line.startswith("#") for line in lines)
    except (OSError, ValueError) as exc:
        errors.append(f"[SOURCE] Could not read {NULLG_SPEC_PINS_URL}: {exc}")
    sources["nullg"] = nullg
    return sources, errors


def live_value(claim: Claim, sources: dict[str, object]) -> str | None:
    """The live value as text without separators, or None if a source lacks it."""
    values: list[int] = []
    for path in claim.sources:
        node: object = sources
        for key in path.split("."):
            node = node.get(key) if isinstance(node, dict) else None
        if isinstance(node, list):
            node = len(node)
        if isinstance(node, str) and len(claim.sources) == 1:
            return node.replace(",", "")
        if not isinstance(node, int) or isinstance(node, bool):
            try:
                node = int(node)  # type: ignore[call-overload]
            except (TypeError, ValueError):
                return None
        values.append(node)
    return str(sum(values))


def check_claims(docs: dict[str, str], values: dict[str, str | None]) -> list[str]:
    errors: list[str] = []
    normalized = {name: normalize(text) for name, text in docs.items()}
    for claim in CLAIMS:
        live = values.get(claim.label)
        if live is None:
            errors.append(f"[SOURCE] No live value for {claim.label} at {' + '.join(claim.sources)}")
        for pattern in claim.patterns:
            found = False
            for name, text in normalized.items():
                for match in re.finditer(pattern, text):
                    found = True
                    stated = [g.replace(",", "") for g in match.groups() if g is not None]
                    if live is not None and any(g != live for g in stated):
                        line = text.count("\n", 0, match.start()) + 1
                        errors.append(f"[DRIFT] {name}:{line} {claim.label}: says {match.group(0)!r}, live value is {live}")
            if not found:
                errors.append(f"[COVERAGE] {claim.label}: no text matches {pattern!r}; update CLAIMS with the new wording")
    return errors


def check_forbidden_total(sources: dict[str, object]) -> list[str]:
    claim = Claim("forbidden_total", ("meta.trust_surface.physproof.forbidden_total",), ())
    forbidden = live_value(claim, sources)
    if forbidden != "0":
        return [f"[LIVE] {JSON_SOURCES['meta']} reports forbidden_total={forbidden} (expected 0)"]
    return []


def self_test(docs: dict[str, str]) -> int:
    """Set every covered figure to its expected value, then break each one in turn."""
    values: dict[str, str | None] = {c.label: str(1000 + i) for i, c in enumerate(CLAIMS)}
    good = {name: normalize(text) for name, text in docs.items()}

    def figures(text: str, claim: Claim) -> list[tuple[int, int]]:
        return sorted(
            {m.span(g) for p in claim.patterns for m in re.finditer(p, text) for g in range(1, m.re.groups + 1) if m.group(g) is not None}
        )

    for claim in CLAIMS:
        for name in good:
            for start, end in reversed(figures(good[name], claim)):
                good[name] = good[name][:start] + str(values[claim.label]) + good[name][end:]

    failures = [f"correct figures were rejected: {e}" for e in check_claims(good, values)]
    broken = 0
    for claim in CLAIMS:
        for name, text in good.items():
            for start, end in figures(text, claim):
                broken += 1
                bad = {**good, name: text[:start] + "9999" + text[end:]}
                if not any(e.startswith("[DRIFT]") and f" {claim.label}:" in e for e in check_claims(bad, values)):
                    failures.append(f"wrong {claim.label} in {name} was not caught")
        if not any(claim.label in e for e in check_claims(good, {**values, claim.label: None})):
            failures.append(f"missing live value for {claim.label} was not caught")

    for failure in failures:
        print(f"[SELF-TEST] {failure}", file=sys.stderr)
    verdict = "FAILED" if failures else "PASSED"
    print(f"Self-test {verdict}: {len(CLAIMS)} claims, {broken} stated figures each broken in turn.")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit mischa-thisness profile README, assets, and live parity.")
    parser.add_argument("--offline", action="store_true", help="Skip live GitHub & physproof.thisness.us HTTP checks.")
    parser.add_argument("--self-test", action="store_true", help="Prove that a wrong covered figure fails the audit.")
    args = parser.parse_args()

    docs = {name: (ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "M-GEMINI.md")}
    if args.self_test:
        return self_test(docs)
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")

    errors: list[str] = []
    errors.extend(check_zero_pii())
    errors.extend(check_assets())
    if not args.offline:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        errors.extend(check_repo_links(docs, agents, token))
        sources, source_errors = fetch_sources(token)
        errors.extend(source_errors)
        errors.extend(check_forbidden_total(sources))
        errors.extend(check_claims(docs, {c.label: live_value(c, sources) for c in CLAIMS}))

    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        print(f"Profile audit FAILED with {len(errors)} issue(s).", file=sys.stderr)
        return 1

    if args.offline:
        print("Profile audit PASSED (offline mode): 0 PII, 2x OLED assets valid. Live figures were not checked.")
    else:
        print(
            "Profile audit PASSED (live mode): 0 PII, 2x OLED assets valid, all active repos linked, "
            f"{len(CLAIMS)} covered figures match their live sources."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
