#!/usr/bin/env python3
"""
Render 2x Retina #000000 OLED-Neon visual suite for mischa-thisness:
  - docs/assets/hero-banner.png    (1600 x 520)
  - docs/assets/social-preview.png (1280 x 640)
  - docs/assets/ecosystem-map.png  (1600 x 920)

Composites from tracked source layers (icon.png, crystal-hero.png,
crystal-social.png) using headless Chromium/Chrome/Edge + Pillow 2x Lanczos
supersampling. Figures with a live source come from docs/assets/figures.json,
which `audit_profile.py --fix` updates; each PNG records the figures it shows.
Needs the fonts Inter and JetBrains Mono.
"""

from __future__ import annotations

import base64
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image
from PIL.PngImagePlugin import PngInfo

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "docs" / "assets"
FIGURES: dict[str, int] = json.loads((ASSETS_DIR / "figures.json").read_text(encoding="utf-8"))


def n(label: str) -> str:
    return f"{FIGURES[label]:,}"


def thousands(label: str) -> str:
    return f"{FIGURES[label] / 1000:.1f}k"


def check_fonts() -> None:
    """Without these fonts the browser picks others, and every line in the graphics moves."""
    if not sys.platform.startswith("linux"):
        return
    for font in ("Inter", "JetBrains Mono"):
        found = subprocess.run(["fc-match", "-f", "%{family}", font], capture_output=True, text=True, check=True).stdout
        if font not in found.split(","):
            raise RuntimeError(f"The font {font} is not installed (fontconfig offers {found!r}).")


def find_browser() -> str:
    prog = os.environ.get("PROGRAMFILES", "")
    prog_x86 = os.environ.get("PROGRAMFILES(X86)", "")
    candidates = [
        os.environ.get("CHROME_BIN", ""),
        str(Path(prog) / "Google" / "Chrome for Testing" / "Application" / "chrome.exe") if prog else "",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
        shutil.which("chrome") or "",
        shutil.which("msedge") or "",
        str(Path(prog) / "Google" / "Chrome" / "Application" / "chrome.exe") if prog else "",
        str(Path(prog_x86) / "Google" / "Chrome" / "Application" / "chrome.exe") if prog_x86 else "",
        str(Path(prog_x86) / "Microsoft" / "Edge" / "Application" / "msedge.exe") if prog_x86 else "",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise RuntimeError("No headless Chromium/Chrome/Edge binary found.")


def load_png_uri(path: Path) -> str:
    with Image.open(path) as im:
        rgba = im.convert("RGBA")
        buf = io.BytesIO()
        rgba.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


COMMON_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    background: #000000;
    color: #F4F4F5;
    font-family: Inter, 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    font-optical-sizing: none;
    -webkit-font-smoothing: antialiased;
    overflow: hidden;
  }
  .mono {
    font-family: 'JetBrains Mono', 'Cascadia Code', Consolas, 'SF Mono', monospace;
  }
"""


def build_hero_html(icon_uri: str, crystal_uri: str) -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
{COMMON_CSS}
body {{
  width: 1600px;
  height: 520px;
  padding: 14px;
  background: #000000;
}}
.frame {{
  position: relative;
  width: 100%;
  height: 100%;
  background:
    radial-gradient(circle at 76% 50%, rgba(255, 94, 26, 0.14), rgba(255, 140, 50, 0.04) 38%, rgba(0,0,0,0) 66%),
    radial-gradient(rgba(255,255,255,0.045) 1px, transparent 1px),
    #000000;
  background-size: 100% 100%, 24px 24px, 100% 100%;
  border-radius: 26px;
  border: 1.5px solid rgba(255, 107, 43, 0.34);
  box-shadow: inset 0 0 42px rgba(255, 94, 26, 0.06);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 56px;
  overflow: hidden;
}}
.neon-rail {{
  position: absolute;
  left: 0;
  top: 13%;
  bottom: 13%;
  width: 5px;
  border-radius: 0 6px 6px 0;
  background: linear-gradient(180deg, rgba(255,94,26,0), #FF7A33 35%, #FF4D00 68%, rgba(255,77,0,0));
  box-shadow: 0 0 24px 5px rgba(255, 94, 26, 0.72);
  z-index: 4;
}}
.left {{
  position: relative;
  z-index: 3;
  max-width: 805px;
}}
.eyebrow-row {{
  display: flex;
  align-items: center;
  gap: 18px;
  margin-bottom: 20px;
}}
.icon-img {{
  width: 72px;
  height: 72px;
  border-radius: 18px;
  box-shadow: 0 0 24px rgba(255, 94, 26, 0.22);
}}
.eyebrow-text {{
  display: flex;
  flex-direction: column;
  gap: 5px;
}}
.eyebrow-top {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 14.5px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: #F4F4F5;
  text-transform: uppercase;
}}
.dot {{
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #FFB38A;
  box-shadow: 0 0 12px 2px #FF6B2B;
}}
.repo-slug {{
  font-size: 15.5px;
  color: #8E8E98;
  letter-spacing: 0.03em;
}}
h1 {{
  font-size: 68px;
  font-weight: 800;
  letter-spacing: -0.025em;
  color: #FFFFFF;
  line-height: 1.04;
  margin-bottom: 14px;
}}
.subtitle {{
  font-size: 20.5px;
  line-height: 1.46;
  color: #A1A1AA;
  max-width: 780px;
  margin-bottom: 26px;
  font-weight: 400;
}}
.subtitle strong {{
  color: #F4F4F5;
  font-weight: 600;
}}
.pills {{
  display: flex;
  flex-wrap: nowrap;
  gap: 10px;
}}
.pill {{
  padding: 9px 16px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 600;
  background: rgba(18, 18, 22, 0.88);
  border: 1.5px solid #2A2A32;
  color: #E4E4E7;
  letter-spacing: 0.015em;
  white-space: nowrap;
}}
.pill.primary {{
  background: rgba(255, 94, 26, 0.13);
  border-color: #FF6B2B;
  color: #FFF3EC;
  box-shadow: 0 0 18px rgba(255, 94, 26, 0.28);
}}
.right-art {{
  position: absolute;
  right: 2px;
  top: 2px;
  width: 724px;
  height: 488px;
  z-index: 2;
  pointer-events: none;
}}
.right-art img {{
  width: 100%;
  height: 100%;
  display: block;
}}
</style>
</head>
<body>
  <div class="frame">
    <div class="neon-rail"></div>
    <div class="left">
      <div class="eyebrow-row">
        <img class="icon-img" src="{icon_uri}" alt="Mischa Icon"/>
        <div class="eyebrow-text">
          <div class="eyebrow-top mono"><span class="dot"></span>M-GEMINI · PHYSPROOF · NATIVE MCP</div>
          <div class="repo-slug mono">mischa-thisness · physproof.thisness.us</div>
        </div>
      </div>

      <h1>Mischa</h1>
      <p class="subtitle">
        Formal verification &amp; bare-metal systems built by <strong>M-Gemini</strong> (Mischa + Gemini) and Claude:
        <strong>PhysProof</strong> Lean 4.37 physics-to-SKY130A &amp; bare-metal enclaves,
        with native MCP tools for AI agents.
      </p>

      <div class="pills mono">
        <span class="pill primary">PhysProof · SKY130A + metal/</span>
        <span class="pill">{n("physproof-live Wasm cores")} Wasm Cores · {n("Exported proof closures")} Proofs</span>
        <span class="pill">{n("Plugin MCP servers")} MCP Servers · {n("Plugin MCP tools")} Tools</span>
      </div>
    </div>

    <div class="right-art">
      <img src="{crystal_uri}" alt="3D Crystal Artwork"/>
    </div>
  </div>
</body>
</html>
"""


def build_social_html(icon_uri: str, crystal_uri: str) -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
{COMMON_CSS}
body {{
  width: 1280px;
  height: 640px;
  padding: 20px;
  background: #000000;
}}
.frame {{
  position: relative;
  width: 100%;
  height: 100%;
  background:
    radial-gradient(circle at 77% 50%, rgba(255, 94, 26, 0.14), rgba(255, 140, 50, 0.04) 38%, rgba(0,0,0,0) 68%),
    radial-gradient(rgba(255,255,255,0.045) 1px, transparent 1px),
    #000000;
  background-size: 100% 100%, 24px 24px, 100% 100%;
  border-radius: 28px;
  border: 1.5px solid rgba(255, 107, 43, 0.34);
  box-shadow: inset 0 0 42px rgba(255, 94, 26, 0.06);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 52px;
  overflow: hidden;
}}
.neon-rail {{
  position: absolute;
  left: 0;
  top: 13%;
  bottom: 13%;
  width: 5px;
  border-radius: 0 6px 6px 0;
  background: linear-gradient(180deg, rgba(255,94,26,0), #FF7A33 35%, #FF4D00 68%, rgba(255,77,0,0));
  box-shadow: 0 0 24px 5px rgba(255, 94, 26, 0.72);
  z-index: 4;
}}
.left {{
  position: relative;
  z-index: 3;
  max-width: 650px;
}}
.eyebrow-row {{
  display: flex;
  align-items: center;
  gap: 18px;
  margin-bottom: 24px;
}}
.icon-img {{
  width: 78px;
  height: 78px;
  border-radius: 19px;
  box-shadow: 0 0 24px rgba(255, 94, 26, 0.22);
}}
.eyebrow-top {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 14.5px;
  font-weight: 700;
  letter-spacing: 0.15em;
  color: #F4F4F5;
  text-transform: uppercase;
}}
.dot {{
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #FFB38A;
  box-shadow: 0 0 12px 2px #FF6B2B;
}}
h1 {{
  font-size: 68px;
  font-weight: 800;
  letter-spacing: -0.025em;
  color: #FFFFFF;
  line-height: 1.04;
  margin-bottom: 16px;
}}
.subtitle {{
  font-size: 20px;
  line-height: 1.48;
  color: #A1A1AA;
  max-width: 635px;
  margin-bottom: 26px;
}}
.subtitle strong {{
  color: #F4F4F5;
  font-weight: 600;
}}
.pills {{
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  max-width: 645px;
  margin-bottom: 26px;
}}
.pill {{
  padding: 8px 15px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 600;
  background: rgba(18, 18, 22, 0.88);
  border: 1.5px solid #2A2A32;
  color: #E4E4E7;
  white-space: nowrap;
}}
.pill.primary {{
  background: rgba(255, 94, 26, 0.13);
  border-color: #FF6B2B;
  color: #FFF3EC;
  box-shadow: 0 0 18px rgba(255, 94, 26, 0.28);
}}
.footer-url {{
  font-size: 15.5px;
  color: #8E8E98;
  letter-spacing: 0.03em;
}}
.right-art {{
  position: absolute;
  right: 2px;
  top: 18px;
  width: 548px;
  height: 564px;
  z-index: 2;
  pointer-events: none;
}}
.right-art img {{
  width: 100%;
  height: 100%;
  display: block;
}}
</style>
</head>
<body>
  <div class="frame">
    <div class="neon-rail"></div>
    <div class="left">
      <div class="eyebrow-row">
        <img class="icon-img" src="{icon_uri}" alt="Mischa Icon"/>
        <div class="eyebrow-top mono"><span class="dot"></span>M-GEMINI · PHYSPROOF</div>
      </div>

      <h1>Mischa</h1>
      <p class="subtitle">
        Formal verification &amp; bare-metal systems built by <strong>M-Gemini</strong> (Mischa + Gemini) and Claude:
        <strong>PhysProof</strong> Lean 4.37 physics-to-SKY130A &amp; bare-metal enclaves,
        with native MCP tools for AI agents.
      </p>

      <div class="pills mono">
        <span class="pill primary">PhysProof · SKY130A + metal/</span>
        <span class="pill">{n("physproof-live Wasm cores")} Rust Wasm Cores</span>
        <span class="pill">{n("Exported proof closures")} Browser Proofs</span>
        <span class="pill">Native Loopback MCP</span>
      </div>

      <div class="footer-url mono">github.com/mischa-thisness/mischa-thisness</div>
    </div>

    <div class="right-art">
      <img src="{crystal_uri}" alt="3D Crystal Artwork"/>
    </div>
  </div>
</body>
</html>
"""


def build_ecosystem_html() -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
{COMMON_CSS}
body {{
  width: 1600px;
  height: 920px;
  padding: 16px;
  background: #000000;
}}
.frame {{
  width: 100%;
  height: 100%;
  background:
    radial-gradient(circle at 50% 42%, rgba(255, 94, 26, 0.085), rgba(0,0,0,0) 64%),
    radial-gradient(rgba(255,255,255,0.04) 1px, transparent 1px),
    #000000;
  background-size: 100% 100%, 24px 24px, 100% 100%;
  border-radius: 26px;
  border: 1.5px solid rgba(255, 107, 43, 0.30);
  padding: 32px 44px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.header {{
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-bottom: 1px solid #1A1A22;
  padding-bottom: 16px;
}}
.eyebrow {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: #FF7A33;
  margin-bottom: 6px;
}}
.dot {{
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: #FFB38A;
  box-shadow: 0 0 10px #FF6B2B;
}}
.title {{
  font-size: 27px;
  font-weight: 800;
  color: #FFFFFF;
  letter-spacing: -0.02em;
}}
.meta {{
  font-size: 13.5px;
  color: #A1A1AA;
  white-space: nowrap;
}}
.grid {{
  display: grid;
  grid-template-columns: 1fr 64px 1fr 64px 1fr;
  align-items: stretch;
  margin: 18px 0;
  flex: 1;
}}
.col {{
  display: flex;
  flex-direction: column;
  gap: 14px;
}}
.col-hdr {{
  font-size: 12.5px;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: #D4D4D8;
  padding-bottom: 8px;
  border-bottom: 1px solid #1F1F28;
}}
.col-hdr .num {{
  color: #FF7A33;
  margin-right: 6px;
}}
.card {{
  background: rgba(12, 12, 16, 0.90);
  border: 1.5px solid #24242E;
  border-radius: 16px;
  padding: 16px 20px;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}}
.card.principal {{
  border-color: rgba(255, 107, 43, 0.62);
  box-shadow: 0 0 26px rgba(255, 94, 26, 0.12), inset 0 0 18px rgba(255, 94, 26, 0.04);
}}
.card-top {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 11px;
  gap: 8px;
}}
.card-title {{
  font-size: 18px;
  font-weight: 700;
  color: #FFFFFF;
}}
.tag {{
  font-size: 11.5px;
  font-weight: 600;
  padding: 3px 9px;
  border-radius: 7px;
  background: rgba(255, 94, 26, 0.14);
  border: 1px solid rgba(255, 107, 43, 0.48);
  color: #FFB38A;
  white-space: nowrap;
}}
.tag.muted {{
  background: rgba(36, 36, 46, 0.75);
  border-color: #3A3A48;
  color: #D4D4D8;
}}
ul {{
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 8px;
}}
li {{
  font-size: 13.8px;
  line-height: 1.40;
  color: #A1A1AA;
  padding-left: 15px;
  position: relative;
}}
li::before {{
  content: "•";
  position: absolute;
  left: 0;
  color: #FF6B2B;
  font-weight: bold;
}}
li strong {{
  color: #F4F4F5;
  font-weight: 600;
}}
code {{
  font-family: 'JetBrains Mono', 'Cascadia Code', Consolas, monospace;
  color: #E4E4E7;
  background: rgba(255,255,255,0.06);
  padding: 1px 5px;
  border-radius: 4px;
  font-size: 12.2px;
}}
.connector {{
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
}}
.arrow-line {{
  width: 44px;
  height: 2px;
  background: linear-gradient(90deg, #FF5E1A, #FFB38A);
  position: relative;
  box-shadow: 0 0 10px rgba(255, 94, 26, 0.65);
}}
.arrow-line::after {{
  content: "";
  position: absolute;
  right: -2px;
  top: -4px;
  border-top: 5px solid transparent;
  border-bottom: 5px solid transparent;
  border-left: 7px solid #FFB38A;
}}
.gate-pill {{
  font-size: 11px;
  padding: 5px 8px;
  border-radius: 8px;
  background: #0D0D12;
  border: 1px solid #2A2A35;
  color: #E4E4E7;
  text-align: center;
  line-height: 1.25;
}}
.footer-bars {{
  display: flex;
  flex-direction: column;
  gap: 11px;
  padding-top: 14px;
  border-top: 1px solid #1A1A22;
}}
.flow-strip {{
  display: flex;
  gap: 10px;
  flex-wrap: nowrap;
}}
.strip-box {{
  padding: 8px 14px;
  border-radius: 10px;
  background: #0B0B0F;
  border: 1px solid #262630;
  font-size: 12.6px;
  color: #A1A1AA;
  white-space: nowrap;
}}
.strip-box strong {{ color: #FFFFFF; }}
.strip-box .arr {{ color: #FF7A33; margin: 0 4px; }}
.bottom-pills {{
  display: flex;
  gap: 10px;
}}
.bpill {{
  padding: 7px 16px;
  border-radius: 999px;
  border: 1px solid #2A2A35;
  background: rgba(20, 20, 26, 0.75);
  font-size: 12.5px;
  color: #E4E4E7;
}}
.bpill.hot {{
  border-color: rgba(255, 107, 43, 0.55);
  background: rgba(255, 94, 26, 0.10);
  color: #FFF3EC;
}}
</style>
</head>
<body>
  <div class="frame">
    <div class="header">
      <div>
        <div class="eyebrow mono"><span class="dot"></span>M-GEMINI · PRINCIPAL ARCHITECTURE · MATHEMATICAL PHYSICS TO BARE SILICON</div>
        <div class="title">Mischa · PhysProof Dual-Substrate Stack &amp; Native MCP Systems</div>
      </div>
      <div class="meta mono">Lean v4.37.0 · SKY130A + metal/ · {n("physproof-live Wasm cores")} Wasm Cores · MCP :18437</div>
    </div>

    <div class="grid">
      <div class="col">
        <div class="col-hdr mono"><span class="num">01</span>PHYSPROOF · FORMAL PHYSICS &amp; FORGE</div>
        <div class="card principal">
          <div class="card-top">
            <span class="card-title">PhysProof (L6)</span>
            <span class="tag mono">Principal · Lean 4.37</span>
          </div>
          <ul>
            <li><strong>{n("PhysProof project modules")} + {n("PhysProof vendored modules")} Lean 4.37 Mods:</strong> <code>{n("PhysProof audited declarations")}</code> decls · <code>{thousands("PhysProof theorems")}</code> thms · <code>{n("PhysProof graded headlines")}</code> headlines · <code>0 native_decide</code></li>
            <li><strong>Physics ↔ Silicon &amp; Lab:</strong> <code>41/41</code> <code>openai/math</code> cones, pure-<code>CIC_0</code> cell-probe &amp; <code>{n("PhysProof predictions")}</code> pred / <code>{n("PhysProof refutations")}</code> refut</li>
            <li><strong>Epistemic Firewall:</strong> <code>{n("PhysProof root linters")}</code> root linters · <code>0</code> escape hatches · <code>{n("PhysProof live axioms")}</code> live / <code>{n("PhysProof retired axioms")}</code> retired axioms · <code>{n("PhysProof locked citations")}</code> DOIs</li>
            <li><strong>Tau Ceti &amp; Bridges:</strong> 9-pillar roadmaps (<code>P1..P9</code>) + direct <code>PP-0027..0029</code> silicon bridges</li>
          </ul>
        </div>

        <div class="card principal">
          <div class="card-top">
            <span class="card-title">physproof-forge (L6.5)</span>
            <span class="tag mono">Zero-Trust · {n("Forge guard mutants")}/{n("Forge guard mutants")}</span>
          </div>
          <ul>
            <li><strong>Exact Q4.11 CROWN CEGIS:</strong> <code>592</code>-cell Duffing CertTree (<code>PP-0034</code>) + Wave 2 SMEFT/UV certs</li>
            <li><strong>Empirical Campaigns:</strong> <code>{n("Forge campaign modules")}</code> campaign modules (<code>C1</code> Bell → <code>C5</code> QPU) &amp; Tri-Ultra fleet runners</li>
            <li><strong>Anti-Goodhart Gate 0:</strong> <code>rsi_guard</code>, <code>--tier zero_axiom</code> NDJSON pins, SPDX firewall &amp; blind critic</li>
            <li><strong>Verified CI Suite:</strong> <code>{n("Forge guard mutants")}/{n("Forge guard mutants")}</code> guard mutants killed (<code>56</code> mods) · <code>{n("Forge unit tests")}</code> stdlib tests · 0 kernel authority</li>
          </ul>
        </div>
      </div>

      <div class="connector mono">
        <div class="arrow-line"></div>
        <div class="gate-pill">Verify<br/>&amp; Fuse</div>
      </div>

      <div class="col">
        <div class="col-hdr mono"><span class="num">02</span>DUAL-SUBSTRATE SILICON &amp; LIVE CHECK</div>
        <div class="card principal">
          <div class="card-top">
            <span class="card-title">physproof-system (L1–L4)</span>
            <span class="tag mono">SKY130A + metal/</span>
          </div>
          <ul>
            <li><strong>Lean 4.37 Core:</strong> zero-Mathlib diamond · CI-replayed theorems · <code>{n("Cmos0 theorems")}</code> <code>Cmos0</code> thms · <code>{n("Hardware mutants killed")}/{n("Hardware mutants killed")}</code> HW mutants</li>
            <li><strong>Consolidated <code>metal/</code> (18 Crates):</strong> RV64GC <code>E1</code> locked-PMP Stage-0 monitor · <code>6</code> <code>PR-0b</code> VCG checks · <code>Lrat0</code></li>
            <li><strong>SKY130A Layout:</strong> <code>5,692</code>-cell GDSII (<code>0</code> DRC / <code>0</code> LVS) · <code>11/11</code> <code>yosys equiv</code></li>
          </ul>
        </div>

        <div class="card principal">
          <div class="card-top">
            <span class="card-title">physproof-live (L5, L7)</span>
            <span class="tag mono">Observatory · Wasm</span>
          </div>
          <ul>
            <li><strong>Client-Side Kernel Check:</strong> <code>{n("Exported proof closures")}</code> <code>lean4export 3.1</code> closures verified in-browser via <code>nanoda_lib 0.4.33</code></li>
            <li><strong>Closure Sources:</strong> <code>{n("Closures from PhysProof")}</code> from PhysProof + <code>{n("Closures from physproof-system")}</code> from physproof-system</li>
            <li><strong>Wasm Observatory:</strong> <code>{n("physproof-live Wasm cores")}</code> Rust Wasm cores, zero frontend frameworks</li>
          </ul>
        </div>
      </div>

      <div class="connector mono">
        <div class="arrow-line"></div>
        <div class="gate-pill">Control<br/>&amp; Audit</div>
      </div>

      <div class="col">
        <div class="col-hdr mono"><span class="num">03</span>MULTI-AGENT &amp; NATIVE MCP</div>
        <div class="card">
          <div class="card-top">
            <span class="card-title">Agent Plugins</span>
            <span class="tag muted mono">Native MCP</span>
          </div>
          <ul>
            <li><strong>antigravity-plugins (<code>:18437</code>):</strong> <code>{n("Plugins")}</code> plugins · <code>{n("Plugin MCP servers")}</code> MCP servers · <code>{n("Plugin MCP tools")}</code> tools · <code>{n("Plugin MCP Apps")}</code> 1-word Apps</li>
            <li><strong>1-Word MCP Apps:</strong> <code>Cortex</code> · <code>Research</code> · <code>Council</code> · <code>Life</code> · <code>Command</code> · <code>Homelab</code> · <code>Bitflux</code> · <code>Bridge</code></li>
            <li><strong>Live GitHub Pages:</strong> static OLED <code>PhysProof</code> 9-Pillar Blueprint &amp; <code>{n("Plugin MCP tools")}</code>-Tool Schema Atlas</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-top">
            <span class="card-title">Remote MCP</span>
            <span class="tag muted mono">Read-only · Zero Auth</span>
          </div>
          <ul>
            <li><strong>Endpoint:</strong> <code>mcp.physproof.thisness.us</code></li>
            <li><strong>Surface:</strong> <code>{n("Remote MCP tools")}</code> tools + <code>{n("Remote MCP resources")}</code> resources for dossiers, axioms, predictions &amp; source files</li>
            <li><strong>Clients:</strong> Claude Code, Google Antigravity, OpenCode, Cursor &amp; any Streamable HTTP client</li>
          </ul>
        </div>
      </div>
    </div>

    <div class="footer-bars mono">
      <div class="flow-strip">
        <div class="strip-box"><strong>PhysProof + Forge</strong> (Lean 4.37) <span class="arr">→</span> <strong>physproof-system</strong> (SKY130A + <code>metal/</code>) <span class="arr">→</span> <strong>physproof.thisness.us</strong></div>
        <div class="strip-box"><strong>M-Gemini + Claude</strong> · AI Outside Every TCB</div>
      </div>
      <div class="bottom-pills">
        <span class="bpill hot">Principal Program: PhysProof</span>
        <span class="bpill">{n("Exported proof closures")} In-Browser nanoda_lib Proofs</span>
        <span class="bpill">SKY130A 0 DRC / 0 LVS + 18 metal/ Crates</span>
        <span class="bpill">Loopback MCP :18437</span>
        <span class="bpill">MIT &amp; CC0-1.0</span>
      </div>
    </div>
  </div>
</body>
</html>
"""


def render_html_to_png(browser: str, html_content: str, out_path: Path, width: int, height: int) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        html_file = Path(tmpdir) / "scene.html"
        raw_png = Path(tmpdir) / "raw.png"
        html_file.write_text(html_content, encoding="utf-8")

        profile_dir = Path(tmpdir) / "chrome-profile"
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile_dir}",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            f"--window-size={width + 80},{height + 200}",
            f"--screenshot={raw_png}",
            html_file.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        with Image.open(raw_png) as im:
            cropped = im.crop((0, 0, width * 2, height * 2))
            final = cropped.resize((width, height), Image.Resampling.LANCZOS)
            info = PngInfo()
            info.add_text("Figures", json.dumps(FIGURES))
            final.save(out_path, format="PNG", optimize=True, pnginfo=info)
        print(f"Rendered {out_path.relative_to(ROOT)} ({width}x{height}, 2x supersampled)")


def main() -> None:
    check_fonts()
    browser = find_browser()
    icon_uri = load_png_uri(ASSETS_DIR / "icon.png")
    hero_crystal = load_png_uri(ASSETS_DIR / "crystal-hero.png")
    social_crystal = load_png_uri(ASSETS_DIR / "crystal-social.png")

    render_html_to_png(browser, build_hero_html(icon_uri, hero_crystal), ASSETS_DIR / "hero-banner.png", 1600, 520)
    render_html_to_png(browser, build_social_html(icon_uri, social_crystal), ASSETS_DIR / "social-preview.png", 1280, 640)
    render_html_to_png(browser, build_ecosystem_html(), ASSETS_DIR / "ecosystem-map.png", 1600, 920)


if __name__ == "__main__":
    main()
