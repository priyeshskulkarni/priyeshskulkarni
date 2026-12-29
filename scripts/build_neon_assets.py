"""Build all animated Cyber-Cyan + Electric Violet + Emerald Neon SVGs
and Neon-bezel Visual Project Preview PNGs for priyeshskulkarni's GitHub Profile.
Every SVG is strictly XML-validated with xml.etree.ElementTree before completion.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

SEVA_NIGHT = Path(r"C:\Users\Priyesh\.gemini\antigravity\brain\ddfeea4a-6b90-4e0f-a6f6-38c088b0e146\browser_evidence\9fd6bba2-6e3f-43dc-b9c7-2b96c4fbe2c8\final_step_149.png")
SEVA_DAY = Path(r"C:\Users\Priyesh\.gemini\antigravity\brain\ddfeea4a-6b90-4e0f-a6f6-38c088b0e146\browser_evidence\d2c94a97-7398-4062-8757-843da10338ef\final_step_64.png")
OG_CARD = Path(r"E:\Priyesh_Website\Priyesh_PetroTech_Website_V2\PetroTech_V2\public\og-card.png")
PORTFOLIO_SNAP = Path(r"C:\Users\Priyesh\.gemini\antigravity\brain\ddfeea4a-6b90-4e0f-a6f6-38c088b0e146\browser_evidence\9fd6bba2-6e3f-43dc-b9c7-2b96c4fbe2c8\final_step_125.png")


def _font(size: int, bold: bool = False, mono: bool = False):
    if mono:
        cands = [r"C:\Windows\Fonts\consolab.ttf", r"C:\Windows\Fonts\consola.ttf"] if bold else [r"C:\Windows\Fonts\consola.ttf"]
    elif bold:
        cands = [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
    else:
        cands = [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    for p in cands:
        if Path(p).is_file():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_banner(dark: bool) -> str:
    if dark:
        bg = "#050914"
        border = "#1E3A5F"
        grid_c = "#00F5FF"
        title_c = "#F8FAFC"
        body_c = "#CBD5E1"
        muted_c = "#94A3B8"
        pill_bg = "#071E2E"
        pill_bd = "#10B981"
        pill_tx = "#6EE7B7"
        hud_bg = "#070E1F"
        hud_bd = "#2B2D5C"
        hud_line = "#1B2541"
        cyan = "#00F5FF"
        sky = "#38BDF8"
        violet = "#A855F7"
        emerald = "#10B981"
        chip_bg = "#0D1C36"
        chip_bd = "#1E3A5F"
        chip_tx = "#7DD3FC"
        cta_bg = "#0C2947"
        cta_bd = "#00F5FF"
        cta_tx = "#E0F2FE"
    else:
        bg = "#F8FAFC"
        border = "#CBD5E1"
        grid_c = "#0284C7"
        title_c = "#0F172A"
        body_c = "#334155"
        muted_c = "#475569"
        pill_bg = "#ECFDF5"
        pill_bd = "#10B981"
        pill_tx = "#047857"
        hud_bg = "#FFFFFF"
        hud_bd = "#CBD5E1"
        hud_line = "#E2E8F0"
        cyan = "#0284C7"
        sky = "#0284C7"
        violet = "#7C3AED"
        emerald = "#059669"
        chip_bg = "#F0F9FF"
        chip_bd = "#BAE6FD"
        chip_tx = "#0369A1"
        cta_bg = "#0284C7"
        cta_bd = "#0284C7"
        cta_tx = "#FFFFFF"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="246" viewBox="0 0 900 246" role="img" aria-label="Priyesh Shailesh Kulkarni — AI/ML, Full-Stack &amp; Cloud/DevOps Engineer, Ph.D. Scholar (CS)">
  <style>
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.45; transform: scale(0.85); }}
    }}
    @keyframes laserSlide {{
      0% {{ transform: translateX(-220px); opacity: 0.3; }}
      50% {{ transform: translateX(420px); opacity: 1; }}
      100% {{ transform: translateX(920px); opacity: 0.3; }}
    }}
    @keyframes dashFlow {{
      0% {{ stroke-dashoffset: 48; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
    @keyframes role1 {{ 0%, 21% {{ opacity: 1; }} 25%, 96% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
    @keyframes role2 {{ 0%, 24% {{ opacity: 0; }} 27%, 46% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes role3 {{ 0%, 49% {{ opacity: 0; }} 52%, 71% {{ opacity: 1; }} 75%, 100% {{ opacity: 0; }} }}
    @keyframes role4 {{ 0%, 74% {{ opacity: 0; }} 77%, 95% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    .pulse {{ animation: pulseDot 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .laser {{ animation: laserSlide 5.5s ease-in-out infinite; }}
    .wave-dash {{ stroke-dasharray: 6 6; animation: dashFlow 2.2s linear infinite; }}
    .r1 {{ animation: role1 14s ease-in-out infinite; }}
    .r2 {{ animation: role2 14s ease-in-out infinite; opacity: 0; }}
    .r3 {{ animation: role3 14s ease-in-out infinite; opacity: 0; }}
    .r4 {{ animation: role4 14s ease-in-out infinite; opacity: 0; }}
  </style>

  <!-- Base Obsidian / Slate Surface -->
  <rect x="0.75" y="0.75" width="898.5" height="244.5" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.5"/>

  <!-- Top Neon Rail + Animated Cyan-Violet Laser Sweep -->
  <rect x="18" y="1.5" width="288" height="3.5" rx="1.75" fill="{cyan}"/>
  <rect x="306" y="1.5" width="288" height="3.5" rx="1.75" fill="{violet}"/>
  <rect x="594" y="1.5" width="288" height="3.5" rx="1.75" fill="{emerald}"/>
  <rect class="laser" x="0" y="1.5" width="160" height="3.5" rx="1.75" fill="#FFFFFF" fill-opacity="0.65"/>

  <!-- Subtle Cyber Grid -->
  <g stroke="{grid_c}" stroke-opacity="0.065" stroke-width="1">
    <line x1="16" y1="60" x2="884" y2="60"/>
    <line x1="16" y1="122" x2="884" y2="122"/>
    <line x1="16" y1="184" x2="884" y2="184"/>
    <line x1="150" y1="14" x2="150" y2="232"/>
    <line x1="300" y1="14" x2="300" y2="232"/>
    <line x1="450" y1="14" x2="450" y2="232"/>
    <line x1="600" y1="14" x2="600" y2="232"/>
  </g>

  <!-- Dual Ambient Neon Halos -->
  <circle cx="760" cy="95" r="108" fill="{violet}" fill-opacity="0.09"/>
  <circle cx="705" cy="150" r="82" fill="{cyan}" fill-opacity="0.07"/>

  <!-- Right-Side Neon Telemetry HUD Card -->
  <g transform="translate(626, 26)">
    <rect x="0" y="0" width="240" height="194" rx="12" fill="{hud_bg}" stroke="{hud_bd}" stroke-width="1.2"/>
    <circle cx="16" cy="17" r="3.6" fill="{cyan}"/>
    <circle cx="28" cy="17" r="3.6" fill="{violet}"/>
    <circle cx="40" cy="17" r="3.6" fill="{emerald}"/>
    <text x="54" y="21" fill="{muted_c}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="9.5" font-weight="700" letter-spacing="0.9">NEURAL HUD · LIVE</text>
    <line x1="12" y1="30" x2="228" y2="30" stroke="{hud_line}" stroke-width="1"/>

    <!-- Animated Dual Oscilloscope Waves -->
    <path d="M 14 82 C 34 82, 42 46, 66 54 C 90 62, 96 96, 120 76 C 144 56, 154 40, 178 58 C 198 74, 210 48, 226 54" fill="none" stroke="{cyan}" stroke-width="2.2" stroke-linecap="round"/>
    <path class="wave-dash" d="M 14 96 C 40 100, 52 70, 80 78 C 108 86, 118 106, 146 86 C 174 66, 194 82, 226 68" fill="none" stroke="{violet}" stroke-width="1.8" stroke-linecap="round"/>
    <circle class="pulse" cx="178" cy="58" r="9" fill="{cyan}" fill-opacity="0.22"/>
    <circle cx="178" cy="58" r="3.8" fill="{cyan}"/>
    <circle cx="120" cy="76" r="3.2" fill="{violet}"/>

    <!-- Verified Credential Chips -->
    <g transform="translate(14, 116)">
      <rect x="0" y="0" width="102" height="24" rx="6" fill="{chip_bg}" stroke="{chip_bd}" stroke-width="1"/>
      <text x="51" y="15.5" text-anchor="middle" fill="{chip_tx}" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700">UGC-NET · CS</text>
      <rect x="110" y="0" width="102" height="24" rx="6" fill="{chip_bg}" stroke="{chip_bd}" stroke-width="1"/>
      <text x="161" y="15.5" text-anchor="middle" fill="{chip_tx}" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700">AWS Certified</text>
      <rect x="0" y="32" width="212" height="26" rx="6" fill="{cta_bg}" stroke="{cta_bd}" stroke-width="1"/>
      <text x="106" y="49" text-anchor="middle" fill="{cta_tx}" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700">priyeshskulkarni.github.io ↗</text>
    </g>
  </g>

  <!-- Left-Side Editorial Hero + Animated Role Switcher -->
  <g transform="translate(36, 30)">
    <rect x="0" y="0" width="256" height="24" rx="12" fill="{pill_bg}" stroke="{pill_bd}" stroke-width="1"/>
    <circle class="pulse" cx="15" cy="12" r="4" fill="{emerald}"/>
    <text x="27" y="15.5" fill="{pill_tx}" font-family="'Segoe UI', sans-serif" font-size="9.8" font-weight="700" letter-spacing="0.9">ONLINE · PUNE, INDIA · REMOTE GLOBAL</text>

    <text x="0" y="66" fill="{title_c}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="33" font-weight="700" letter-spacing="0.2">Priyesh Shailesh Kulkarni</text>

    <!-- CSS Animated Rotating Role Banner (inline opacity="0" ensures clean static fallback) -->
    <g transform="translate(0, 96)" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15.5" font-weight="700">
      <text class="r1" x="0" y="0" fill="{cyan}">▸ AI / ML &amp; Scientific Computing Engineer</text>
      <text class="r2" x="0" y="0" fill="{violet}" opacity="0">▸ Full-Stack &amp; Cloud / DevOps Architect</text>
      <text class="r3" x="0" y="0" fill="{emerald}" opacity="0">▸ Healthcare Compliance Web Builder (MH Bill 2026)</text>
      <text class="r4" x="0" y="0" fill="{sky}" opacity="0">▸ Ph.D. Scholar &amp; JRF (CS) · MIT-WPU Pune</text>
    </g>

    <text x="0" y="126" fill="{body_c}" font-family="'Segoe UI', sans-serif" font-size="12.8">Engineering production AI &amp; voice systems, static security auditors,</text>
    <text x="0" y="146" fill="{body_c}" font-family="'Segoe UI', sans-serif" font-size="12.8">physics-informed energy ML, and trilingual DPDP healthcare suites.</text>

    <!-- Bottom Neon Spec Strip -->
    <g transform="translate(0, 168)">
      <rect x="0" y="0" width="144" height="24" rx="6" fill="{chip_bg}" stroke="{cyan}" stroke-opacity="0.45" stroke-width="1"/>
      <text x="72" y="15.5" text-anchor="middle" fill="{title_c}" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600">MIT-WPU Ph.D. JRF</text>

      <rect x="154" y="0" width="166" height="24" rx="6" fill="{chip_bg}" stroke="{violet}" stroke-opacity="0.55" stroke-width="1"/>
      <text x="237" y="15.5" text-anchor="middle" fill="{title_c}" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600">4+ Yrs Industry &amp; Teaching</text>

      <rect x="330" y="0" width="128" height="24" rx="6" fill="{chip_bg}" stroke="{emerald}" stroke-opacity="0.55" stroke-width="1"/>
      <text x="394" y="15.5" text-anchor="middle" fill="{title_c}" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600">EN · MR · HI Fluent</text>
    </g>
  </g>
</svg>
'''


def build_terminal(dark: bool) -> str:
    if dark:
        bg = "#060B17"
        bar = "#0B1326"
        bd = "#1E3A5F"
        cyan = "#00F5FF"
        violet = "#C084FC"
        emerald = "#34D399"
        amber = "#FBBF24"
        text = "#E2E8F0"
        muted = "#64748B"
    else:
        bg = "#FFFFFF"
        bar = "#F1F5F9"
        bd = "#CBD5E1"
        cyan = "#0284C7"
        violet = "#7C3AED"
        emerald = "#059669"
        amber = "#B45309"
        text = "#0F172A"
        muted = "#64748B"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="214" viewBox="0 0 900 214" role="img" aria-label="Priyesh Kulkarni Interactive CLI Profile Readout">
  <style>
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    .cursor {{ animation: blink 1.1s step-end infinite; }}
  </style>
  <rect x="0.75" y="0.75" width="898.5" height="212.5" rx="12" fill="{bg}" stroke="{bd}" stroke-width="1.4"/>
  <rect x="1.5" y="1.5" width="897" height="32" rx="10" fill="{bar}"/>
  <line x1="1" y1="33" x2="899" y2="33" stroke="{bd}" stroke-width="1"/>
  <circle cx="20" cy="17.5" r="5" fill="#EF4444"/>
  <circle cx="36" cy="17.5" r="5" fill="#F59E0B"/>
  <circle cx="52" cy="17.5" r="5" fill="#10B981"/>
  <text x="450" y="21" text-anchor="middle" fill="{muted}" font-family="'Cascadia Code', Consolas, monospace" font-size="11" font-weight="600">priyesh@mit-wpu: ~/systems — bash</text>

  <g transform="translate(24, 56)" font-family="'Cascadia Code', Consolas, monospace" font-size="12.2">
    <text x="0" y="0"><tspan fill="{emerald}" font-weight="700">priyesh@mit-wpu</tspan><tspan fill="{muted}">:</tspan><tspan fill="{cyan}" font-weight="700">~/systems</tspan><tspan fill="{muted}">$ </tspan><tspan fill="{text}" font-weight="700">./profile --inspect --live</tspan></text>

    <text x="0" y="26"><tspan fill="{violet}" font-weight="700">  identity    </tspan><tspan fill="{muted}">: </tspan><tspan fill="{text}">Priyesh Shailesh Kulkarni  (Ph.D. Scholar &amp; JRF, Computer Science · MIT-WPU Pune)</tspan></text>
    <text x="0" y="48"><tspan fill="{cyan}" font-weight="700">  engineering </tspan><tspan fill="{muted}">: </tspan><tspan fill="{text}">Python · Java · TypeScript · FastAPI · PyTorch · SciPy · AWS · Docker · Kubernetes</tspan></text>
    <text x="0" y="70"><tspan fill="{emerald}" font-weight="700">  flagships   </tspan><tspan fill="{muted}">: </tspan><tspan fill="{text}">SevaTirth Polyclinic (2-Side Bill 2026) · shipcheck (AST Auditor) · Drilling Physics-ML</tspan></text>
    <text x="0" y="92"><tspan fill="{amber}" font-weight="700">  credentials </tspan><tspan fill="{muted}">: </tspan><tspan fill="{text}">UGC-NET (CS, 76.66%ile) · AWS Cloud Practitioner · Google IT Support · M.Sc. 8.43</tspan></text>
    <text x="0" y="114"><tspan fill="{violet}" font-weight="700">  endpoints   </tspan><tspan fill="{muted}">: </tspan><tspan fill="{cyan}">https://priyeshskulkarni.github.io/</tspan><tspan fill="{muted}">  |  </tspan><tspan fill="{emerald}">te.priyesh@gmail.com</tspan></text>

    <text x="0" y="140"><tspan fill="{emerald}" font-weight="700">priyesh@mit-wpu</tspan><tspan fill="{muted}">:</tspan><tspan fill="{cyan}" font-weight="700">~/systems</tspan><tspan fill="{muted}">$ </tspan><tspan fill="{text}">status --open "AI, Healthcare Web &amp; Backend Sprints"</tspan></text>
    <rect class="cursor" x="634" y="128" width="8.5" height="15" rx="1.5" fill="{cyan}"/>
  </g>
</svg>
'''


def build_divider(dark: bool) -> str:
    rail = "#172542" if dark else "#E2E8F0"
    c1 = "#00F5FF" if dark else "#0284C7"
    c2 = "#A855F7" if dark else "#7C3AED"
    c3 = "#10B981" if dark else "#059669"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="12" viewBox="0 0 900 12" role="img" aria-label="Neon section divider">
  <style>
    @keyframes scan {{
      0% {{ transform: translateX(-180px); }}
      50% {{ transform: translateX(740px); }}
      100% {{ transform: translateX(-180px); }}
    }}
    .beam {{ animation: scan 6.5s ease-in-out infinite; }}
  </style>
  <rect x="0" y="5" width="900" height="2" rx="1" fill="{rail}"/>
  <g class="beam">
    <rect x="0" y="4.5" width="60" height="3" rx="1.5" fill="{c1}"/>
    <rect x="60" y="4.5" width="60" height="3" rx="1.5" fill="{c2}"/>
    <rect x="120" y="4.5" width="60" height="3" rx="1.5" fill="{c3}"/>
  </g>
</svg>
'''


def build_pillars(dark: bool) -> str:
    bg = "#070D1D" if dark else "#FFFFFF"
    bd = "#1E3A5F" if dark else "#CBD5E1"
    title = "#F8FAFC" if dark else "#0F172A"
    sub = "#CBD5E1" if dark else "#334155"
    muted = "#94A3B8" if dark else "#475569"
    c1 = "#00F5FF" if dark else "#0284C7"
    c2 = "#C084FC" if dark else "#7C3AED"
    c3 = "#38BDF8" if dark else "#0369A1"
    c4 = "#34D399" if dark else "#059669"

    cards = [
        (0.6, 212.8, c1, "01 · HEALTHCARE WEB", "2-Side Clinic Suites", "MH Bill 2026 &amp; DPDP 2023", "WCAG AA · QR · EN/MR/HI", "SevaTirth Polyclinic Live →"),
        (228.6, 212.8, c2, "02 · AI &amp; SECURITY", "Agents &amp; Code Audits", "Static AST &amp; Prompt Guard", "LLMs · RAG · Voice · FastAPI", "shipcheck (Zero-Dep) →"),
        (456.6, 212.8, c3, "03 · SCIENTIFIC ML", "Physics-Informed AI", "Drilling, Well &amp; Reservoir", "PyTorch · SciPy · Arps · UQ", "7 Energy ML Repos →"),
        (684.6, 214.8, c4, "04 · CLOUD &amp; DEVOPS", "Production Delivery", "AWS · Docker · Kubernetes", "Terraform · CI/CD · MLOps", "AWS Certified · Automated →"),
    ]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="126" viewBox="0 0 900 126" role="img" aria-label="Core Engineering Streams: Healthcare Web, AI &amp; Security, Scientific ML, Cloud &amp; DevOps">']
    for x, w, accent, tag, h, l1, l2, cta in cards:
        parts.append(f'''  <rect x="{x}" y="2" width="{w}" height="122" rx="11" fill="{bg}" stroke="{bd}" stroke-width="1.2"/>
  <rect x="{x + 15}" y="2" width="64" height="3.5" rx="1.75" fill="{accent}"/>
  <text x="{x + 15}" y="29" fill="{accent}" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" letter-spacing="0.9">{tag}</text>
  <text x="{x + 15}" y="53" fill="{title}" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700">{h}</text>
  <text x="{x + 15}" y="74" fill="{sub}" font-family="'Segoe UI', sans-serif" font-size="11">{l1}</text>
  <text x="{x + 15}" y="91" fill="{muted}" font-family="'Segoe UI', sans-serif" font-size="10.5">{l2}</text>
  <text x="{x + 15}" y="110" fill="{accent}" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700">{cta}</text>''')
    parts.append("</svg>")
    return "\n".join(parts)


def build_footer(dark: bool) -> str:
    bg = "#050914" if dark else "#F8FAFC"
    bd = "#1E3A5F" if dark else "#CBD5E1"
    c1 = "#00F5FF" if dark else "#0284C7"
    c2 = "#A855F7" if dark else "#7C3AED"
    c3 = "#10B981" if dark else "#059669"
    tx = "#F8FAFC" if dark else "#0F172A"
    sub = "#94A3B8" if dark else "#475569"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="106" viewBox="0 0 900 106" role="img" aria-label="Ship production-ready AI, Energy and Healthcare systems — Priyesh Kulkarni">
  <style>
    @keyframes drift1 {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(-28px); }} }}
    @keyframes drift2 {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(28px); }} }}
    .w1 {{ animation: drift1 7s ease-in-out infinite; }}
    .w2 {{ animation: drift2 9s ease-in-out infinite; }}
  </style>
  <rect x="0.75" y="0.75" width="898.5" height="104.5" rx="14" fill="{bg}" stroke="{bd}" stroke-width="1.4"/>
  <path class="w1" d="M -30 78 Q 110 48, 250 76 T 530 76 T 810 76 T 960 76 L 960 105 L -30 105 Z" fill="{c1}" fill-opacity="0.10"/>
  <path class="w2" d="M -30 84 Q 140 58, 290 82 T 600 82 T 940 82 L 940 105 L -30 105 Z" fill="{c2}" fill-opacity="0.11"/>
  <rect x="18" y="101.5" width="288" height="3" rx="1.5" fill="{c1}"/>
  <rect x="306" y="101.5" width="288" height="3" rx="1.5" fill="{c2}"/>
  <rect x="594" y="101.5" width="288" height="3" rx="1.5" fill="{c3}"/>

  <text x="450" y="42" text-anchor="middle" fill="{tx}" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="700" letter-spacing="0.4">SHIP PRODUCTION-READY AI, ENERGY &amp; HEALTHCARE SYSTEMS</text>
  <text x="450" y="66" text-anchor="middle" fill="{sub}" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="600">priyeshskulkarni.github.io   ·   sevatirth/   ·   te.priyesh@gmail.com   ·   Pune, India (Remote Global)</text>
</svg>
'''


def _frame_preview(img_src: Image.Image, out_path: Path, title: str, url_label: str, tag: str, accent_rgb: tuple[int, int, int]):
    W, H = 840, 500
    canvas = Image.new("RGB", (W, H), (5, 9, 20))
    draw = ImageDraw.Draw(canvas)

    # Outer glowing frame
    draw.rounded_rectangle((2, 2, W - 3, H - 3), radius=16, fill=(7, 13, 28), outline=accent_rgb, width=2)
    # Top browser chrome bar
    draw.rounded_rectangle((4, 4, W - 5, 44), radius=14, fill=(11, 19, 38))
    draw.rectangle((4, 28, W - 5, 44), fill=(11, 19, 38))
    draw.line([(4, 44), (W - 5, 44)], fill=(30, 58, 95), width=1)
    # Traffic dots
    for cx, col in ((22, (239, 68, 68)), (38, (245, 158, 11)), (54, (16, 185, 129))):
        draw.ellipse((cx - 5, 19, cx + 5, 29), fill=col)
    # URL pill
    draw.rounded_rectangle((78, 11, 560, 37), radius=8, fill=(5, 11, 24), outline=(30, 58, 95), width=1)
    draw.text((92, 16), url_label, fill=(186, 230, 253), font=_font(14, mono=True))
    # Right accent tag
    draw.rounded_rectangle((578, 11, W - 16, 37), radius=8, fill=accent_rgb)
    draw.text((592, 16), tag, fill=(5, 9, 20), font=_font(13, bold=True))

    # Paste resized content screenshot
    inner_w, inner_h = W - 24, H - 96
    resized = img_src.convert("RGB").resize((inner_w, inner_h), Image.Resampling.LANCZOS)
    canvas.paste(resized, (12, 52))
    draw.rectangle((12, 52, 12 + inner_w, 52 + inner_h), outline=(30, 58, 95), width=1)

    # Bottom caption strip
    draw.text((18, H - 34), title, fill=(241, 245, 249), font=_font(15, bold=True))
    draw.text((W - 140, H - 33), "OPEN LIVE  >>", fill=accent_rgb, font=_font(13, bold=True))

    canvas.save(out_path, format="PNG", optimize=True)


def build_preview_pngs():
    # 1. SevaTirth Split Night + Day preview
    if SEVA_NIGHT.exists() and SEVA_DAY.exists():
        n_img = Image.open(SEVA_NIGHT).convert("RGB")
        d_img = Image.open(SEVA_DAY).convert("RGB").resize(n_img.size, Image.Resampling.LANCZOS)
        w, h = n_img.size
        split = Image.new("RGB", (w, h))
        split.paste(n_img.crop((0, 0, int(w * 0.54), h)), (0, 0))
        split.paste(d_img.crop((int(w * 0.54), 0, w, h)), (int(w * 0.54), 0))
        sd = ImageDraw.Draw(split)
        sd.line([(int(w * 0.54), 0), (int(w * 0.54), h)], fill=(0, 245, 255), width=4)
        _frame_preview(
            split,
            ASSETS / "preview-sevatirth.png",
            "SevaTirth Polyclinic — 2-Side Clinic Suite (Night & Day · EN/MR/HI)",
            "https://priyeshskulkarni.github.io/sevatirth/",
            "MH BILL 2026 · LIVE",
            (0, 245, 255),
        )

    # 2. Portfolio Home + Ask Nova preview
    src_port = OG_CARD if OG_CARD.exists() else PORTFOLIO_SNAP
    if src_port.exists():
        _frame_preview(
            Image.open(src_port),
            ASSETS / "preview-portfolio.png",
            "Interactive Engineering Portfolio + Trilingual Ask Nova AI Assistant",
            "https://priyeshskulkarni.github.io/",
            "LIVE HTTPS · SPA",
            (168, 85, 247),
        )

    # 3. shipcheck Live CLI Audit Preview
    term = Image.new("RGB", (1100, 620), (6, 11, 22))
    td = ImageDraw.Draw(term)
    lines = [
        ("$ python shipcheck.py --repo https://github.com/priyeshskulkarni/shipcheck", (52, 211, 153)),
        ("====================================================================", (56, 189, 248)),
        ("  SHIPCHECK — Production & AI-Code Readiness Auditor (Zero-Dep)", (248, 250, 252)),
        ("====================================================================", (56, 189, 248)),
        ("  Project  : priyeshskulkarni/shipcheck", (203, 213, 225)),
        ("  Engine   : Python 3.12 Stdlib · AST Security · Prompt Injection Guard", (203, 213, 225)),
        ("  Scanned  : 14 production source files · 0 external dependencies", (148, 163, 184)),
        ("", (0, 0, 0)),
        ("  SHIP-READINESS SCORE: 100 / 100   [SHIP-READY]", (16, 185, 129)),
        ("  [##################################################] 100%", (0, 245, 255)),
        ("", (0, 0, 0)),
        ("  Critical: 0   |   High: 0   |   Medium: 0   |   CI Tests: 27/27 OK", (52, 211, 153)),
        ("", (0, 0, 0)),
        ("  Active Rulesets:", (192, 132, 252)),
        ("   [PASS] SEC-*   Hardcoded API keys, Stripe/Twilio/OpenAI/GitHub tokens", (186, 230, 253)),
        ("   [PASS] CODE-*  Unsafe eval/exec, shell=True, pickle, weak crypto", (186, 230, 253)),
        ("   [PASS] AI-*    Prompt interpolation injection, unguarded LLM JSON", (186, 230, 253)),
        ("   [PASS] OPS-*   Dockerfile USER root, lockfiles, CI workflow hygiene", (186, 230, 253)),
    ]
    y = 28
    for txt, col in lines:
        if txt:
            td.text((34, y), txt, fill=col, font=_font(21, bold=("SCORE" in txt or "SHIPCHECK" in txt), mono=True))
        y += 31
    _frame_preview(
        term,
        ASSETS / "preview-shipcheck.png",
        "shipcheck — Static Production & AI-Code Security Auditor (27/27 Tests)",
        "github.com/priyeshskulkarni/shipcheck",
        "PYTHON STDLIB · CI",
        (16, 185, 129),
    )


def main():
    outputs = {
        "banner-dark.svg": build_banner(True),
        "banner-light.svg": build_banner(False),
        "terminal-dark.svg": build_terminal(True),
        "terminal-light.svg": build_terminal(False),
        "divider-dark.svg": build_divider(True),
        "divider-light.svg": build_divider(False),
        "pillars-dark.svg": build_pillars(True),
        "pillars-light.svg": build_pillars(False),
        "footer-dark.svg": build_footer(True),
        "footer-light.svg": build_footer(False),
    }
    for name, content in outputs.items():
        # Strict XML validation before writing!
        ET.fromstring(content)
        (ASSETS / name).write_text(content, encoding="utf-8")
        print(f"SVG_VALID_OK: {name} ({len(content)} B)")
    build_preview_pngs()
    for p in sorted(ASSETS.glob("preview-*.png")):
        print(f"PNG_OK: {p.name} ({p.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
