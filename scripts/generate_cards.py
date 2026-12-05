import base64
import html
import json
import os
import re
import ssl
import urllib.request
from datetime import datetime, timedelta, timezone

ssl._create_default_https_context = ssl._create_unverified_context

USERNAME = "fhaa616"
LOCATION = "Indonesia, Balikpapan"
ASSETS_DIR = "assets"
MONO_FONT = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

SKY_BLUE = "#38BDF8"
ICE_BLUE = "#7DD3FC"
SOFT_BLUE = "#60A5FA"
HOSHINO_PINK = "#F472B6"
CLOUD_WHITE = "#F8FAFC"

LANG_COLORS = {
    "Python": "#0284C7",
    "JavaScript": "#38BDF8",
    "TypeScript": "#2563EB",
    "HTML": "#F472B6",
    "CSS": "#60A5FA",
    "PHP": "#818CF8",
    "Svelte": "#FB7185",
    "Vue": "#2DD4BF",
    "Shell": "#7DD3FC",
    "Dart": "#0EA5E9",
}

TECH_ROWS = [
    (
        "FRONTEND",
        [
            ("React", SKY_BLUE),
            ("Svelte", HOSHINO_PINK),
            ("Tailwind CSS", ICE_BLUE),
            ("TypeScript", SOFT_BLUE),
            ("Vite", SKY_BLUE),
        ],
    ),
    (
        "BACKEND & DB",
        [
            ("Node.js", SKY_BLUE),
            ("Express", ICE_BLUE),
            ("PostgreSQL", SOFT_BLUE),
            ("Prisma", HOSHINO_PINK),
            ("Supabase", SKY_BLUE),
        ],
    ),
    (
        "WORKFLOW",
        [
            ("Git", HOSHINO_PINK),
            ("GitHub Actions", SKY_BLUE),
            ("Vercel", ICE_BLUE),
            ("VS Code", SOFT_BLUE),
            ("Linux", SKY_BLUE),
        ],
    ),
]


def fetch_json(url):
    headers = {"User-Agent": "Mozilla/5.0 (PixelStudioBot)"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")


def fetch_avatar_base64(avatar_url):
    try:
        req = urllib.request.Request(avatar_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read()
            return "data:image/png;base64," + base64.b64encode(raw).decode("ascii")
    except Exception:
        return ""


def get_profile_and_languages():
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100")

    total_stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
    lang_bytes = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        langs_url = repo.get("languages_url")
        if langs_url:
            try:
                data = fetch_json(langs_url)
                for lang, b in data.items():
                    lang_bytes[lang] = lang_bytes.get(lang, 0) + b
            except Exception:
                lang = repo.get("language")
                if lang:
                    lang_bytes[lang] = lang_bytes.get(lang, 0) + 1000

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)[:8]
    languages = [
        {
            "name": name,
            "pct": round((val / total_bytes) * 100, 1),
            "color": LANG_COLORS.get(name, SKY_BLUE),
        }
        for name, val in sorted_langs
    ]

    try:
        pr_res = fetch_json(f"https://api.github.com/search/issues?q=author:{USERNAME}+type:pr")
        total_prs = pr_res.get("total_count", 0)
    except Exception:
        total_prs = 0

    return {
        "name": user.get("name") or "Awang Alfha Fairuz Amien",
        "bio": user.get("bio") or "Niat ga niat tergantung rasa malas.",
        "followers": user.get("followers", 0),
        "public_repos": user.get("public_repos", 0),
        "stars": total_stars,
        "prs": total_prs,
        "avatar_b64": fetch_avatar_base64(user.get("avatar_url", "")),
        "languages": languages,
    }


def get_contributions():
    days = []
    try:
        data = fetch_json(f"https://github-contributions-api.jogruber.de/v4/{USERNAME}?y=last")
        days = data.get("contributions", [])
    except Exception:
        html_page = fetch_text(f"https://github.com/users/{USERNAME}/contributions")
        matches = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html_page)
        days = [{"date": d, "count": int(lvl), "level": int(lvl)} for d, lvl in sorted(matches)]

    wita_today = (datetime.now(timezone.utc) + timedelta(hours=8)).strftime("%Y-%m-%d")
    days = [d for d in days if d.get("date", "") <= wita_today]

    total_year = sum(d.get("count", 0) for d in days)
    best_streak = 0
    temp = 0
    for d in days:
        active = d.get("count", 0) > 0 or d.get("level", 0) > 0
        if active:
            temp += 1
            if temp > best_streak:
                best_streak = temp
        else:
            temp = 0

    curr_streak = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx].get("count", 0) == 0 and days[idx].get("level", 0) == 0:
        idx -= 1
    while idx >= 0:
        if days[idx].get("count", 0) > 0 or days[idx].get("level", 0) > 0:
            curr_streak += 1
            idx -= 1
        else:
            break

    return {
        "days": days[-371:],
        "total_year": total_year,
        "curr_streak": curr_streak,
        "best_streak": best_streak,
    }


def build_about_svg(info):
    name = html.escape(info["name"])
    bio = html.escape(info["bio"])
    meta = html.escape(
        f"{LOCATION}  ·  {info['followers']} followers  ·  {info['public_repos']} repositories  ·  ★ {info['stars']} stars"
    )
    avatar_tag = (
        f'<image x="708" y="25" width="104" height="104" href="{info["avatar_b64"]}" clip-path="url(#avatarClip)" preserveAspectRatio="xMidYMid slice"/>'
        if info["avatar_b64"]
        else '<rect x="708" y="25" width="104" height="104" rx="10" fill="#131E33"/>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="156" viewBox="0 0 840 156">
  <defs>
    <clipPath id="avatarClip">
      <rect x="708" y="25" width="104" height="104" rx="10"/>
    </clipPath>
  </defs>
  <rect x="1" y="1" width="838" height="154" rx="10" fill="#0D1526" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="28" y="34" font-family="{MONO_FONT}" font-size="13" font-weight="bold" fill="{SKY_BLUE}">&gt; ABOUT</text>
  <text x="28" y="68" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="23" font-weight="700" fill="{CLOUD_WHITE}">{name}</text>
  <text x="28" y="95" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="14" fill="#CBD5E1">{bio}</text>
  <text x="28" y="130" font-family="{MONO_FONT}" font-size="12" fill="#94A3B8">{meta}</text>
  <rect x="705" y="22" width="110" height="110" rx="12" fill="#131E33" stroke="{SKY_BLUE}" stroke-width="2"/>
  <rect x="707" y="24" width="106" height="106" rx="10" fill="none" stroke="{HOSHINO_PINK}" stroke-width="1" opacity="0.7"/>
  {avatar_tag}
</svg>"""


def build_stats_svg(info, contrib):
    items = [
        (str(contrib["total_year"]), "CONTRIBUTIONS"),
        (str(info["prs"]), "PULL REQS"),
        (str(info["stars"]), "STARS"),
        (f"{contrib['best_streak']}D", "BEST STREAK"),
    ]
    cols = []
    positions = [40, 265, 475, 665]
    for (val, label), x in zip(items, positions):
        cols.append(
            f'<text x="{x}" y="42" font-family="{MONO_FONT}" font-size="25" font-weight="bold" fill="{CLOUD_WHITE}">{html.escape(val)}</text>'
            f'<text x="{x}" y="64" font-family="{MONO_FONT}" font-size="11" letter-spacing="1.5" fill="{ICE_BLUE}">{label}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="84" viewBox="0 0 840 84">
  <rect x="1" y="1" width="838" height="82" rx="10" fill="#0D1526" stroke="#1E3A5F" stroke-width="1.5"/>
  {''.join(cols)}
</svg>"""


def build_languages_svg(languages):
    bar_x = 28
    bar_w = 784
    cur_x = bar_x
    segments = []
    for lang in languages:
        w = max(4, (lang["pct"] / 100.0) * bar_w)
        segments.append(f'<rect x="{cur_x:.1f}" y="52" width="{w:.1f}" height="12" fill="{lang["color"]}"/>')
        cur_x += w

    legend = []
    for idx, lang in enumerate(languages):
        col = idx % 4
        row = idx // 4
        lx = 28 + col * 198
        ly = 92 + row * 28
        name = html.escape(lang["name"])
        legend.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{lang["color"]}"/>'
            f'<text x="{lx + 18}" y="{ly}" font-family="{MONO_FONT}" font-size="12.5" fill="#E2E8F0">{name} <tspan fill="#94A3B8">{lang["pct"]}%</tspan></text>'
        )

    rows_count = max(1, (len(languages) + 3) // 4)
    svg_h = 84 + rows_count * 28

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{svg_h}" viewBox="0 0 840 {svg_h}">
  <defs>
    <clipPath id="langBar">
      <rect x="{bar_x}" y="52" width="{bar_w}" height="12" rx="6"/>
    </clipPath>
  </defs>
  <rect x="1" y="1" width="838" height="{svg_h - 2}" rx="10" fill="#0D1526" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="28" y="34" font-family="{MONO_FONT}" font-size="13" font-weight="bold" fill="{SKY_BLUE}">&gt; LANGUAGES</text>
  <rect x="{bar_x}" y="52" width="{bar_w}" height="12" rx="6" fill="#131E33"/>
  <g clip-path="url(#langBar)">{''.join(segments)}</g>
  {''.join(legend)}
</svg>"""


def build_stack_svg():
    items_svg = []
    for r_idx, (category, pills) in enumerate(TECH_ROWS):
        y = 66 + r_idx * 38
        items_svg.append(
            f'<text x="28" y="{y}" font-family="{MONO_FONT}" font-size="11" font-weight="bold" letter-spacing="1" fill="#94A3B8">{html.escape(category)}</text>'
        )
        cx = 152
        for label, accent in pills:
            pw = round(len(label) * 7.6 + 30)
            items_svg.append(
                f'<rect x="{cx}" y="{y - 15}" width="{pw}" height="22" rx="6" fill="#131E33" stroke="{accent}" stroke-width="1"/>'
                f'<circle cx="{cx + 12}" cy="{y - 4}" r="3.5" fill="{accent}"/>'
                f'<text x="{cx + 22}" y="{y}" font-family="{MONO_FONT}" font-size="11.5" fill="#E2E8F0">{html.escape(label)}</text>'
            )
            cx += pw + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="172" viewBox="0 0 840 172">
  <rect x="1" y="1" width="838" height="170" rx="10" fill="#0D1526" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="28" y="34" font-family="{MONO_FONT}" font-size="13" font-weight="bold" fill="{SKY_BLUE}">&gt; TECH STACK &amp; TOOLS</text>
  {''.join(items_svg)}
</svg>"""


def build_activity_svg(contrib):
    level_colors = {
        0: "#131E33",
        1: "#0C4A6E",
        2: "#0284C7",
        3: SKY_BLUE,
        4: ICE_BLUE,
    }
    days = contrib["days"]
    squares = []
    for i, d in enumerate(days):
        col = i // 7
        row = i % 7
        x = 28 + col * 11.5
        y = 50 + row * 11.5
        color = level_colors.get(d.get("level", 0), "#131E33")
        squares.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="9" height="9" rx="2" fill="{color}"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="176" viewBox="0 0 840 176">
  <rect x="1" y="1" width="838" height="174" rx="10" fill="#0D1526" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="28" y="32" font-family="{MONO_FONT}" font-size="13" font-weight="bold" fill="{SKY_BLUE}">&gt; ACTIVITY</text>
  {''.join(squares)}
  <text x="665" y="60" font-family="{MONO_FONT}" font-size="10.5" fill="#94A3B8">CURRENT STREAK</text>
  <text x="665" y="78" font-family="{MONO_FONT}" font-size="16" font-weight="bold" fill="{CLOUD_WHITE}">{contrib['curr_streak']} days</text>
  <text x="665" y="102" font-family="{MONO_FONT}" font-size="10.5" fill="#94A3B8">BEST STREAK</text>
  <text x="665" y="120" font-family="{MONO_FONT}" font-size="16" font-weight="bold" fill="{CLOUD_WHITE}">{contrib['best_streak']} days</text>
  <text x="665" y="144" font-family="{MONO_FONT}" font-size="10.5" fill="#94A3B8">TOTAL YEAR</text>
  <text x="665" y="162" font-family="{MONO_FONT}" font-size="16" font-weight="bold" fill="{ICE_BLUE}">{contrib['total_year']}</text>
</svg>"""


def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    info = get_profile_and_languages()
    contrib = get_contributions()

    files = {
        "about.svg": build_about_svg(info),
        "stats.svg": build_stats_svg(info, contrib),
        "languages.svg": build_languages_svg(info["languages"]),
        "stack.svg": build_stack_svg(),
        "activity.svg": build_activity_svg(contrib),
    }
    for filename, content in files.items():
        with open(os.path.join(ASSETS_DIR, filename), "w", encoding="utf-8") as f:
            f.write(content)
    print("Berhasil generate 5 kartu SVG di assets/")


if __name__ == "__main__":
    main()