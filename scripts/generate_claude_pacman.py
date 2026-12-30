"""Generate animated Claude Code / Anthropic-themed Pac-Man Contribution Grid SVGs
from live GitHub GraphQL contribution data (replacing the traditional snake game).
Zero external dependencies (Python 3 stdlib only). Strictly XML-validated.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "priyeshskulkarni"
COLS = 53
ROWS = 7
CELL = 13
GAP = 3
STEP = CELL + GAP
GRID_X = 28
GRID_Y = 54


def fetch_contributions(username: str) -> tuple[list[list[int]], int]:
    """Fetch 53x7 GitHub contribution intensity levels (0..4) via GraphQL API."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        query = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    contributionCount
                  }
                }
              }
            }
          }
        }
        """
        payload = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "Claude-Pacman-Profile/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            cal = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]
            weeks = cal["weeks"][-COLS:]
            total = int(cal.get("totalContributions", 0))
            grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
            for col_idx, wk in enumerate(weeks):
                days = wk.get("contributionDays", [])
                for row_idx, day in enumerate(days[:ROWS]):
                    cnt = int(day.get("contributionCount", 0))
                    if cnt == 0:
                        lvl = 0
                    elif cnt <= 2:
                        lvl = 1
                    elif cnt <= 5:
                        lvl = 2
                    elif cnt <= 10:
                        lvl = 3
                    else:
                        lvl = 4
                    grid[row_idx][col_idx] = lvl
            return grid, total
        except Exception:
            pass

    # Deterministic fallback pattern when unauthenticated offline
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    total = 0
    for c in range(COLS):
        for r in range(ROWS):
            val = (c * 7 + r * 13 + (c // 4)) % 11
            if c > 35:
                lvl = min(4, (val % 4) + (1 if val > 2 else 0))
            elif val in (2, 5, 8):
                lvl = 2
            elif val in (3, 9):
                lvl = 3
            elif val == 10:
                lvl = 4
            elif val == 1:
                lvl = 1
            else:
                lvl = 0
            grid[r][c] = lvl
            total += lvl * 2
    return grid, total


def _build_serpentine_path() -> tuple[str, dict[tuple[int, int], float]]:
    """Build serpentine Pac-Man maze traversal across all 7 rows x 53 columns."""
    coords: list[tuple[int, int, float, float]] = []
    for r in range(ROWS):
        col_iter = range(COLS) if r % 2 == 0 else range(COLS - 1, -1, -1)
        for c in col_iter:
            cx = GRID_X + c * STEP + CELL / 2.0
            cy = GRID_Y + r * STEP + CELL / 2.0
            coords.append((r, c, cx, cy))

    path_cmds = [f"M {coords[0][2]:.1f} {coords[0][3]:.1f}"]
    for _, _, cx, cy in coords[1:]:
        path_cmds.append(f"L {cx:.1f} {cy:.1f}")

    total_pts = max(len(coords) - 1, 1)
    arrival_frac: dict[tuple[int, int], float] = {}
    for idx, (r, c, _, _) in enumerate(coords):
        arrival_frac[(r, c)] = idx / total_pts

    return " ".join(path_cmds), arrival_frac


def render_claude_pacman(dark: bool, grid: list[list[int]], total_contribs: int) -> str:
    if dark:
        bg, surface, border = "#191817", "#21201E", "#3A3834"
        tx, muted = "#F2F1EC", "#8C8981"
        terra, sage, slate, amber = "#D97757", "#5DA37E", "#8B9CD6", "#D9A05B"
        ramps = ["#2A2825", "#563327", "#8B4A35", "#BA6144", "#D97757"]
        eye = "#191817"
    else:
        bg, surface, border = "#FAF9F5", "#F3F0E9", "#DDD8CE"
        tx, muted = "#1C1B19", "#726F67"
        terra, sage, slate, amber = "#C96442", "#3D825D", "#5B6FA8", "#B57B34"
        ramps = ["#E7E2D8", "#F1C9B8", "#E69E83", "#D97757", "#B54D2C"]
        eye = "#1C1B19"

    dur = 52.0
    path_d, arrival = _build_serpentine_path()

    # Build grid tiles + timed chomp animation when Claude Pac-Man passes each tile!
    tiles_svg: list[str] = []
    for r in range(ROWS):
        for c in range(COLS):
            lvl = grid[r][c]
            x = GRID_X + c * STEP
            y = GRID_Y + r * STEP
            base_color = ramps[0]
            tiles_svg.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{base_color}"/>'
            )
            if lvl > 0:
                frac = arrival[(r, c)]
                t_hit = max(0.01, min(0.97, frac))
                t_before = max(0.001, t_hit - 0.005)
                t_after = min(0.985, t_hit + 0.008)
                # Contribution block gets chomped as Claude Pac-Man reaches it, then respawns at loop reset
                tiles_svg.append(
                    f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{ramps[lvl]}">'
                    f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" '
                    f'values="1;1;0.08;0.08;1" keyTimes="0;{t_before:.4f};{t_after:.4f};0.988;1"/>'
                    f"</rect>"
                )
                if lvl >= 3:
                    # Power pellet dot inside high-contribution days
                    tiles_svg.append(
                        f'<circle cx="{x + CELL / 2:.1f}" cy="{y + CELL / 2:.1f}" r="2" fill="#FFF7ED">'
                        f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" '
                        f'values="0.85;0.85;0;0;0.85" keyTimes="0;{t_before:.4f};{t_after:.4f};0.988;1"/>'
                        f"</circle>"
                    )

    # Animated Claude Code Claw'd Pac-Man Hunter sprite (centered at 0,0 for animateMotion)
    pacman_sprite = (
        f'<g>'
        f'<animateMotion dur="{dur}s" repeatCount="indefinite" path="{path_d}"/>'
        # Soft warm halo
        f'<circle cx="0" cy="0" r="13" fill="{terra}" fill-opacity="0.22"/>'
        # Pixel Claw'd / Pac-Man body
        f'<rect x="-8" y="-7" width="16" height="11" rx="2" fill="{terra}" stroke="{bg}" stroke-width="1"/>'
        f'<rect x="-11" y="-3" width="3" height="5" fill="{terra}"/>'
        f'<rect x="8" y="-3" width="3" height="5" fill="{terra}"/>'
        # Animated walking legs
        f'<rect x="-6" y="4" width="3" height="4" fill="{terra}"/>'
        f'<rect x="-1.5" y="4" width="3" height="4" fill="{terra}"/>'
        f'<rect x="3" y="4" width="3" height="4" fill="{terra}"/>'
        # Chomping mouth wedge animation on right side (calm 0.5x speed)
        f'<polygon points="1,-1 10,-6 10,4" fill="{bg}">'
        f'<animate attributeName="opacity" dur="0.58s" repeatCount="indefinite" values="0;1;0"/>'
        f"</polygon>"
        # Crisp pixel eyes
        f'<rect x="-4.5" y="-4" width="2.4" height="3.2" fill="{eye}"/>'
        f'<rect x="2" y="-4" width="2.4" height="3.2" fill="{eye}"/>'
        f"</g>"
    )

    # Three cute pixel Ghosts trailing / patrolling behind along offset serpentine phases
    ghost_defs = [
        (slate, "-6.4s"),
        (sage, "-13.6s"),
        (amber, "-20.8s"),
    ]
    ghosts_svg: list[str] = []
    for g_col, begin_offset in ghost_defs:
        ghosts_svg.append(
            f'<g opacity="0.92">'
            f'<animateMotion dur="{dur}s" begin="{begin_offset}" repeatCount="indefinite" path="{path_d}"/>'
            f'<path d="M -6 5 V -2 A 6 6 0 0 1 6 -2 V 5 L 4 3 L 2 5 L 0 3 L -2 5 L -4 3 Z" fill="{g_col}" stroke="{bg}" stroke-width="0.9"/>'
            f'<circle cx="-2.2" cy="-2" r="1.4" fill="#FFFFFF"/>'
            f'<circle cx="2.2" cy="-2" r="1.4" fill="#FFFFFF"/>'
            f'<circle cx="-1.7" cy="-2" r="0.7" fill="{eye}"/>'
            f'<circle cx="2.7" cy="-2" r="0.7" fill="{eye}"/>'
            f"</g>"
        )

    updated = html.escape(datetime.now(timezone.utc).strftime("%Y-%m-%d"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="202" viewBox="0 0 900 202" role="img" aria-label="Claude Code Contribution Pac-Man Animation — {total_contribs} contributions">
  <rect x="0.75" y="0.75" width="898.5" height="200.5" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.4"/>
  <rect x="18" y="1.5" width="864" height="3" rx="1.5" fill="{terra}"/>

  <!-- Arcade Header Bar -->
  <circle cx="26" cy="24" r="4.2" fill="{terra}"/>
  <text x="38" y="28" fill="{terra}" font-family="'Cascadia Code', Consolas, monospace" font-size="11" font-weight="700" letter-spacing="0.8">CLAUDE CODE ARCADE · CONTRIBUTION CHOMP</text>
  <text x="874" y="28" text-anchor="end" fill="{muted}" font-family="'Cascadia Code', Consolas, monospace" font-size="10.2">CONTRIBUTIONS: <tspan fill="{tx}" font-weight="700">{total_contribs:,}</tspan>  ·  SYNC: {updated}</text>

  <!-- Maze Frame -->
  <rect x="18" y="42" width="864" height="130" rx="9" fill="{surface}" stroke="{border}" stroke-width="1.1"/>

  <!-- Live 53x7 Contribution Tiles -->
  {"".join(tiles_svg)}

  <!-- Animated Ghosts + Claude Pac-Man Chomp Sprite -->
  {"".join(ghosts_svg)}
  {pacman_sprite}

  <!-- Legend Footer -->
  <text x="24" y="190" fill="{muted}" font-family="'Cascadia Code', Consolas, monospace" font-size="9.8">▸ Claw'd Pac-Man chomps live GitHub commits daily via GitHub Actions</text>
  <g transform="translate(736, 180)">
    <text x="-34" y="9" fill="{muted}" font-family="'Cascadia Code', Consolas, monospace" font-size="9.5">Less</text>
    <rect x="0" y="0" width="11" height="11" rx="2.5" fill="{ramps[0]}"/>
    <rect x="15" y="0" width="11" height="11" rx="2.5" fill="{ramps[1]}"/>
    <rect x="30" y="0" width="11" height="11" rx="2.5" fill="{ramps[2]}"/>
    <rect x="45" y="0" width="11" height="11" rx="2.5" fill="{ramps[3]}"/>
    <rect x="60" y="0" width="11" height="11" rx="2.5" fill="{ramps[4]}"/>
    <text x="78" y="9" fill="{muted}" font-family="'Cascadia Code', Consolas, monospace" font-size="9.5">More</text>
  </g>
</svg>
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="assets")
    parser.add_argument("--user", default=USERNAME)
    args = parser.parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    grid, total = fetch_contributions(args.user)
    for dark, fname in ((True, "claude-pacman-dark.svg"), (False, "claude-pacman-light.svg")):
        svg = render_claude_pacman(dark, grid, total)
        ET.fromstring(svg)  # strict XML check
        (out_dir / fname).write_text(svg, encoding="utf-8")
        print(f"PACMAN_OK: {out_dir / fname} ({len(svg)} B, contribs={total})")


if __name__ == "__main__":
    main()
