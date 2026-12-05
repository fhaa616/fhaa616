"""Pixel Studio generator untuk profil GitHub fhaa616 (Takanashi Hoshino Edition).

Menulis assets/header.svg (840x360) hanya dengan library standar Python.
"""
import json
import math
import os
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = "fhaa616"
FULL_NAME = "AWANG ALFHA FAIRUZ AMIEN"
WITA = timezone(timedelta(hours=8))  # UTC+8 (Balikpapan / Kalimantan Timur)
WIDTH, HEIGHT = 840, 360
OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "header.svg"
USER_AGENT = "fhaa616-pixel-studio"

# Palet Takanashi Hoshino & Abydos (Sky Blue, Ice Blue, Deep Navy, Soft Pink)
SKY_BLUE = "#38BDF8"
ICE_BLUE = "#7DD3FC"
DEEP_BLUE = "#0284C7"
HOSHINO_PINK = "#F472B6"
CLOUD_WHITE = "#F8FAFC"

MONO_FONT = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

DEFS = []  # potongan <defs> yang dikumpulkan oleh tiap layer


def rect(x, y, w, h, fill, extra=""):
    """Satu blok pixel persegi panjang."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'


def add_def(markup):
    DEFS.append(markup)


def draw_background():
    """Dinding Abydos navy, lis kayu biru-kelabu, lantai, dan karpet biru-pink Hoshino."""
    add_def(
        '<pattern id="wallpaper" width="32" height="24" patternUnits="userSpaceOnUse">'
        + rect(0, 0, 32, 24, "#0D1526")
        + rect(0, 0, 2, 24, "#121D33")
        + rect(16, 0, 1, 24, "#101A2E")
        + "</pattern>"
    )
    add_def(
        '<pattern id="planks" width="84" height="24" patternUnits="userSpaceOnUse">'
        + rect(0, 0, 84, 24, "#1E293B")
        + rect(0, 0, 84, 2, "#0F172A")
        + rect(0, 12, 84, 2, "#0F172A")
        + rect(0, 0, 2, 12, "#0F172A")
        + rect(42, 12, 2, 12, "#0F172A")
        + rect(10, 5, 18, 2, "#283548")
        + rect(52, 17, 18, 2, "#283548")
        + "</pattern>"
    )
    return "\n".join(
        [
            rect(0, 0, WIDTH, 264, "url(#wallpaper)"),
            rect(0, 262, WIDTH, 14, "#1E3A5F"),  # lis dinding biru Abydos
            rect(0, 262, WIDTH, 3, SKY_BLUE),
            rect(0, 276, WIDTH, 84, "url(#planks)"),
            # Karpet tenun biru laut dengan aksen garis pink Hoshino
            rect(236, 312, 368, 36, "#102A4C"),
            rect(236, 312, 368, 3, SKY_BLUE),
            rect(236, 345, 368, 3, SKY_BLUE),
            rect(236, 312, 3, 36, SKY_BLUE),
            rect(601, 312, 3, 36, SKY_BLUE),
            rect(248, 320, 344, 2, HOSHINO_PINK, ' opacity=".75"'),
            rect(248, 338, 344, 2, ICE_BLUE, ' opacity=".65"'),
        ]
    )


def draw_desk():
    """Meja kerja kayu birch/oak terang ala ruang klub Abydos."""
    return "\n".join(
        [
            rect(204, 326, 432, 10, "#000000", ' opacity=".35"'),  # bayangan lantai
            rect(210, 246, 12, 84, "#4A372B"),  # kaki kiri
            rect(618, 246, 12, 84, "#4A372B"),  # kaki kanan
            rect(498, 246, 114, 66, "#594234"),  # unit laci
            rect(504, 252, 102, 24, "#6E5241"),
            rect(504, 282, 102, 24, "#6E5241"),
            rect(540, 261, 24, 6, ICE_BLUE),  # gagang laci biru es
            rect(540, 291, 24, 6, ICE_BLUE),
            rect(204, 234, 432, 12, "#4A372B"),  # apron
            rect(198, 222, 444, 12, "#6E5241"),  # permukaan meja
            rect(198, 222, 444, 3, "#8C6B56"),
            rect(198, 231, 444, 3, "#382920"),
        ]
    )


FONT_5X7 = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#...#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
}


def pixel_text_width(text, size):
    """Hitung total lebar pixel teks 5x7 agar bisa diposisikan tepat di tengah."""
    total_cols = 0
    for index, word in enumerate(text.split(" ")):
        if index > 0:
            total_cols += 3
        total_cols += len(word) * 6 - 1
    return total_cols * size


def pixel_text_paths(text, x, y, size, palette):
    """Ubah teks jadi path pixel 5x7; tiap kata dapat warna bergantian."""
    paths = {}
    cursor = x
    for index, word in enumerate(text.split(" ")):
        color = palette[index % len(palette)]
        data = paths.setdefault(color, [])
        for char in word:
            glyph = FONT_5X7.get(char)
            if not glyph:
                cursor += 4 * size
                continue
            for row, line in enumerate(glyph):
                col = 0
                while col < 5:
                    if line[col] != "#":
                        col += 1
                        continue
                    start = col
                    while col < 5 and line[col] == "#":
                        col += 1
                    width = (col - start) * size
                    data.append(
                        f"M{cursor + start * size} {y + row * size}h{width}v{size}h-{width}z"
                    )
            cursor += 6 * size
        cursor += 3 * size
    return {color: "".join(data) for color, data in paths.items()}


def draw_sign():
    """Papan nama biru langit & putih dengan aksen garis pink Hoshino."""
    add_def(
        '<filter id="skyhalo" x="-10%" y="-60%" width="120%" height="220%">'
        '<feGaussianBlur stdDeviation="2.4"/></filter>'
    )
    text_w = pixel_text_width(FULL_NAME, 3)
    text_x = (WIDTH - text_w) // 2
    box_w = text_w + 48
    box_x = (WIDTH - box_w) // 2

    paths = pixel_text_paths(FULL_NAME, text_x, 26, 3, [CLOUD_WHITE, ICE_BLUE])
    crisp = "".join(f'<path d="{d}" fill="{c}"/>' for c, d in paths.items())
    return "\n".join(
        [
            rect(box_x + 36, 0, 4, 12, "#1E3A5F"),
            rect(box_x + box_w - 40, 0, 4, 12, "#1E3A5F"),
            rect(box_x, 12, box_w, 48, "#08101E"),  # latar papan midnight blue
            rect(box_x, 12, box_w, 3, SKY_BLUE),  # bingkai biru langit
            rect(box_x, 57, box_w, 3, SKY_BLUE),
            rect(box_x, 12, 3, 48, SKY_BLUE),
            rect(box_x + box_w - 3, 12, 3, 48, SKY_BLUE),
            rect(box_x + 6, 17, box_w - 12, 1, HOSHINO_PINK, ' opacity=".7"'),
            rect(box_x + 6, 54, box_w - 12, 1, HOSHINO_PINK, ' opacity=".7"'),
            "<g>",
            f'<g filter="url(#skyhalo)" opacity=".5">{crisp}</g>',
            crisp,
            '<animate attributeName="opacity" values="1;1;0.92;1;1;0.95;1" '
            'dur="6s" repeatCount="indefinite"/>',
            "</g>",
        ]
    )


def steam(x, begin):
    return (
        f'<rect x="{x}" y="198" width="3" height="3" fill="{CLOUD_WHITE}" opacity="0">'
        f'<animate attributeName="y" values="198;184" dur="2.4s" begin="{begin}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.6;0" dur="2.4s" begin="{begin}s" repeatCount="indefinite"/>'
        "</rect>"
    )


def draw_decor():
    """Lampu meja biru-putih, mug kopi, dan tanaman hias di pot biru keramik."""
    add_def(
        '<linearGradient id="lampglow" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#BAE6FD" stop-opacity=".42"/>'
        '<stop offset="1" stop-color="#BAE6FD" stop-opacity=".03"/>'
        "</linearGradient>"
    )
    light = (
        '<polygon points="204,168 252,168 276,222 180,222" fill="url(#lampglow)">'
        '<animate attributeName="opacity" values="1;0.88;1" dur="4s" repeatCount="indefinite"/>'
        "</polygon>"
    )
    lamp = [
        rect(210, 214, 36, 8, "#1E293B"),
        rect(216, 210, 24, 4, "#334155"),
        rect(225, 168, 6, 44, "#94A3B8"),
        rect(216, 150, 24, 6, ICE_BLUE),
        rect(210, 156, 36, 6, SKY_BLUE),
        rect(204, 162, 48, 6, DEEP_BLUE),
        rect(216, 168, 24, 3, "#E0F2FE"),  # bohlam cahaya sejuk
    ]
    mug = [
        rect(492, 204, 18, 18, CLOUD_WHITE),
        rect(510, 207, 6, 3, CLOUD_WHITE),
        rect(513, 207, 3, 12, CLOUD_WHITE),
        rect(510, 216, 6, 3, CLOUD_WHITE),
        rect(494, 206, 14, 3, "#4A372B"),
        steam(498, 0),
        steam(504, 1.2),
    ]
    leaf, leaf_light = "#0D9488", "#2DD4BF"
    plant = [
        rect(159, 246, 6, 50, leaf),
        rect(153, 240, 18, 6, leaf_light),
        rect(147, 246, 30, 6, leaf),
        rect(129, 258, 30, 6, leaf_light),
        rect(123, 264, 24, 6, leaf),
        rect(165, 252, 30, 6, leaf_light),
        rect(171, 258, 24, 6, leaf),
        rect(135, 276, 24, 6, leaf_light),
        rect(165, 270, 24, 6, leaf_light),
    ]
    sway = (
        '<animateTransform attributeName="transform" type="rotate" '
        'values="-1.5 162 294;1.5 162 294;-1.5 162 294" dur="5s" repeatCount="indefinite"/>'
    )
    pot = [
        rect(138, 294, 48, 8, SKY_BLUE),
        rect(144, 302, 36, 28, DEEP_BLUE),
        rect(144, 324, 36, 6, "#075985"),
    ]
    return "\n".join(
        [light, *lamp, *mug, "<g>", *plant, sway, "</g>", *pot]
    )


WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=-1.2654&longitude=116.8312&current_weather=true"
)
RAIN_CODES = {51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82, 95, 96, 99}
CLOUD_CODES = {2, 3, 45, 48}

SKY = {
    "pagi": {"stops": ("#7DD3FC", "#BAE6FD", "#F0F9FF"), "hill": "#1E3A5F"},
    "siang": {"stops": ("#0284C7", "#38BDF8", "#BAE6FD"), "hill": "#0F766E"},
    "sore": {"stops": ("#1E3A8A", "#60A5FA", "#F9A8D4"), "hill": "#1E293B"},
    "malam": {"stops": ("#050B18", "#0B162C", "#162A4C"), "hill": "#08101E"},
}
WIN_X, WIN_Y, WIN_W, WIN_H = 48, 90, 132, 108  # area kaca jendela


def fetch_json(url, headers=None, timeout=15):
    """GET JSON; kembalikan None kalau gagal supaya script tidak crash."""
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, **(headers or {})}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.load(response)
    except Exception as error:
        print(f"Gagal mengambil {url}: {error}")
        return None


def fetch_weather():
    """Cuaca saat ini dari Open-Meteo (tanpa API key)."""
    current = (fetch_json(WEATHER_URL) or {}).get("current_weather") or {}
    return {
        "code": int(current.get("weathercode", 0)),
        "temp": current.get("temperature"),
    }


def get_phase(now):
    """Pagi 06:00-10:59, siang 11:00-15:59, sore 16:00-18:29, malam 18:30-05:59."""
    minutes = now.hour * 60 + now.minute
    if 6 * 60 <= minutes < 11 * 60:
        return "pagi"
    if 11 * 60 <= minutes < 16 * 60:
        return "siang"
    if 16 * 60 <= minutes < 18 * 60 + 30:
        return "sore"
    return "malam"


def disc_cells(radius):
    """Sel (gx, gy) untuk lingkaran pixel berjari-jari `radius` sel."""
    return {
        (gx, gy)
        for gy in range(-radius, radius + 1)
        for gx in range(-radius, radius + 1)
        if gx * gx + gy * gy <= radius * radius + 1
    }


def cells_to_rects(cells, cx, cy, size, fill):
    """Gambar sel-sel pixel; sel berurutan di satu baris digabung jadi satu rect."""
    rows = {}
    for gx, gy in cells:
        rows.setdefault(gy, []).append(gx)
    out = []
    for gy in sorted(rows):
        xs = sorted(rows[gy])
        start = prev = xs[0]
        for gx in xs[1:] + [None]:
            if gx is not None and gx == prev + 1:
                prev = gx
                continue
            out.append(
                rect(
                    cx + start * size - size // 2,
                    cy + gy * size - size // 2,
                    (prev - start + 1) * size,
                    size,
                    fill,
                )
            )
            start = prev = gx
    return "".join(out)


def twinkle(x, y, size, dur, begin):
    return (
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{CLOUD_WHITE}">'
        f'<animate attributeName="opacity" values="1;0.15;1" dur="{dur}s" '
        f'begin="{begin}s" repeatCount="indefinite"/></rect>'
    )


def cloud(x, y, fill, drift):
    body = (
        rect(x + 18, y - 6, 12, 6, fill)
        + rect(x + 12, y, 24, 6, fill)
        + rect(x + 6, y + 6, 36, 6, fill)
        + rect(x, y + 12, 48, 6, fill)
    )
    return (
        f'<g>{body}<animateTransform attributeName="transform" type="translate" '
        f'values="0 0;{drift} 0;0 0" dur="16s" repeatCount="indefinite"/></g>'
    )


def rain_drops():
    drops = []
    for i in range(16):
        x = WIN_X + 6 + (i * 29) % (WIN_W - 12)
        x -= x % 3
        drops.append(
            f'<rect x="{x}" y="{WIN_Y - 12}" width="3" height="9" fill="{ICE_BLUE}" opacity=".85">'
            f'<animate attributeName="y" from="{WIN_Y - 12}" to="{WIN_Y + WIN_H}" '
            f'dur="0.8s" begin="-{i * 0.11:.2f}s" repeatCount="indefinite"/></rect>'
        )
    return "".join(drops)


def sky_scene(phase, cloudy, raining):
    """Isi langit di balik jendela sesuai fase hari dan cuaca."""
    parts = [rect(WIN_X, WIN_Y, WIN_W, WIN_H, "url(#sky)")]
    if phase == "pagi":
        parts.append(cells_to_rects(disc_cells(3), 84, 186, 6, "#FDE047"))
        parts.append(cells_to_rects(disc_cells(2), 84, 186, 6, "#FEF9C3"))
    elif phase == "sore":
        parts.append(cells_to_rects(disc_cells(3), 150, 174, 6, HOSHINO_PINK))
        parts.append(cells_to_rects(disc_cells(2), 150, 174, 6, "#FBCFE8"))
    elif phase == "malam":
        full = disc_cells(3)
        bite = {(gx + 1, gy - 1) for gx, gy in full}
        parts.append(cells_to_rects(full - bite, 150, 114, 6, "#E0F2FE"))
        if not raining:
            stars = [(60, 99, 3), (78, 123, 3), (96, 102, 6), (120, 120, 3), (66, 150, 3),
                     (132, 96, 3), (108, 138, 3), (90, 165, 3), (162, 150, 3), (150, 171, 6)]
            for i, (sx, sy, size) in enumerate(stars):
                parts.append(twinkle(sx, sy, size, 2 + (i % 3) * 0.7, i * 0.45))

    cloud_color = {"pagi": "#FFFFFF", "siang": "#FFFFFF", "sore": "#FBCFE8", "malam": "#1E3A5F"}[phase]
    if raining:
        cloud_color = "#334155" if phase == "malam" else "#64748B"
    if phase == "siang" or cloudy:
        parts.append(cloud(54, 108, cloud_color, 12))
        parts.append(cloud(120, 132, cloud_color, -12))
        if phase == "siang":
            parts.append(cloud(78, 156, cloud_color, 10))

    heights = [18, 24, 30, 24, 18, 12, 18, 30, 36, 24, 18]
    for i, height in enumerate(heights):
        parts.append(rect(WIN_X + i * 12, WIN_Y + WIN_H - height, 12, height, SKY[phase]["hill"]))
        if phase in ("sore", "malam") and i % 2 == 0:
            parts.append(rect(WIN_X + i * 12 + 3, WIN_Y + WIN_H - height + 6, 3, 3, ICE_BLUE))
    if raining:
        parts.append(rect(WIN_X, WIN_Y, WIN_W, WIN_H, "#08101E", ' opacity=".35"'))
        parts.append(rain_drops())
    return "".join(parts)


def draw_window(ctx):
    """Jendela kelas Abydos dengan langit dinamis (jam WITA + cuaca Open-Meteo)."""
    phase = get_phase(ctx["now"])
    code = ctx["weather"]["code"]
    raining = code in RAIN_CODES
    cloudy = raining or code in CLOUD_CODES
    stops = "".join(
        f'<stop offset="{offset}" stop-color="{color}"/>'
        for offset, color in zip((0, 0.55, 1), SKY[phase]["stops"])
    )
    add_def(f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>')
    add_def(f'<clipPath id="glass">{rect(WIN_X, WIN_Y, WIN_W, WIN_H, "#000")}</clipPath>')
    frame, edge = "#1E3A5F", "#3B82F6"
    return "\n".join(
        [
            f'<g clip-path="url(#glass)">{sky_scene(phase, cloudy, raining)}</g>',
            rect(54, 96, 6, 18, "#FFFFFF", ' opacity=".18"'),
            rect(60, 102, 6, 12, "#FFFFFF", ' opacity=".18"'),
            rect(42, 84, 144, 6, frame),
            rect(42, 198, 144, 6, frame),
            rect(42, 84, 6, 120, frame),
            rect(180, 84, 6, 120, frame),
            rect(111, 90, 6, 108, frame),
            rect(48, 141, 132, 6, frame),
            rect(42, 84, 144, 2, edge),
            rect(36, 204, 156, 8, edge),
            rect(36, 212, 156, 3, "#0F172A"),
        ]
    )


def draw_clock(ctx):
    """Jam dinding biru-putih Abydos dengan jarum detik pink Hoshino."""
    now = ctx["now"]
    cx, cy = 600, 98
    start_hour = ((now.hour % 12) + now.minute / 60) * 30
    start_minute = (now.minute + now.second / 60) * 6
    start_second = now.second * 6

    def hand(length, width, color, start, seconds):
        return (
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - length}" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="square">'
            f'<animateTransform attributeName="transform" type="rotate" '
            f'from="{start:.1f} {cx} {cy}" to="{start + 360:.1f} {cx} {cy}" '
            f'dur="{seconds}s" repeatCount="indefinite"/></line>'
        )

    ticks = []
    for k in range(12):
        angle = math.radians(k * 30)
        size = 4 if k % 3 == 0 else 2
        tx = round(cx + 14 * math.sin(angle)) - size // 2
        ty = round(cy - 14 * math.cos(angle)) - size // 2
        ticks.append(rect(tx, ty, size, size, "#0F172A" if k % 3 == 0 else "#64748B"))

    return "\n".join(
        [
            rect(cx - 2, 60, 4, 12, "#1E3A5F"),
            cells_to_rects(disc_cells(5), cx, cy, 5, DEEP_BLUE),
            cells_to_rects(disc_cells(4), cx, cy, 5, SKY_BLUE),
            cells_to_rects(disc_cells(3), cx, cy, 5, CLOUD_WHITE),
            *ticks,
            hand(8, 3, "#0F172A", start_hour, 43200),
            hand(12, 2, DEEP_BLUE, start_minute, 3600),
            hand(13, 1, HOSHINO_PINK, start_second, 60),
            rect(cx - 2, cy - 2, 4, 4, DEEP_BLUE),
            # Plakat lokasi BALIKPAPAN
            rect(cx - 34, 130, 68, 15, "#08101E"),
            rect(cx - 34, 130, 68, 2, SKY_BLUE),
            rect(cx - 34, 143, 68, 2, SKY_BLUE),
            f'<text x="{cx}" y="140.5" text-anchor="middle" font-family="{MONO_FONT}" '
            f'font-size="7.5" font-weight="700" letter-spacing="1" fill="{ICE_BLUE}">BALIKPAPAN</text>',
        ]
    )


EVENTS_URL = f"https://api.github.com/users/{USERNAME}/events/public?per_page=50"
MAX_COMMITS = 5


def animated_rect(x, y, w, h, fill, animation):
    """Rect dengan satu elemen <animate> di dalamnya."""
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}">{animation}</rect>'
    )


def first_line(message):
    lines = (message or "").strip().splitlines()
    return lines[0] if lines else "(tanpa pesan)"


def truncate(text, limit):
    """Potong teks panjang supaya tidak keluar dari bingkai monitor."""
    return text if len(text) <= limit else text[: limit - 3] + "..."


def github_headers():
    """Header GitHub API; pakai GITHUB_TOKEN kalau ada."""
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_commits(limit=MAX_COMMITS):
    """Commit terbaru dari PushEvent publik, urut dari yang paling baru."""
    events = fetch_json(EVENTS_URL, github_headers())
    commits = []
    for event in events if isinstance(events, list) else []:
        if event.get("type") != "PushEvent":
            continue
        payload = event.get("payload") or {}
        pushed = payload.get("commits") or []
        if pushed:
            for item in reversed(pushed):
                commits.append((item.get("sha", "")[:7], first_line(item.get("message"))))
        elif payload.get("head"):
            repo = (event.get("repo") or {}).get("name", "").split("/")[-1]
            commits.append((payload["head"][:7], f"push to {repo}"))
        if len(commits) >= limit:
            break
    return commits[:limit]


SEARCH_COMMITS_URL = (
    "https://api.github.com/search/commits"
    "?q=author:{user}&sort=author-date&order=desc&per_page=100&page={page}"
)
LOG_PAGES = 3


def fetch_all_commits():
    """Riwayat commit publik lewat Search API."""
    headers = github_headers()
    items, total = [], None
    for page in range(1, LOG_PAGES + 1):
        data = fetch_json(SEARCH_COMMITS_URL.format(user=USERNAME, page=page), headers)
        if not isinstance(data, dict) or "items" not in data:
            break
        total = data.get("total_count", total)
        for item in data["items"]:
            commit = item.get("commit") or {}
            items.append(
                {
                    "sha": item.get("sha", "")[:7],
                    "message": first_line(commit.get("message")),
                    "date": (commit.get("author") or {}).get("date"),
                }
            )
        if len(data["items"]) < 100:
            break
    if not items:
        items = [{"sha": s, "message": m, "date": None} for s, m in fetch_commits(30)]
    return {"total": total if total is not None else len(items), "items": items}


MONITOR_LOG = 120
LOG_LINE = 11


def commit_line(y, sha, message):
    return (
        f'<text x="288" y="{y}" fill="#E2E8F0"><tspan fill="{ICE_BLUE}">{escape(sha)}</tspan> '
        f"{escape(truncate(message, 30))}</text>"
    )


def draw_monitor(ctx):
    """Monitor di meja: terminal `git log --oneline` bernuansa biru es."""
    log = ctx.get("log") or {"total": 0, "items": []}
    items = log["items"][:MONITOR_LOG]
    count = len(items)
    add_def(f'<clipPath id="screen">{rect(282, 114, 228, 78, "#000")}</clipPath>')
    add_def(f'<clipPath id="logclip">{rect(282, 138, 228, 54, "#000")}</clipPath>')
    add_def(
        '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
        + rect(0, 0, 4, 1, "#000000", ' opacity=".22"')
        + "</pattern>"
    )
    first = 148
    rows = "".join(
        commit_line(first + i * LOG_LINE, c["sha"], c["message"]) for i, c in enumerate(items)
    )
    if not items:
        rows = f'<text x="288" y="{first}" fill="#64748B">(belum ada commit publik)</text>'
    elif count * LOG_LINE > 54:
        height = count * LOG_LINE
        again = "".join(
            commit_line(first + (count + i) * LOG_LINE, c["sha"], c["message"])
            for i, c in enumerate(items)
        )
        rows = (
            f"<g>{rows}{again}"
            '<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -{height}" dur="{count * 0.95:.0f}s" repeatCount="indefinite"/></g>'
        )
    add_def(
        '<linearGradient id="fadetop" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#060D1A" stop-opacity="1"/>'
        '<stop offset="1" stop-color="#060D1A" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="fadebottom" x1="0" y1="1" x2="0" y2="0">'
        '<stop offset="0" stop-color="#060D1A" stop-opacity="1"/>'
        '<stop offset="1" stop-color="#060D1A" stop-opacity="0"/></linearGradient>'
    )
    cursor = animated_rect(
        396, 116, 5, 8, SKY_BLUE,
        '<animate attributeName="opacity" values="1;0" dur="1s" '
        'calcMode="discrete" repeatCount="indefinite"/>',
    )
    return "\n".join(
        [
            rect(276, 108, 240, 96, "#1E293B"),  # bezel dark slate
            rect(276, 108, 240, 3, "#334155"),
            rect(282, 114, 228, 78, "#060D1A"),  # layar terminal midnight blue
            f'<g font-family="{MONO_FONT}" font-size="8" clip-path="url(#screen)">'
            f'<text x="288" y="123" font-weight="700" fill="{SKY_BLUE}">$ git log --oneline</text>{cursor}'
            f'<text x="288" y="133" font-size="7.2" fill="#94A3B8">HEAD -&gt; main | {log["total"]} commits</text>'
            f'<g clip-path="url(#logclip)">{rows}</g></g>',
            rect(282, 138, 228, 7, "url(#fadetop)"),
            rect(282, 185, 228, 7, "url(#fadebottom)"),
            rect(282, 114, 228, 78, "url(#scan)"),
            animated_rect(
                282, 114, 228, 78, SKY_BLUE,
                '<animate attributeName="opacity" values=".02;.06;.02" dur="3.5s" '
                'repeatCount="indefinite"/>',
            ),
            rect(393, 197, 6, 4, SKY_BLUE),  # LED power biru langit
            rect(390, 204, 12, 12, "#334155"),  # leher stand
            rect(363, 214, 66, 8, "#334155"),  # alas stand
            rect(330, 214, 132, 8, "#1E293B"),  # keyboard mechanical
            rect(330, 216, 132, 2, ICE_BLUE),
            rect(330, 219, 132, 2, "#64748B"),
            rect(474, 216, 10, 6, "#1E293B"),  # mouse
        ]
    )


BOOKS = [
    ("PY", "#0284C7", "#F8FAFC"),
    ("HTML", "#38BDF8", "#08101E"),
    ("CSS", "#1D4ED8", "#F8FAFC"),
    ("JS", "#7DD3FC", "#08101E"),
    ("TS", "#2563EB", "#F8FAFC"),
    ("PHP", "#475569", "#F8FAFC"),
    ("REACT", "#0EA5E9", "#F8FAFC"),
    ("SVELTE", "#F472B6", "#08101E"),
    ("GIT", "#1E3A5F", "#7DD3FC"),
]
BOOK_HEIGHTS = [42, 37, 45, 40]


def book(x, floor, height, label, color, ink):
    mid = floor - height // 2 + 1
    return "".join(
        [
            rect(x, floor - height, 18, height, color),
            rect(x, floor - height, 3, height, "#FFFFFF", ' opacity=".2"'),
            rect(x, floor - height + 5, 18, 2, "#000000", ' opacity=".25"'),
            rect(x, floor - 7, 18, 2, "#000000", ' opacity=".25"'),
            f'<text transform="translate({x + 11.5},{mid}) rotate(-90)" text-anchor="middle" '
            f'font-family="{MONO_FONT}" font-size="6.8" font-weight="700" letter-spacing="0.4" fill="{ink}">{label}</text>',
        ]
    )


def draw_bookshelf():
    """Rak buku biru-slate Abydos di dinding kanan."""
    wood, edge = "#1E293B", "#334155"
    parts = [
        rect(660, 72, 150, 204, wood),
        rect(666, 78, 138, 162, "#08101E"),
        rect(660, 72, 150, 3, edge),
    ]
    for floor in (126, 180, 234):
        parts += [rect(666, floor, 138, 6, wood), rect(666, floor, 138, 2, edge)]
    layout = {126: BOOKS[0:4], 180: BOOKS[4:8], 234: BOOKS[8:9]}
    for floor, items in layout.items():
        for i, (label, color, ink) in enumerate(items):
            parts.append(book(672 + i * 21, floor, BOOK_HEIGHTS[i % 4], label, color, ink))
    parts += [
        rect(768, 102, 18, 12, SKY_BLUE),  # piala biru kristal di rak atas
        rect(765, 102, 3, 6, SKY_BLUE),
        rect(786, 102, 3, 6, SKY_BLUE),
        rect(774, 114, 6, 6, DEEP_BLUE),
        rect(768, 120, 18, 6, DEEP_BLUE),
        rect(774, 150, 6, 18, "#2DD4BF"),  # kaktus mini di rak tengah
        rect(768, 156, 6, 3, "#2DD4BF"),
        rect(768, 150, 3, 9, "#2DD4BF"),
        rect(780, 159, 6, 3, "#2DD4BF"),
        rect(780, 153, 3, 9, "#2DD4BF"),
        rect(768, 168, 18, 12, "#0284C7"),
        rect(702, 225, 36, 9, DEEP_BLUE),  # tumpukan buku biru-pink-putih di rak bawah
        rect(705, 216, 32, 9, HOSHINO_PINK),
        rect(700, 207, 38, 9, ICE_BLUE),
        rect(666, 240, 138, 36, "#162033"),
        rect(666, 240, 138, 3, edge),
        rect(733, 243, 3, 33, "#090F1D"),
        rect(722, 255, 6, 12, SKY_BLUE),
        rect(741, 255, 6, 12, SKY_BLUE),
    ]
    return "\n".join(parts)


CAT_CELL = 5
CAT_X, CAT_Y = 558, 222 - 13 * CAT_CELL
CAT_COLORS = {"o": "#F28C28", "d": "#C9660F", "w": "#FFE3B3", "k": "#2B1B12", "p": "#FF8FA3"}
CAT_HEAD = [
    ".o....o.",
    ".oo..oo.",
    "oooooooo",
    "odoooodo",
    "ookookoo",
    "oowppwoo",
    ".owwwwo.",
]
CAT_BODY = [
    "...............",
    "...............",
    "...............",
    "...............",
    "...............",
    "........ooo....",
    ".......oooddooo",
    "...oooooooooddo",
    "...wwoooooooooo",
    "...wwooooooddoo",
    "...wwooooddoodo",
    "...wwoooooooooo",
    "....oowwwwwooo.",
]
CAT_TAIL = [
    "....dd",
    "....oo",
    "...oo.",
    "..oo..",
    "..oo..",
    ".oo...",
    "oo....",
]
CAT_PAW = ["oooo", "wwww"]


def sprite(rows, ox, oy, size=6, color=None):
    """Gambar sprite ASCII jadi path pixel (satu path per warna)."""
    paths = {}
    for r, line in enumerate(rows):
        c = 0
        while c < len(line):
            char = line[c]
            if char == ".":
                c += 1
                continue
            start = c
            while c < len(line) and line[c] == char:
                c += 1
            fill = color or CAT_COLORS[char]
            width = (c - start) * size
            paths.setdefault(fill, []).append(
                f"M{ox + start * size} {oy + r * size}h{width}v{size}h-{width}z"
            )
    return "".join(f'<path d="{"".join(d)}" fill="{fill}"/>' for fill, d in paths.items())


def animate_transform(kind, values, dur, begin=0):
    return (
        f'<animateTransform attributeName="transform" type="{kind}" values="{values}" '
        f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
    )


def draw_cat():
    """Kucing oren duduk di atas meja, ngoding di laptop mini."""
    c = CAT_CELL
    head_rows = CAT_HEAD + [""] * (len(CAT_BODY) - len(CAT_HEAD))
    merged = [
        "".join(h[i] if i < len(h) and h[i] != "." else b[i] for i in range(len(b)))
        if h else b
        for h, b in zip(head_rows, CAT_BODY)
    ]
    tail_x, tail_y = CAT_X + 13 * c, CAT_Y + 6 * c
    pivot = f"{tail_x + c // 2} {tail_y + 6 * c + c // 2}"
    glow = (
        f'<g opacity="0">{sprite(CAT_HEAD, CAT_X, CAT_Y, c, color="#BAE6FD")}'
        '<animate attributeName="opacity" values="0.02;0.20;0.06;0.16;0.02" '
        'dur="2.2s" repeatCount="indefinite"/></g>'
    )
    code_lines = [
        f'<rect x="529" y="{190 + i * 7}" width="{w}" height="2" fill="{DEEP_BLUE}">'
        f'<animate attributeName="opacity" values="1;0.3;1" dur="{1.4 + i * 0.3}s" '
        f'begin="{i * 0.2}s" repeatCount="indefinite"/></rect>'
        for i, w in enumerate((6, 4, 5, 3))
    ]
    laptop = [
        rect(520, 222, 78, 3, "#000000", ' opacity=".3"'),
        rect(522, 217, 62, 5, "#94A3B8"),
        rect(522, 217, 62, 2, "#E2E8F0"),
        rect(522, 182, 5, 35, "#1E3A5F"),
        animated_rect(
            527, 185, 10, 29, "#E0F2FE",
            '<animate attributeName="opacity" values="0.78;1;0.84;0.96;0.78" '
            'dur="2.2s" repeatCount="indefinite"/>',
        ),
        *code_lines,
    ]
    paws = "".join(
        f"<g>{sprite(CAT_PAW, CAT_X + dx * c, CAT_Y + 10 * c, c)}"
        f'{animate_transform("translate", "0 0;0 -3;0 0", 0.5, begin)}</g>'
        for dx, begin in ((0, 0), (4, 0.25))
    )
    tail = (
        f"<g>{sprite(CAT_TAIL, tail_x, tail_y, c)}"
        f'{animate_transform("rotate", f"0 {pivot};9 {pivot};0 {pivot};-5 {pivot};0 {pivot}", 1.8)}</g>'
    )
    return "\n".join([*laptop, sprite(merged, CAT_X, CAT_Y, c), tail, paws, glow])


HEART = [
    ".##.##.",
    "#######",
    "#######",
    ".#####.",
    "..###..",
    "...#...",
]


def draw_poster():
    """Poster pixel art berbingkai biru dengan hati pink lembut Hoshino."""
    cells = {
        (gx, gy)
        for gy, row in enumerate(HEART)
        for gx, char in enumerate(row)
        if char == "#"
    }
    heart = cells_to_rects(cells, 216, 107, 4, HOSHINO_PINK)
    sparkle = rect(218, 105, 4, 4, CLOUD_WHITE, ' opacity=".65"')
    return "\n".join(
        [
            rect(204, 96, 48, 42, "#1E3A5F"),
            rect(207, 99, 42, 36, "#08101E"),
            f"<g>{heart}{sparkle}"
            '<animate attributeName="opacity" values="1;0.7;1" dur="1.8s" '
            'repeatCount="indefinite"/></g>',
            rect(204, 96, 48, 2, SKY_BLUE),
        ]
    )


def svg_wrap(body):
    defs = "\n".join(DEFS)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" '
        'shape-rendering="crispEdges" role="img" '
        f'aria-label="Pixel Studio milik {USERNAME}">\n'
        f"<title>Pixel Studio - {USERNAME}</title>\n"
        f"<defs>\n{defs}\n</defs>\n{body}\n</svg>\n"
    )


def build_svg(ctx):
    del DEFS[:]
    layers = [
        draw_background(),
        draw_sign(),
        draw_desk(),
        draw_monitor(ctx),
        draw_decor(),
        draw_bookshelf(),
        draw_window(ctx),
        draw_clock(ctx),
        draw_poster(),
        draw_cat(),
    ]
    return svg_wrap("\n".join(layers))


def main():
    ctx = {"now": datetime.now(WITA)}
    ctx["weather"] = fetch_weather()
    ctx["log"] = fetch_all_commits()
    svg = build_svg(ctx)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(svg, encoding="utf-8")
    print(f"Tersimpan: {OUTPUT} ({len(svg)} byte)")


if __name__ == "__main__":
    main()