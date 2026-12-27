#!/usr/bin/env python3
"""
Zero-dependency profile auditor for mischa-thisness.

Enforces:
  1. First-Name-Only & Zero PII across all tracked text files (AGENTS.md Hard Rule #1).
  2. Active Public Repos Only, no links to private or missing repos & 100% repo link coverage against GitHub's live API (Hard Rule #2).
  3. Live parity for every figure in CLAIMS, wherever README.md or M-GEMINI.md states it.
     Figures that CLAIMS does not list have no reliable live source and are not checked.
  4. PNG signature & exact 2x Retina dimensions for docs/assets/*.png, and that each graphic
     was drawn from the current docs/assets/figures.json. Other text drawn inside the images
     is not read.

Run with --self-test to prove, without network access, that a wrong value in any covered
place fails the audit.
Run with --fix to write the live values into README.md, M-GEMINI.md and figures.json. Then
run render_assets.py to redraw the graphics. .github/workflows/refresh.yml does both daily.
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

FIGURES_JSON = "docs/assets/figures.json"
FIGURE_PNGS = ("docs/assets/hero-banner.png", "docs/assets/social-preview.png", "docs/assets/ecosystem-map.png")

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
}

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
    Claim("PhysProof theorems", ("meta.stats.total_theorems",), ()),  # only in the graphics
    Claim("PhysProof graded headlines", ("meta.stats.scope_headlines",), (rf"{N} graded headlines", rf"{N} Headlines")),
    Claim("Headlines graded whole", ("meta.scope_counts.whole",), (rf"{N} whole\b",)),
    Claim("Headlines graded clauses", ("meta.scope_counts.clauses",), (rf"{N} clauses\b",)),
    Claim("Headlines graded special_case", ("meta.scope_counts.special_case",), (rf"{N} special_case\b",)),
    Claim("Headlines graded conditional_on", ("meta.scope_counts.conditional_on",), (rf"{N} conditional_on\b",)),
    Claim("Headlines graded toy_model", ("meta.scope_counts.toy_model",), (rf"{N} toy_model\b",)),
    Claim("Headlines graded refutes", ("meta.scope_counts.refutes",), (rf"{N} refutes\b",)),
    Claim("PhysProof live axioms", (f"{_TRUST}.physproof.contract_pins.live_project_axioms",), (rf"{N} live / [\d,]+ retired",)),
    Claim("PhysProof retired axioms", (f"{_TRUST}.physproof.contract_pins.retired_axioms",), (rf"[\d,]+ live / {N} retired",)),
    Claim("PhysProof root linters", (f"{_TRUST}.physproof.live_actuals.root_linters",), (rf"{N} root linters",)),
    Claim("PhysProof PP-XXXX tags", ("tags.count",), (rf"{N} PP-XXXX tags",)),
    Claim("PhysProof predictions", ("counts.predictions",), (rf"{N} (?:empirical )?predictions",)),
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
    Claim("physproof-live Wasm cores", (f"{_TRUST}.live.live_actuals.wasm_cores",), (rf"{N} #!\[no_std\] / Rust → Wasm cores",)),
    Claim(
        "Remote MCP tools",
        (f"{_TRUST}.live.live_actuals.mcp_tools",),
        (rf"{N} tools \+ [\d,]+ resources", rf"{N}-tool Remote MCP \+"),
    ),
    Claim(
        "Remote MCP resources",
        (f"{_TRUST}.live.live_actuals.mcp_resources",),
        (rf"[\d,]+ tools \+ {N} resources", rf"-tool Remote MCP \+ {N} resources"),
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
    Claim("RTL mutants", (f"{_TRUST}.system.live_actuals.rtl_mutants_killed",), (rf"{N} RTL \+ [\d,]+ CMOS",)),
    Claim("CMOS mutants", (f"{_TRUST}.system.live_actuals.cmos_mutants_killed",), (rf"[\d,]+ RTL \+ {N} CMOS",)),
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
    Claim("Plugins", ("plugins.totals.plugins",), (rf"{N} consolidated cross-platform plugins", rf"{N} Plugins ·")),
    Claim("Plugin MCP tools", ("plugins.totals.tools",), (rf"{N} MCP tools", rf"· {N} Tools ·")),
    Claim("Plugin MCP servers", ("plugins.totals.mcp_servers",), (rf"{N} MCP servers \[",)),
    Claim("Plugin-owned MCP servers", ("plugins.totals.plugin_mcp_servers",), (rf"\[{N} plugin \+ 1 Manager\]",)),
    Claim("Plugin skills", ("plugins.totals.skills",), (rf"{N} plugin skills",)),
    Claim("Plugin subagents", ("plugins.totals.agents",), (rf"{N} persistent subagents",)),
    Claim("Plugin MCP Apps", ("plugins.totals.apps",), (rf"{N} 1-word (?:SEP-1865 MCP )?Apps", rf"· {N} Apps\b")),
    Claim("Plugin hook groups", ("plugins.totals.hooks",), (rf"{N} safety hook groups",)),
)


def read_png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"{path.relative_to(ROOT)} is not a valid PNG file")
    w, h = struct.unpack(">II", data[16:24])
    return int(w), int(h)


def read_png_text(path: Path, keyword: str) -> str | None:
    """The PNG text chunk that render_assets.py writes under `keyword`."""
    data, pos = path.read_bytes(), 8
    while pos + 8 <= len(data):
        size, kind = struct.unpack(">I4s", data[pos : pos + 8])
        name, _, text = data[pos + 8 : pos + 8 + size].partition(b"\0")
        if kind == b"tEXt" and name == keyword.encode("latin-1"):
            return text.decode("latin-1")
        pos += size + 12
    return None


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

    public_names = {r["name"] for r in raw_repos if not r.get("private")} | {GITHUB_USER}
    for name, text in docs.items():
        linked = {repo.removesuffix(".git") for repo in re.findall(link_pattern, text)}
        not_public = sorted(linked - public_names)
        if not_public:
            errors.append(f"[REPOS] Repos linked in {name} that visitors cannot open: {not_public}")
        linked_archived = sorted(set(re.findall(link_pattern, text)) & archived_names)
        if linked_archived:
            errors.append(f"[REPOS] Archived repos linked in {name}: {linked_archived}")

    for name, text in {**docs, "AGENTS.md": agents}.items():
        for arch in sorted(archived_names):
            if re.search(rf"\b{re.escape(arch)}\b", text, re.IGNORECASE):
                errors.append(f"[REPOS] Archived/retired repo name {arch!r} appears in {name}")
    return errors


BADGE = re.compile(r"https://img\.shields\.io/badge/[^\s\"?)]+")
ESCAPES = re.compile(r"(?:%[0-9A-Fa-f]{2})+")


def normalize_spans(text: str) -> tuple[str, list[tuple[int, int]]]:
    """normalize(text), and for each of its characters the start and end in `text`."""
    chars: list[str] = []
    spans: list[tuple[int, int]] = []

    def add(decoded: str, start: int, end: int) -> None:
        for char in decoded:
            if char not in "*`":
                chars.append(char)
                spans.append((start, end))

    pos = 0
    for badge in [*BADGE.finditer(text), None]:
        for i in range(pos, badge.start() if badge else len(text)):
            add(text[i], i, i + 1)
        if badge is None:
            break
        pos = badge.start()
        while pos < badge.end():
            escapes = ESCAPES.match(text, pos, badge.end())
            end = escapes.end() if escapes else pos + 1
            add(urllib.parse.unquote(text[pos:end]).replace("_", " "), pos, end)
            pos = end
    return "".join(chars), spans


def normalize(text: str) -> str:
    """Drop Markdown emphasis and backticks, and decode shields.io badge labels."""
    return normalize_spans(text)[0]


def fetch_sources(token: str | None) -> tuple[dict[str, object], list[str]]:
    sources: dict[str, object] = {}
    errors: list[str] = []
    for name, url in JSON_SOURCES.items():
        try:
            sources[name] = fetch_json(url, token=token)
        except (OSError, ValueError) as exc:
            errors.append(f"[SOURCE] Could not read {url}: {exc}")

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


def check_figures(figures: dict[str, int], values: dict[str, str | None]) -> list[str]:
    """The figures that render_assets.py draws into the graphics."""
    errors = [f"[COVERAGE] {FIGURES_JSON}: {label!r} is not in CLAIMS" for label in figures if label not in values]
    for label, stated in figures.items():
        live = values.get(label)
        if live is not None and str(stated) != live:
            errors.append(f"[DRIFT] {FIGURES_JSON} {label}: says {stated}, live value is {live}")
    return errors


def check_graphics(figures: dict[str, int]) -> list[str]:
    errors: list[str] = []
    for rel in FIGURE_PNGS:
        drawn = read_png_text(ROOT / rel, "Figures") if (ROOT / rel).exists() else None
        if drawn is None or json.loads(drawn) != figures:
            errors.append(f"[ASSET] {rel} was not drawn from the current {FIGURES_JSON}; run scripts/render_assets.py")
    return errors


def check_grades(sources: dict[str, object]) -> list[str]:
    """Every grade in use needs a claim, or the grades on the page stop adding up to the headlines."""
    meta = sources.get("meta")
    counts = meta.get("scope_counts") if isinstance(meta, dict) else None
    if not isinstance(counts, dict):
        return []  # check_claims reports the missing source
    covered = {source for claim in CLAIMS for source in claim.sources}
    return [
        f"[COVERAGE] {count} headlines are graded {grade!r}, which the profile does not state; add it to the text and CLAIMS"
        for grade, count in counts.items()
        if count and f"meta.scope_counts.{grade}" not in covered
    ]


def refresh(text: str, values: dict[str, str | None]) -> str:
    """`text` with the live value in every covered figure. Bold, backticks and badge escapes stay."""
    flat, spans = normalize_spans(text)
    badges = [m.span() for m in BADGE.finditer(text)]
    edits: dict[tuple[int, int], str] = {}
    for claim in CLAIMS:
        live = values.get(claim.label)
        for match in (m for pattern in claim.patterns for m in re.finditer(pattern, flat)):
            for group, stated in enumerate(match.groups(), start=1):
                if live is None or stated is None or stated.replace(",", "") == live:
                    continue
                start, end = spans[match.start(group)][0], spans[match.end(group) - 1][1]
                comma = "%2C" if any(a <= start < b for a, b in badges) else ","
                edits[start, end] = f"{int(live):,}".replace(",", comma)
    for (start, end), new in sorted(edits.items(), reverse=True):
        text = text[:start] + new + text[end:]
    return text


def suspicious_drops(docs: dict[str, str], figures: dict[str, int], values: dict[str, str | None]) -> list[str]:
    """A figure that lost nine tenths or more looks like a broken source, not like news."""
    stated = [(label, value) for label, value in figures.items()]
    for text in map(normalize, docs.values()):
        for claim in CLAIMS:
            for match in (m for pattern in claim.patterns for m in re.finditer(pattern, text)):
                stated += [(claim.label, int(g.replace(",", ""))) for g in match.groups() if g is not None]
    return [
        f"[SUSPECT] {label} fell from {old} to {values[label]}; if that is right, edit it by hand"
        for label, old in sorted(set(stated))
        if old >= 10 and int(values.get(label) or 0) * 10 <= old
    ]


def fix(docs: dict[str, str], figures: dict[str, int], sources: dict[str, object], errors: list[str]) -> int:
    """Write the live values, or change nothing at all when a source looks wrong."""
    values = {c.label: live_value(c, sources) for c in CLAIMS}
    errors = errors + check_forbidden_total(sources) + check_grades(sources)
    errors += [e for e in check_claims(docs, values) + check_figures(figures, values) if not e.startswith("[DRIFT]")]
    errors += [f"[SOURCE] {label} is not a number: {v!r}" for label, v in values.items() if v is not None and not v.isdecimal()]
    if not errors:
        errors = suspicious_drops(docs, figures, values)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        print("Nothing was changed.", file=sys.stderr)
        return 1
    new = {name: refresh(text, values) for name, text in docs.items()}
    new[FIGURES_JSON] = json.dumps({label: int(values[label] or 0) for label in figures}, indent=2) + "\n"
    changed = [name for name, text in new.items() if (ROOT / name).read_text(encoding="utf-8") != text]
    for name in changed:
        (ROOT / name).write_text(new[name], encoding="utf-8", newline="\n")
    print(f"Refreshed: {', '.join(changed)}" if changed else "Every covered figure is already current.")
    return 0


def check_forbidden_total(sources: dict[str, object]) -> list[str]:
    claim = Claim("forbidden_total", ("meta.trust_surface.physproof.forbidden_total",), ())
    forbidden = live_value(claim, sources)
    if forbidden != "0":
        return [f"[LIVE] {JSON_SOURCES['meta']} reports forbidden_total={forbidden} (expected 0)"]
    return []


def self_test(docs: dict[str, str], figures: dict[str, int]) -> int:
    """Set every covered figure to its expected value, then break each one in turn."""
    values: dict[str, str | None] = {c.label: str(1000 + i) for i, c in enumerate(CLAIMS)}
    good = {name: normalize(text) for name, text in docs.items()}

    def found(text: str, claim: Claim) -> list[tuple[int, int]]:
        return sorted(
            {m.span(g) for p in claim.patterns for m in re.finditer(p, text) for g in range(1, m.re.groups + 1) if m.group(g) is not None}
        )

    for claim in CLAIMS:
        for name in good:
            for start, end in reversed(found(good[name], claim)):
                good[name] = good[name][:start] + str(values[claim.label]) + good[name][end:]

    failures = [f"correct figures were rejected: {e}" for e in check_claims(good, values)]
    broken = 0
    for claim in CLAIMS:
        for name, text in good.items():
            for start, end in found(text, claim):
                broken += 1
                bad = {**good, name: text[:start] + "9999" + text[end:]}
                if not any(e.startswith("[DRIFT]") and f" {claim.label}:" in e for e in check_claims(bad, values)):
                    failures.append(f"wrong {claim.label} in {name} was not caught")
        if not any(claim.label in e for e in check_claims(good, {**values, claim.label: None})):
            failures.append(f"missing live value for {claim.label} was not caught")

    drawn = {label: int(values.get(label) or 0) for label in figures}
    failures += [f"correct graphics figures were rejected: {e}" for e in check_figures(drawn, values)]
    for label in drawn:
        broken += 1
        if not check_figures({**drawn, label: 9999}, values):
            failures.append(f"wrong {label} in {FIGURES_JSON} was not caught")

    # --fix must repair the real files, and leave everything but the figures as it was.
    fixed = {name: refresh(text, values) for name, text in docs.items()}
    failures += [f"--fix left a wrong figure: {e}" for e in check_claims(fixed, values)]
    for name, text in docs.items():
        if re.sub(r"\d|,|%2C", "", fixed[name]) != re.sub(r"\d|,|%2C", "", text):
            failures.append(f"--fix changed more than figures in {name}")
    if not suspicious_drops(good, drawn, {label: "0" for label in values}):
        failures.append("--fix accepted a source that reports only zeros")
    if not check_grades({"meta": {"scope_counts": {"a new grade": 1}}}):
        failures.append("a grade that the profile does not state was not caught")

    for failure in failures:
        print(f"[SELF-TEST] {failure}", file=sys.stderr)
    verdict = "FAILED" if failures else "PASSED"
    print(f"Self-test {verdict}: {len(CLAIMS)} claims, {broken} stated figures each broken in turn.")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit mischa-thisness profile README, assets, and live parity.")
    parser.add_argument("--offline", action="store_true", help="Skip live GitHub & physproof.thisness.us HTTP checks.")
    parser.add_argument("--self-test", action="store_true", help="Prove that a wrong covered figure fails the audit.")
    parser.add_argument("--fix", action="store_true", help="Write the live values into the texts and figures.json.")
    args = parser.parse_args()

    docs = {name: (ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "M-GEMINI.md")}
    figures: dict[str, int] = json.loads((ROOT / FIGURES_JSON).read_text(encoding="utf-8"))
    if args.self_test:
        return self_test(docs, figures)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if args.fix:
        return fix(docs, figures, *fetch_sources(token))
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")

    errors: list[str] = []
    errors.extend(check_zero_pii())
    errors.extend(check_assets())
    errors.extend(check_graphics(figures))
    if not args.offline:
        errors.extend(check_repo_links(docs, agents, token))
        sources, source_errors = fetch_sources(token)
        errors.extend(source_errors)
        errors.extend(check_forbidden_total(sources))
        errors.extend(check_grades(sources))
        values = {c.label: live_value(c, sources) for c in CLAIMS}
        errors.extend(check_claims(docs, values))
        errors.extend(check_figures(figures, values))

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
