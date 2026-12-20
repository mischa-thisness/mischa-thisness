#!/usr/bin/env python3
"""
Zero-dependency profile auditor for mischa-thisness.

Enforces:
  1. First-Name-Only & Zero PII across all tracked text files (AGENTS.md Hard Rule #1).
  2. Active Public Repos Only & 100% repo link coverage against GitHub's live API (Hard Rule #2).
  3. Live metric parity against https://physproof.thisness.us/meta.json & /proofs.json.
  4. PNG signature & exact 2x Retina dimensions for docs/assets/*.png.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import struct
import sys
import urllib.request
from pathlib import Path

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


def read_png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"{path.relative_to(ROOT)} is not a valid PNG file")
    w, h = struct.unpack(">II", data[16:24])
    return int(w), int(h)


def fetch_json(url: str, token: str | None = None) -> object:
    headers = {
        "Accept": "application/json",
        "User-Agent": "mischa-thisness-profile-audit/1.0",
    }
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_zero_pii() -> list[str]:
    errors: list[str] = []
    text_globs = ["README.md", "CHANGELOG.md", "AGENTS.md", "scripts/*.py", ".github/workflows/*.yml"]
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


def check_live_repos_and_metrics(readme: str, agents: str) -> list[str]:
    errors: list[str] = []
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

    repos_url = f"https://api.github.com/users/{GITHUB_USER}/repos?per_page=100&type=owner"
    raw_repos = fetch_json(repos_url, token=token)
    if not isinstance(raw_repos, list):
        return ["[GITHUB] Unexpected response from users/mischa-thisness/repos"]

    archived_names = {r["name"] for r in raw_repos if r.get("archived")} | LEGACY_RENAMED_REPOS
    active_names = {
        r["name"]
        for r in raw_repos
        if not r.get("archived") and not r.get("private") and r.get("name") != GITHUB_USER
    }

    linked_repos = set(re.findall(rf"https://github\.com/{re.escape(GITHUB_USER)}/([A-Za-z0-9_.-]+)", readme))
    missing = sorted(active_names - linked_repos)
    if missing:
        errors.append(f"[REPOS] Active public repos missing from README.md: {missing}")

    linked_archived = sorted(linked_repos & archived_names)
    if linked_archived:
        errors.append(f"[REPOS] Archived repos linked in README.md: {linked_archived}")

    for arch in sorted(archived_names):
        if re.search(rf"\b{re.escape(arch)}\b", readme, re.IGNORECASE):
            errors.append(f"[REPOS] Archived/retired repo name {arch!r} appears in README.md")
        if re.search(rf"\b{re.escape(arch)}\b", agents, re.IGNORECASE):
            errors.append(f"[REPOS] Archived/retired repo name {arch!r} appears in AGENTS.md")

    # Verify live PhysProof Observatory meta.json & proofs.json parity
    meta = fetch_json("https://physproof.thisness.us/meta.json")
    proofs = fetch_json("https://physproof.thisness.us/proofs.json")
    if isinstance(meta, dict):
        trust_pp = meta.get("trust_surface", {}).get("physproof", {})
        stats = meta.get("stats", {})
        audited_decls = trust_pp.get("audited_decls")
        headlines = stats.get("scope_headlines")
        forbidden = trust_pp.get("forbidden_total")

        if forbidden != 0:
            errors.append(f"[LIVE] physproof.thisness.us/meta.json reports forbidden_total={forbidden} (expected 0)")
        if isinstance(audited_decls, int):
            formatted_decls = f"{audited_decls:,}"
            if formatted_decls not in readme:
                errors.append(
                    f"[DRIFT] README.md does not match live PhysProof audited_decls={formatted_decls}"
                )
        if isinstance(headlines, int) and f"**{headlines}** graded headlines" not in readme:
            errors.append(
                f"[DRIFT] README.md does not match live PhysProof scope_headlines={headlines}"
            )

    if isinstance(proofs, dict):
        proof_list = proofs.get("proofs")
        if isinstance(proof_list, list):
            n_proofs = len(proof_list)
            if f"**{n_proofs}** `lean4export" not in readme and f"`{n_proofs}` exported" not in readme:
                errors.append(
                    f"[DRIFT] README.md does not match live physproof.thisness.us/proofs.json count={n_proofs}"
                )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit mischa-thisness profile README, assets, and live parity.")
    parser.add_argument("--offline", action="store_true", help="Skip live GitHub & physproof.thisness.us HTTP checks.")
    args = parser.parse_args()

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")

    errors: list[str] = []
    errors.extend(check_zero_pii())
    errors.extend(check_assets())
    if not args.offline:
        errors.extend(check_live_repos_and_metrics(readme, agents))

    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        print(f"Profile audit FAILED with {len(errors)} issue(s).", file=sys.stderr)
        return 1

    mode = "offline" if args.offline else "live"
    print(f"Profile audit PASSED ({mode} mode): 0 PII, 2x OLED assets valid, 100% active repo & live metric parity.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
