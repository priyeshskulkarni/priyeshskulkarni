"""Generate Claude / Anthropic-inspired Dark & Light animated SVG profile assets
with crisp pixel-art Claw'd mascots and Claude Code TUI terminal aesthetics.
Zero external dependencies (Python 3 stdlib only). Strictly XML-validated.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def _palette(dark: bool) -> dict[str, str]:
    if dark:
        return {
            "bg": "#191817",
            "surface": "#22211F",
            "card": "#2A2926",
            "bar": "#1E1D1B",
            "border": "#3A3834",
            "border_hi": "#524F49",
            "text": "#F2F1EC",
            "soft": "#C5C2BA",
            "muted": "#8C8981",
            "terra": "#D97757",
            "terra_hi": "#E69378",
            "sage": "#5DA37E",
            "slate": "#8B9CD6",
            "amber": "#D9A05B",
            "spark": "#38A3FF",
            "eye": "#191817",
            "pill_bg": "#2B2926",
        }
    return {
        "bg": "#FAF9F5",
        "surface": "#FFFFFF",
        "card": "#F3F0E9",
        "bar": "#EFECE5",
        "border": "#DDD8CE",
        "border_hi": "#C7C0B3",
        "text": "#1C1B19",
        "soft": "#42403B",
        "muted": "#726F67",
        "terra": "#C96442",
        "terra_hi": "#D97757",
        "sage": "#3D825D",
        "slate": "#5B6FA8",
        "amber": "#B57B34",
        "spark": "#1E88E5",
        "eye": "#1C1B19",
        "pill_bg": "#F4EDE6",
    }


def _clawd_sprite(
    x: float,
    y: float,
    scale: float,
    terra: str,
    eye: str,
    variant: str = "idle",
    spark: str = "#38A3FF",
) -> str:
    """Crisp pixel-art Claw'd mascot inspired by Claude Code sprites."""
    # Base 12x9 pixel grid (each unit = 4px)
    parts: list[str] = [f'<g transform="translate({x},{y}) scale({scale})">']
    # Main rectangular body (x=8..40, y=8..28)
    parts.append(f'<rect x="8" y="8" width="32" height="20" fill="{terra}"/>')
    # Arms
    if variant == "cheer":
        parts.append(f'<rect x="0" y="0" width="8" height="12" fill="{terra}"/>')
        parts.append(f'<rect x="40" y="0" width="8" height="12" fill="{terra}"/>')
    else:
        parts.append(f'<rect x="2" y="14" width="6" height="8" fill="{terra}"/>')
        parts.append(f'<rect x="40" y="14" width="6" height="8" fill="{terra}"/>')
    # 4 legs
    for lx in (10, 18, 26, 34):
        parts.append(f'<rect x="{lx}" y="28" width="4" height="8" fill="{terra}"/>')
    # Eyes
    if variant == "happy":
        parts.append(
            f'<polyline points="14,14 19,17 14,20" fill="none" stroke="{eye}" stroke-width="2.4" stroke-linecap="square"/>'
        )
        parts.append(
            f'<polyline points="34,14 29,17 34,20" fill="none" stroke="{eye}" stroke-width="2.4" stroke-linecap="square"/>'
        )
    elif variant == "headphones":
        parts.append('<path d="M 10 8 C 10 -2, 38 -2, 38 8" fill="none" stroke="#4F6FA8" stroke-width="3.2"/>')
        parts.append('<rect x="6" y="10" width="4" height="10" rx="1" fill="#4F6FA8"/>')
        parts.append('<rect x="38" y="10" width="4" height="10" rx="1" fill="#4F6FA8"/>')
        parts.append(f'<rect x="14" y="16" width="5" height="2.4" fill="{eye}"/>')
        parts.append(f'<rect x="29" y="16" width="5" height="2.4" fill="{eye}"/>')
    elif variant == "detective":
        parts.append('<rect x="6" y="5" width="36" height="3.5" fill="#2A2724"/>')
        parts.append('<rect x="12" y="-2" width="24" height="7" fill="#3D3630"/>')
        parts.append('<rect x="12" y="3" width="24" height="2" fill="#8C6D46"/>')
        parts.append(f'<rect x="14" y="14" width="4" height="6" fill="{eye}"/>')
        parts.append('<circle cx="32" cy="17" r="6" fill="#201F1D" stroke="#5B7DC4" stroke-width="2.2"/>')
        parts.append('<circle cx="32" cy="17" r="2.2" fill="#ECEBE6"/>')
    else:
        parts.append(f'<rect x="14" y="14" width="4.5" height="6.5" fill="{eye}"/>')
        parts.append(f'<rect x="29.5" y="14" width="4.5" height="6.5" fill="{eye}"/>')

    if variant == "sparkle":
        parts.append(
            f'<g class="sparkle-pulse" fill="{spark}">'
            '<rect x="18" y="-10" width="4" height="12"/>'
            '<rect x="14" y="-6" width="12" height="4"/>'
            '<rect x="34" y="-8" width="3" height="9"/>'
            '<rect x="31" y="-5" width="9" height="3"/>'
            '<rect x="28" y="1" width="3" height="3"/>'
            "</g>"
        )
    parts.append("</g>")
    return "".join(parts)


def build_banner(dark: bool) -> str:
    c = _palette(dark)
    sprite_idle = _clawd_sprite(112, 108, 1.35, c["terra"], c["eye"], "sparkle", c["spark"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="318" viewBox="0 0 900 318" role="img" aria-label="Priyesh Shailesh Kulkarni — Claude Code Styled AI &amp; Agentic Systems Profile">
  <style>
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes floatBot {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes sparkPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes role1 {{ 0%, 22% {{ opacity: 1; }} 25%, 97% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
    @keyframes role2 {{ 0%, 24% {{ opacity: 0; }} 27%, 47% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes role3 {{ 0%, 49% {{ opacity: 0; }} 52%, 72% {{ opacity: 1; }} 75%, 100% {{ opacity: 0; }} }}
    @keyframes role4 {{ 0%, 74% {{ opacity: 0; }} 77%, 96% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    .cursor {{ animation: blink 1.05s step-end infinite; }}
    .bot-bob {{ animation: floatBot 2.8s ease-in-out infinite; }}
    .sparkle-pulse {{ animation: sparkPulse 1.8s ease-in-out infinite; }}
    .r1 {{ animation: role1 14s ease-in-out infinite; }}
    .r2 {{ animation: role2 14s ease-in-out infinite; opacity: 0; }}
    .r3 {{ animation: role3 14s ease-in-out infinite; opacity: 0; }}
    .r4 {{ animation: role4 14s ease-in-out infinite; opacity: 0; }}
  </style>

  <!-- Claude Code Outer Terminal Window -->
  <rect x="0.75" y="0.75" width="898.5" height="316.5" rx="14" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1.5"/>
  <rect x="1.5" y="1.5" width="897" height="34" rx="12" fill="{c['bar']}"/>
  <line x1="1" y1="35" x2="899" y2="35" stroke="{c['border']}" stroke-width="1"/>
  <circle cx="22" cy="18" r="5.5" fill="#E06C5A"/>
  <circle cx="40" cy="18" r="5.5" fill="#E5B85B"/>
  <circle cx="58" cy="18" r="5.5" fill="#5DA37E"/>
  <text x="450" y="22" text-anchor="middle" fill="{c['muted']}" font-family="'Cascadia Code', Consolas, monospace" font-size="11" font-weight="600">priyesh@nexus-ai  —  claude-code · agentic-systems-workspace</text>

  <!-- Inner Dashed Terracotta TUI Frame (exact Claude Code v2.0 layout) -->
  <rect x="20" y="52" width="860" height="214" rx="10" fill="{c['surface']}" stroke="{c['terra']}" stroke-width="1.35" stroke-dasharray="4 3"/>

  <!-- Frame Title Cutout -->
  <rect x="38" y="42" width="334" height="20" rx="4" fill="{c['bg']}"/>
  <text x="48" y="56" fill="{c['terra']}" font-family="'Cascadia Code', Consolas, monospace" font-size="12" font-weight="700">Priyesh Kulkarni</text>
  <text x="176" y="56" fill="{c['muted']}" font-family="'Cascadia Code', Consolas, monospace" font-size="11.5">v2.6 · Agentic AI</text>

  <!-- Center Vertical Divider -->
  <line x1="364" y1="68" x2="364" y2="252" stroke="{c['terra']}" stroke-opacity="0.55" stroke-width="1.1" stroke-dasharray="3 3"/>

  <!-- LEFT PANE: Welcome + Animated Claw'd Mascot + Rotating Roles -->
  <text x="192" y="88" text-anchor="middle" fill="{c['text']}" font-family="'Cascadia Code', Consolas, monospace" font-size="15.5" font-weight="700">Welcome to Priyesh's Lab!</text>
  <g class="bot-bob">{sprite_idle}</g>

  <g font-family="'Cascadia Code', Consolas, monospace" font-size="11" font-weight="700" text-anchor="middle">
    <text class="r1" x="192" y="188" fill="{c['terra']}">Agentic AI &amp; Multi-Agent Architect</text>
    <text class="r2" x="192" y="188" fill="{c['sage']}" opacity="0">Microsoft Foundry · Copilot Studio · MCP</text>
    <text class="r3" x="192" y="188" fill="{c['slate']}" opacity="0">Full-Stack · Cloud/DevOps · AI Security</text>
    <text class="r4" x="192" y="188" fill="{c['amber']}" opacity="0">Ph.D. Scholar &amp; JRF (CS) · MIT-WPU Pune</text>
  </g>

  <text x="192" y="210" text-anchor="middle" fill="{c['soft']}" font-family="'Cascadia Code', Consolas, monospace" font-size="10.8">Ph.D. (CS) · UGC-NET · AWS Certified</text>
  <text x="192" y="229" text-anchor="middle" fill="{c['muted']}" font-family="'Cascadia Code', Consolas, monospace" font-size="10.2">~/github/priyeshskulkarni · Pune, IN</text>
  <text x="192" y="248" text-anchor="middle" fill="{c['sage']}" font-family="'Cascadia Code', Consolas, monospace" font-size="9.8" font-weight="600">● Less hype. More production engineering.</text>

  <!-- RIGHT PANE TOP: Recent Shipped Activity -->
  <g transform="translate(384, 72)" font-family="'Cascadia Code', Consolas, monospace">
    <text x="0" y="10" fill="{c['terra']}" font-size="12" font-weight="700">Recent Shipped Systems</text>
    <text x="0" y="31" fill="{c['muted']}" font-size="10.8">live   </text>
    <text x="64" y="31" fill="{c['text']}" font-size="11" font-weight="600">NEXUS-AgentOps</text>
    <text x="180" y="31" fill="{c['soft']}" font-size="10.5">LangGraph · MCP · HITL · Foundry</text>

    <text x="0" y="51" fill="{c['muted']}" font-size="10.8">live   </text>
    <text x="64" y="51" fill="{c['text']}" font-size="11" font-weight="600">Revenue-OS</text>
    <text x="180" y="51" fill="{c['soft']}" font-size="10.5">9-Agent n8n DAG · shipcheck CRM</text>

    <text x="0" y="71" fill="{c['muted']}" font-size="10.8">live   </text>
    <text x="64" y="71" fill="{c['text']}" font-size="11" font-weight="600">voice-agent</text>
    <text x="180" y="71" fill="{c['soft']}" font-size="10.5">Twilio Relay · 96/96 Tests</text>

    <text x="0" y="91" fill="{c['muted']}" font-size="10.8">audit  </text>
    <text x="64" y="91" fill="{c['text']}" font-size="11" font-weight="600">shipcheck</text>
    <text x="180" y="91" fill="{c['soft']}" font-size="10.5">Zero-Dep AI Security (100/100)</text>

    <!-- Horizontal Separator -->
    <line x1="0" y1="106" x2="474" y2="106" stroke="{c['terra']}" stroke-opacity="0.45" stroke-width="1" stroke-dasharray="3 3"/>

    <!-- RIGHT PANE BOTTOM: Slash Commands / Capabilities -->
    <text x="0" y="126" fill="{c['terra']}" font-size="12" font-weight="700">Available Capabilities</text>
    <text x="0" y="146" fill="{c['text']}" font-size="10.8"><tspan fill="{c['sage']}" font-weight="700">/agents</tspan>    Multi-agent orchestration, MCP, HITL &amp; Agent 365</text>
    <text x="0" y="164" fill="{c['text']}" font-size="10.8"><tspan fill="{c['slate']}" font-weight="700">/security</tspan>  Prompt-injection guardrails, RBAC &amp; AST auditing</text>
    <text x="0" y="182" fill="{c['text']}" font-size="10.8"><tspan fill="{c['amber']}" font-weight="700">/research</tspan>  Physics-informed ML, drilling rheology &amp; healthcare</text>
  </g>

  <!-- Bottom Interactive Prompt Input Strip -->
  <line x1="16" y1="280" x2="884" y2="280" stroke="{c['border']}" stroke-width="1"/>
  <text x="24" y="302" fill="{c['terra']}" font-family="'Cascadia Code', Consolas, monospace" font-size="13" font-weight="700">&gt;</text>
  <rect class="cursor" x="40" y="289" width="8.5" height="16" rx="1.5" fill="{c['terra']}"/>
  <text x="55" y="302" fill="{c['muted']}" font-family="'Cascadia Code', Consolas, monospace" font-size="12">Try "inspect NEXUS-AgentOps, run Revenue-OS, or audit any repo with shipcheck"</text>
  <text x="876" y="302" text-anchor="end" fill="{c['sage']}" font-family="'Cascadia Code', Consolas, monospace" font-size="10.5" font-weight="600">priyeshskulkarni.github.io ↗</text>
</svg>
'''


def build_pillars(dark: bool) -> str:
    c = _palette(dark)
    cards = [
        (
            "Agentic AI &amp; Multi-Agent",
            "AGENTIC AI",
            "NEXUS-AgentOps, Revenue-OS (9 bots),",
            "LangGraph, MCP, Foundry &amp; Copilot.",
            c["terra"],
            "sparkle",
        ),
        (
            "AI Security &amp; Auditing",
            "ZERO-TRUST",
            "shipcheck (100/100), prompt-injection",
            "guards, RBAC, HITL &amp; OTel spans.",
            c["amber"],
            "detective",
        ),
        (
            "Voice, Web &amp; Healthcare",
            "FULL-STACK",
            "Voice Receptionist AI (96/96 tests)",
            "&amp; SevaTirth 2-Side Bill 2026 suite.",
            c["sage"],
            "headphones",
        ),
        (
            "Scientific &amp; Energy ML",
            "PH.D. CS JRF",
            "MIT-WPU Pune · physics-informed",
            "drilling rheology, ROP &amp; energy ML.",
            c["slate"],
            "cheer",
        ),
    ]

    blocks: list[str] = []
    for idx, (title, tag, l1, l2, accent, variant) in enumerate(cards):
        cx = 16 + idx * 218
        sprite = _clawd_sprite(154, 18, 0.78, c["terra"], c["eye"], variant, c["spark"])
        blocks.append(
            f'<g transform="translate({cx}, 14)">'
            f'<rect width="208" height="146" rx="10" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.2"/>'
            f'<rect x="12" y="1" width="64" height="3" rx="1.5" fill="{accent}"/>'
            f"{sprite}"
            f'<rect x="14" y="18" width="84" height="20" rx="5" fill="{c["card"]}" stroke="{c["border"]}" stroke-width="1"/>'
            f'<text x="56" y="31.5" text-anchor="middle" fill="{accent}" font-family="\'Cascadia Code\', Consolas, monospace" font-size="9" font-weight="700">{tag}</text>'
            f'<text x="14" y="68" fill="{c["text"]}" font-family="\'Segoe UI\', sans-serif" font-size="12.5" font-weight="700">{title}</text>'
            f'<text x="14" y="94" fill="{c["soft"]}" font-family="\'Segoe UI\', sans-serif" font-size="10.4">{l1}</text>'
            f'<text x="14" y="112" fill="{c["soft"]}" font-family="\'Segoe UI\', sans-serif" font-size="10.4">{l2}</text>'
            f'<line x1="14" y1="128" x2="194" y2="128" stroke="{c["border"]}" stroke-width="1"/>'
            f"</g>"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="174" viewBox="0 0 900 174" role="img" aria-label="Core Engineering Pillars">
  <rect x="0.75" y="0.75" width="898.5" height="172.5" rx="12" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1.2"/>
  {"".join(blocks)}
</svg>
'''


def build_divider(dark: bool) -> str:
    c = _palette(dark)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="18" viewBox="0 0 900 18" role="presentation">
  <line x1="12" y1="9" x2="888" y2="9" stroke="{c['border']}" stroke-width="1.2" stroke-dasharray="4 4"/>
  <rect x="412" y="7" width="76" height="4" rx="2" fill="{c['terra']}"/>
  <circle cx="396" cy="9" r="3" fill="{c['sage']}"/>
  <circle cx="504" cy="9" r="3" fill="{c['slate']}"/>
</svg>
'''


def build_footer(dark: bool) -> str:
    c = _palette(dark)
    bot_left = _clawd_sprite(28, 22, 0.9, c["terra"], c["eye"], "happy")
    bot_right = _clawd_sprite(824, 22, 0.9, c["terra"], c["eye"], "cheer")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="82" viewBox="0 0 900 82" role="img" aria-label="Build Production-Ready Agentic AI, Security &amp; Scientific Systems">
  <rect x="0.75" y="0.75" width="898.5" height="80.5" rx="12" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1.3"/>
  <rect x="18" y="1.5" width="864" height="3" rx="1.5" fill="{c['terra']}"/>
  {bot_left}
  <text x="450" y="37" text-anchor="middle" fill="{c['text']}" font-family="'Cascadia Code', Consolas, monospace" font-size="14" font-weight="700">Less hype. More production multi-agent &amp; AI systems.</text>
  <text x="450" y="59" text-anchor="middle" fill="{c['muted']}" font-family="'Cascadia Code', Consolas, monospace" font-size="11">te.priyesh@gmail.com  ·  priyeshskulkarni.github.io  ·  Pune, India (Remote Global)</text>
  {bot_right}
</svg>
'''


def main() -> None:
    generators = [
        ("banner", build_banner),
        ("pillars", build_pillars),
        ("divider", build_divider),
        ("footer", build_footer),
    ]
    for name, fn in generators:
        for dark, suffix in ((True, "dark"), (False, "light")):
            svg = fn(dark)
            ET.fromstring(svg)  # strict XML validation
            out = ASSETS / f"{name}-{suffix}.svg"
            out.write_text(svg, encoding="utf-8")
            print(f"BUILT: {out.name} ({len(svg)} B)")


if __name__ == "__main__":
    main()
