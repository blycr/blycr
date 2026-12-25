#!/usr/bin/env python3
"""Generate theme-adaptive GitHub profile telemetry SVGs."""

from __future__ import annotations

import argparse
import html
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any

GRAPHQL_ENDPOINT = "https://api.github.com/graphql"

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    createdAt
    allPublicRepos: repositories(ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
    }
    repositories(
      first: 100
      after: $cursor
      ownerAffiliations: OWNER
      privacy: PUBLIC
    ) {
      totalCount
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        isFork
        stargazerCount
        languages(first: 10, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            contributionLevel
            date
          }
        }
      }
    }
  }
}
"""

MONTH_ABBR = ("", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "border": "#30363d",
        "divider": "#21262d",
        "text_primary": "#f0f6fc",
        "text_secondary": "#c9d1d9",
        "text_muted": "#8b949e",
        "accent": "#58a6ff",
        "accent_alt": "#3fb950",
        "accent_gold": "#e3b341",
        "accent_purple": "#d2a8ff",
        "other_lang": "#6e7681",
        "heatmap": {
            "NONE": "#0e1319",
            "FIRST_QUARTILE": "#0e4429",
            "SECOND_QUARTILE": "#006d32",
            "THIRD_QUARTILE": "#26a641",
            "FOURTH_QUARTILE": "#39d353",
        },
        "heatmap_stroke": "#262c36",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#d8dee4",
        "text_primary": "#1f2328",
        "text_secondary": "#24292f",
        "text_muted": "#57606a",
        "accent": "#0969da",
        "accent_alt": "#1a7f37",
        "accent_gold": "#9a6700",
        "accent_purple": "#8250df",
        "other_lang": "#8c959f",
        "heatmap": {
            "NONE": "#ebedf0",
            "FIRST_QUARTILE": "#9be9a8",
            "SECOND_QUARTILE": "#40c463",
            "THIRD_QUARTILE": "#30a14e",
            "FOURTH_QUARTILE": "#216e39",
        },
        "heatmap_stroke": "#e1e4e8",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def graphql_request(query: str, variables: dict[str, Any], token: str) -> dict[str, Any]:
    """Execute a GitHub GraphQL request and return the parsed data payload."""
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_ENDPOINT,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "blycr-profile-stats",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API HTTP {exc.code}: {detail}") from exc

    if body.get("errors"):
        raise RuntimeError(f"GitHub GraphQL errors: {body['errors']}")
    return body["data"]


def compute_activity_metrics(weeks: list[dict[str, Any]]) -> dict[str, int]:
    """Compute active days, streaks, and peak single-day count from contribution weeks."""
    days = [day for week in weeks for day in week.get("contributionDays", [])]
    active_days = 0
    longest_streak = 0
    run = 0
    peak_day = 0

    for day in days:
        count = int(day.get("contributionCount", 0))
        if count > peak_day:
            peak_day = count
        if count > 0:
            active_days += 1
            run += 1
            if run > longest_streak:
                longest_streak = run
        else:
            run = 0

    # Allow current day to still be 0 without breaking an active streak from yesterday.
    current_streak = 0
    idx = len(days) - 1
    if idx >= 0 and int(days[idx].get("contributionCount", 0)) == 0:
        idx -= 1
    while idx >= 0 and int(days[idx].get("contributionCount", 0)) > 0:
        current_streak += 1
        idx -= 1

    return {
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "peak_day": peak_day,
    }


def fetch_profile_stats(login: str, token: str) -> dict[str, Any]:
    """Fetch and aggregate GitHub metrics for the given user."""
    cursor: str | None = None
    repos: list[dict[str, Any]] = []
    user_data: dict[str, Any] | None = None

    while True:
        data = graphql_request(QUERY, {"login": login, "cursor": cursor}, token)
        user = data.get("user")
        if not user:
            raise RuntimeError(f"GitHub user '{login}' not found")
        user_data = user
        repo_conn = user["repositories"]
        repos.extend(repo_conn["nodes"])
        page_info = repo_conn["pageInfo"]
        if not page_info["hasNextPage"]:
            break
        cursor = page_info["endCursor"]

    assert user_data is not None
    contrib = user_data["contributionsCollection"]
    calendar = contrib["contributionCalendar"]
    weeks = calendar["weeks"][-52:]

    lang_totals: dict[str, dict[str, Any]] = {}
    orig_repos = 0
    orig_stars = 0
    all_stars = 0
    starred_orig = 0

    for repo in repos:
        stars = int(repo["stargazerCount"])
        all_stars += stars
        if repo.get("isFork"):
            continue
        orig_repos += 1
        orig_stars += stars
        if stars > 0:
            starred_orig += 1
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            color = edge["node"]["color"] or "#8b949e"
            entry = lang_totals.setdefault(name, {"size": 0, "color": color})
            entry["size"] += edge["size"]

    total_bytes = sum(v["size"] for v in lang_totals.values())
    sorted_langs = sorted(
        ((name, info["size"], info["color"]) for name, info in lang_totals.items()),
        key=lambda item: -item[1],
    )

    # Show up to 11 named languages + Other = 12 slots (clean 3x4 legend grid).
    top_langs: list[dict[str, Any]] = []
    if total_bytes > 0:
        max_named = 12 if len(sorted_langs) <= 12 else 11
        for name, size, color in sorted_langs[:max_named]:
            top_langs.append({"name": name, "pct": size / total_bytes * 100.0, "color": color})
        remainder = sum(size for _, size, _ in sorted_langs[max_named:])
        if remainder > 0:
            top_langs.append({"name": "Other", "pct": remainder / total_bytes * 100.0, "color": None})

    activity = compute_activity_metrics(weeks)
    span_start = weeks[0]["contributionDays"][0]["date"][:7] if weeks and weeks[0]["contributionDays"] else ""
    span_end = weeks[-1]["contributionDays"][-1]["date"][:7] if weeks and weeks[-1]["contributionDays"] else ""

    return {
        "login": login,
        "all_public_repos": int(user_data["allPublicRepos"]["totalCount"]),
        "original_repos": orig_repos,
        "orig_stars": orig_stars,
        "all_stars": all_stars,
        "starred_orig": starred_orig,
        "total_contributions": int(calendar["totalContributions"]),
        "total_commits": int(contrib["totalCommitContributions"]),
        "total_prs": int(contrib["totalPullRequestContributions"]),
        "total_issues": int(contrib["totalIssueContributions"]),
        "languages": top_langs,
        "weeks": weeks,
        "activity": activity,
        "span": f"{span_start} → {span_end}" if span_start and span_end else "52W",
    }


def render_kpi_cards(stats: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render the 2x2 KPI metric cards on the top-left (x=24..416, y=62..206)."""
    act = stats["activity"]
    kpis = [
        (
            "Contributions (1Y)",
            f"{stats['total_contributions']:,}",
            f"{act['active_days']} active days · peak {act['peak_day']}/d",
            theme["accent"],
        ),
        (
            "Commits (1Y)",
            f"{stats['total_commits']:,}",
            f"{stats['total_prs']:,} PRs · {stats['total_issues']:,} issues",
            theme["accent_alt"],
        ),
        (
            "Original Repos",
            f"{stats['original_repos']:,}",
            f"{stats['all_public_repos']:,} public incl. forks",
            theme["accent_purple"],
        ),
        (
            "Original Stars",
            f"{stats['orig_stars']:,}",
            f"{stats['starred_orig']:,} starred · {stats['all_stars']:,} all public",
            theme["accent_gold"],
        ),
    ]
    parts: list[str] = []
    for idx, (label, value, sub, accent_color) in enumerate(kpis):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 202
        y = 62 + row * 78
        parts.append(
            f'<g transform="translate({x},{y})">'
            f'<rect width="190" height="66" rx="8" fill="{theme["panel"]}" stroke="{theme["divider"]}" stroke-width="1"/>'
            f'<rect x="0" y="13" width="3" height="40" rx="1.5" fill="{accent_color}"/>'
            f'<text x="15" y="21" fill="{theme["text_muted"]}" font-size="10.5" font-weight="500">{html.escape(label)}</text>'
            f'<text x="15" y="43" fill="{theme["text_primary"]}" font-size="20" font-weight="700" class="mono">{html.escape(value)}</text>'
            f'<text x="15" y="57" fill="{theme["text_muted"]}" font-size="9.5">{html.escape(sub)}</text>'
            f"</g>"
        )
    return "\n  ".join(parts)


def render_language_panel(stats: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render the language distribution panel on the top-right (x=434..826, y=62..206)."""
    langs = stats["languages"]
    bar_width = 356.0
    gap = 1.6 if len(langs) > 1 else 0.0
    segments: list[str] = []
    cursor_x = 0.0
    for idx, item in enumerate(langs):
        color = item["color"] or theme["other_lang"]
        raw_w = bar_width * (item["pct"] / 100.0)
        seg_w = (bar_width - cursor_x) if idx == len(langs) - 1 else max(2.2, raw_w)
        draw_w = seg_w if idx == len(langs) - 1 else max(1.2, seg_w - gap)
        segments.append(f'<rect x="{cursor_x:.2f}" y="0" width="{draw_w:.2f}" height="9.5" fill="{color}"/>')
        cursor_x += seg_w

    legend_items: list[str] = []
    col_step = 124
    pct_offset = 108
    for idx, item in enumerate(langs):
        col = idx % 3
        row = idx // 3
        lx = 18 + col * col_step
        ly = 68 + row * 19
        color = item["color"] or theme["other_lang"]
        name = str(item["name"])
        pct_text = f"{item['pct']:.1f}%"
        legend_items.append(
            f'<circle cx="{lx + 3}" cy="{ly - 3.5}" r="3.6" fill="{color}"/>'
            f'<text x="{lx + 12}" y="{ly}" fill="{theme["text_secondary"]}" font-size="10.2" font-weight="500">{html.escape(name)}</text>'
            f'<text x="{lx + pct_offset}" y="{ly}" text-anchor="end" fill="{theme["text_muted"]}" font-size="9.6" class="mono">{pct_text}</text>'
        )

    return f"""<g transform="translate(434,62)">
    <rect width="392" height="144" rx="8" fill="{theme['panel']}" stroke="{theme['divider']}" stroke-width="1"/>
    <text x="18" y="23" fill="{theme['text_primary']}" font-size="11" font-weight="600">Languages</text>
    <text x="374" y="23" text-anchor="end" fill="{theme['text_muted']}" font-size="10">original public repos</text>
    <defs>
      <clipPath id="lang-bar-clip">
        <rect x="0" y="0" width="356" height="9.5" rx="4.75"/>
      </clipPath>
    </defs>
    <g transform="translate(18,35)" clip-path="url(#lang-bar-clip)">
      {''.join(segments)}
    </g>
    {''.join(legend_items)}
  </g>"""


def render_month_labels(weeks: list[dict[str, Any]], grid_x: float, pitch: float, y: float, theme: dict[str, Any]) -> str:
    """Render month labels aligned to the start of each calendar month."""
    labels: list[str] = []
    last_month: int | None = None
    last_col = -99

    for w_idx, week in enumerate(weeks):
        days = week.get("contributionDays", [])
        if not days:
            continue
        # Anchor each week to its end day (Saturday) so partial boundary weeks label the incoming month.
        dt = datetime.strptime(days[-1]["date"], "%Y-%m-%d")
        if dt.month != last_month:
            if w_idx - last_col >= 3 and w_idx <= len(weeks) - 2:
                lx = grid_x + w_idx * pitch
                labels.append(
                    f'<text x="{lx:.1f}" y="{y:.1f}" fill="{theme["text_muted"]}" font-size="9.5">{MONTH_ABBR[dt.month]}</text>'
                )
                last_col = w_idx
            last_month = dt.month
    return "".join(labels)


def render_heatmap_panel(stats: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render the 52-week contribution heatmap panel (x=24..826, y=220..380)."""
    weeks = stats["weeks"]
    act = stats["activity"]
    grid_x = 42.0
    grid_y = 48.0
    pitch_x = 14.3
    pitch_y = 14.2
    cell = 10.8

    month_svg = render_month_labels(weeks, grid_x, pitch_x, grid_y - 8.0, theme)
    weekday_labels = "".join(
        f'<text x="35" y="{grid_y + row * pitch_y + 8.5:.1f}" text-anchor="end" fill="{theme["text_muted"]}" font-size="9.2">{label}</text>'
        for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri"))
    )

    week_groups: list[str] = []
    for w_idx, week in enumerate(weeks):
        x = grid_x + w_idx * pitch_x
        rects: list[str] = []
        for d_idx, day in enumerate(week.get("contributionDays", [])):
            y = d_idx * pitch_y
            level = day.get("contributionLevel", "NONE")
            fill = theme["heatmap"].get(level, theme["heatmap"]["NONE"])
            stroke_attr = f' stroke="{theme["heatmap_stroke"]}" stroke-width="0.6"' if level == "NONE" else ""
            rects.append(
                f'<rect y="{y:.1f}" width="{cell}" height="{cell}" rx="2.3" fill="{fill}"{stroke_attr}/>'
            )
        week_groups.append(f'<g transform="translate({x:.1f},{grid_y:.1f})">{"".join(rects)}</g>')

    legend_levels = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")
    legend_rects = []
    for idx, level in enumerate(legend_levels):
        lx = 682 + idx * 14
        fill = theme["heatmap"][level]
        stroke_attr = f' stroke="{theme["heatmap_stroke"]}" stroke-width="0.6"' if level == "NONE" else ""
        legend_rects.append(f'<rect x="{lx}" y="12.5" width="10" height="10" rx="2" fill="{fill}"{stroke_attr}/>')

    streak_summary = (
        f"longest streak {act['longest_streak']}d · current {act['current_streak']}d"
    )

    return f"""<g transform="translate(24,220)">
    <rect width="802" height="160" rx="8" fill="{theme['panel']}" stroke="{theme['divider']}" stroke-width="1"/>
    <text x="18" y="22" fill="{theme['text_primary']}" font-size="11" font-weight="600">52-Week Contribution Activity</text>
    <text x="206" y="22" fill="{theme['text_muted']}" font-size="10" class="mono">{html.escape(streak_summary)}</text>
    <text x="674" y="21" text-anchor="end" fill="{theme['text_muted']}" font-size="10">Less</text>
    {''.join(legend_rects)}
    <text x="756" y="21" fill="{theme['text_muted']}" font-size="10">More</text>
    {month_svg}
    {weekday_labels}
    {''.join(week_groups)}
  </g>"""


def render_svg(stats: dict[str, Any], theme_name: str) -> str:
    """Render a complete themed stats dashboard SVG."""
    theme = THEMES[theme_name]
    kpis_svg = render_kpi_cards(stats, theme)
    langs_svg = render_language_panel(stats, theme)
    heatmap_svg = render_heatmap_panel(stats, theme)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="850" height="412" viewBox="0 0 850 412" role="img" aria-label="GitHub Stats for {html.escape(stats['login'])}">
  <defs>
    <style>
      text {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
    <linearGradient id="top-accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{theme['accent']}"/>
      <stop offset="100%" stop-color="{theme['accent_alt']}"/>
    </linearGradient>
    <clipPath id="outer-clip">
      <rect x="0.5" y="0.5" width="849" height="411" rx="14"/>
    </clipPath>
  </defs>
  <g clip-path="url(#outer-clip)">
    <rect width="850" height="412" fill="{theme['bg']}"/>
    <rect x="0" y="0" width="850" height="2.5" fill="url(#top-accent)" opacity="0.85"/>
    <circle cx="29" cy="26.5" r="3.5" fill="{theme['accent_alt']}"/>
    <text x="40" y="31" fill="{theme['text_primary']}" font-size="14" font-weight="600">GitHub Engineering Telemetry</text>
    <text x="826" y="31" text-anchor="end" fill="{theme['text_muted']}" font-size="11" class="mono">@{html.escape(stats['login'])} · {html.escape(stats['span'])}</text>
    <line x1="24" y1="47" x2="826" y2="47" stroke="{theme['divider']}" stroke-width="1"/>
    {kpis_svg}
    {langs_svg}
    {heatmap_svg}
    <text x="26" y="399" fill="{theme['text_muted']}" font-size="9.5">Auto-updated daily via GitHub Actions</text>
    <text x="824" y="399" text-anchor="end" fill="{theme['text_muted']}" font-size="9.5">Public activity &amp; owned non-fork repositories</text>
  </g>
  <rect x="0.5" y="0.5" width="849" height="411" rx="14" fill="none" stroke="{theme['border']}" stroke-width="1"/>
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate GitHub profile stats SVGs.")
    parser.add_argument("--username", default=os.environ.get("GITHUB_USERNAME", "blycr"))
    parser.add_argument("--output-dir", default="assets")
    parser.add_argument("--from-json", help="Render SVGs from a previously dumped stats JSON file.")
    parser.add_argument("--dump-json", help="Write fetched stats JSON to the specified path.")
    args = parser.parse_args()

    if args.from_json:
        stats = json.loads(Path(args.from_json).read_text(encoding="utf-8"))
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not token:
            print("Error: GITHUB_TOKEN or GH_TOKEN environment variable is required.", file=sys.stderr)
            return 1
        stats = fetch_profile_stats(args.username, token)
        if args.dump_json:
            Path(args.dump_json).write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for theme_name in ("dark", "light"):
        svg_path = out_dir / f"stats-{theme_name}.svg"
        svg_path.write_text(render_svg(stats, theme_name), encoding="utf-8")
        print(f"Wrote {svg_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
