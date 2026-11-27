#!/usr/bin/env python3
"""Recolor opt1 magazine mockup into 6 palettes, screenshot, and build palettes.png."""
from __future__ import annotations

import asyncio
import http.server
import os
import socketserver
import threading
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright

ROOT = Path("/workspace/design-mockups/20261112")
SRC = ROOT / "opt1" / "index.html"
OUT = ROOT / "colors"
PORT = 8767

# Semantic remaps of the original pink magazine tokens.
# html_bg, body_bg, primary, ink, yellow, soft, flash, muted, ring, shadow, halo
PALETTES = {
    "mint": {
        "html_bg": "#F4F8EE",
        "body_bg": "#BFE8C8",
        "primary": "#2C8A5E",
        "ink": "#173226",
        "yellow": "#FFE45C",
        "soft": "#B6E8C0",
        "flash": "#3DBF74",
        "muted": "#547A66",
        "ring": "#9DD4AE",
        "shadow": "rgba(23,50,38,.45)",
        "halo": "#EAF6E4",
        "blackpink": False,
    },
    "lavender": {
        "html_bg": "#F7F3FB",
        "body_bg": "#E0D0F4",
        "primary": "#7A48B8",
        "ink": "#2A1642",
        "yellow": "#FFE45C",
        "soft": "#D6C0F2",
        "flash": "#A855F7",
        "muted": "#6C5884",
        "ring": "#C8B0E6",
        "shadow": "rgba(42,22,66,.45)",
        "halo": "#F0E8FA",
        "blackpink": False,
    },
    "peach": {
        "html_bg": "#FFF5EC",
        "body_bg": "#FFD0B0",
        "primary": "#D24E2C",
        "ink": "#3C1A10",
        "yellow": "#FFE45C",
        "soft": "#FFC4A0",
        "flash": "#FF6A3A",
        "muted": "#8A5C48",
        "ring": "#F0BCA4",
        "shadow": "rgba(60,26,16,.45)",
        "halo": "#FFE8D6",
        "blackpink": False,
    },
    "sky": {
        "html_bg": "#F5FAFF",
        "body_bg": "#C2E4FA",
        "primary": "#1E74C4",
        "ink": "#12304A",
        "yellow": "#FFE45C",
        "soft": "#A6D8F8",
        "flash": "#3D9EFF",
        "muted": "#4A6A82",
        "ring": "#A0CEE8",
        "shadow": "rgba(18,48,74,.45)",
        "halo": "#E6F3FF",
        "blackpink": False,
    },
    "cherry": {
        "html_bg": "#FFF8F2",
        "body_bg": "#F3DFCE",
        "primary": "#C4142A",
        "ink": "#3A1014",
        "yellow": "#FFE45C",
        "soft": "#F5C4BE",
        "flash": "#E82038",
        "muted": "#8A5450",
        "ring": "#E8B6B0",
        "shadow": "rgba(58,16,20,.45)",
        "halo": "#FFF0E6",
        "blackpink": False,
    },
    "blackpink": {
        # Special-cased below; tokens still used for halo / collage swatches.
        "html_bg": "#121014",
        "body_bg": "#121014",
        "primary": "#FF5BA8",
        "ink": "#FFF6F8",
        "yellow": "#FFE45C",
        "soft": "#FFB3D1",
        "flash": "#FF3EA5",
        "muted": "#C9A0B0",
        "ring": "#FF8FBF",
        "shadow": "rgba(0,0,0,.55)",
        "halo": "#FFD6E6",
        "blackpink": True,
        "ink_dark": "#1A0A10",
        "btn_shadow": "#8B1A4A",
        "h2": "#FFF6F8",
        "cnt": "#FFE8F0",
        "mast_shadow": "#fff",
    },
}

HALO_CSS = """
.peek-halo{position:absolute;top:702px;right:-18px;width:118px;height:118px;border-radius:50%;background:RADIAL;z-index:2;pointer-events:none}
"""

LABELS = [
    ("pink", "0 original version  pink", "#FFD6E6", "#D6457F", "#4A1730"),
    ("mint", "1 mint cream", "#BFE8C8", "#2C8A5E", "#173226"),
    ("lavender", "2 scent top lilac", "#E0D0F4", "#7A48B8", "#2A1642"),
    ("peach", "3 peach apricot ", "#FFD0B0", "#D24E2C", "#3C1A10"),
    ("sky", "4  days empty blue  white", "#C2E4FA", "#1E74C4", "#12304A"),
    ("cherry", "5 cherry red cream", "#F3DFCE", "#C4142A", "#3A1014"),
    ("blackpink", "6 black  pink cool-sweet", "#121014", "#FF5BA8", "#FFF6F8"),
]


def inject_halo(html: str, halo: str) -> str:
    radial = (
        f"radial-gradient(circle, {halo} 0%, {halo}cc 52%, {halo}00 72%)"
    )
    css = HALO_CSS.replace("RADIAL", radial)
    if ".peek-halo{" not in html:
        html = html.replace("@keyframes peek", css + "@keyframes peek", 1)
    old = "'<img class=\"peek\" src=\"'+ILL.bunny_peek+'\">'"
    new = "'<div class=\"peek-halo\"></div><img class=\"peek\" src=\"'+ILL.bunny_peek+'\">'"
    if old not in html:
        raise SystemExit("peek img injection point not found")
    return html.replace(old, new, 1)


def recolor(html: str, pal: dict) -> str:
    if pal["blackpink"]:
        return recolor_blackpink(html, pal)

    repls = [
        ("#FFF1F6", pal["html_bg"]),
        ("#FFD6E6", pal["body_bg"]),
        ("#D6457F", pal["primary"]),
        ("#4A1730", pal["ink"]),
        ("#FFE45C", pal["yellow"]),
        ("#FFB3D1", pal["soft"]),
        ("#FF3EA5", pal["flash"]),
        ("#8E6B7E", pal["muted"]),
        ("#F6C4D8", pal["ring"]),
        ("rgba(74,23,48,.45)", pal["shadow"]),
    ]
    for a, b in repls:
        html = html.replace(a, b)
    return inject_halo(html, pal["halo"])


def recolor_blackpink(html: str, pal: dict) -> str:
    # Palette-wide token swaps that are unambiguous.
    repls = [
        ("#FFF1F6", pal["html_bg"]),
        ("#FFD6E6", pal["body_bg"]),
        ("#D6457F", pal["primary"]),
        ("#FFE45C", pal["yellow"]),
        ("#FFB3D1", pal["soft"]),
        ("#FF3EA5", pal["flash"]),
        ("#8E6B7E", pal["muted"]),
        ("#F6C4D8", pal["ring"]),
        ("rgba(74,23,48,.45)", pal["shadow"]),
    ]
    for a, b in repls:
        html = html.replace(a, b)

    # #4A1730 is shared by body text, sticker type, the button, the issue
    # chip and the barcode. On a black page those roles must split.
    html = html.replace(
        "body{font-family:-apple-system,\"PingFang SC\",\"Noto Sans CJK SC\",sans-serif;color:#4A1730;overflow-x:hidden}",
        "body{font-family:-apple-system,\"PingFang SC\",\"Noto Sans CJK SC\",sans-serif;color:#FFF6F8;overflow-x:hidden}",
        1,
    )
    html = html.replace(
        ".ln b{font:400 21px/1.05 Anton;text-transform:uppercase;padding:3px 7px;margin-top:2px;color:#4A1730;background:#FFE45C;transform:rotate(-2deg);box-shadow:3px 3px 0 #4A1730;animation:pop .7s steps(6,end) both}",
        ".ln b{font:400 21px/1.05 Anton;text-transform:uppercase;padding:3px 7px;margin-top:2px;color:#1A0A10;background:#FFE45C;transform:rotate(-2deg);box-shadow:3px 3px 0 #1A0A10;animation:pop .7s steps(6,end) both}",
        1,
    )
    html = html.replace(
        "40%{clip-path:inset(0 40% 0 0);background:#4A1730;color:#FFE45C}",
        "40%{clip-path:inset(0 40% 0 0);background:#1A0A10;color:#FFE45C}",
        1,
    )
    html = html.replace(
        ".sw{flex:1;height:58px;border-radius:999px;background:#4A1730;color:#fff;font:900 19px \"PingFang SC\",\"Noto Sans CJK SC\";display:flex;align-items:center;justify-content:center;gap:10px;box-shadow:0 6px 0 #FF5BA8;transition:transform .1s}",
        ".sw{flex:1;height:58px;border-radius:999px;background:#FF5BA8;color:#fff;font:900 19px \"PingFang SC\",\"Noto Sans CJK SC\";display:flex;align-items:center;justify-content:center;gap:10px;box-shadow:0 6px 0 #8B1A4A;transition:transform .1s}",
        1,
    )
    html = html.replace(
        ".sw:active{transform:translateY(4px);box-shadow:0 2px 0 #FF5BA8}",
        ".sw:active{transform:translateY(4px);box-shadow:0 2px 0 #8B1A4A}",
        1,
    )
    html = html.replace(
        ".cnt{width:128px;font:800 11px/1.35 \"PingFang SC\",\"Noto Sans CJK SC\";color:#4A1730}",
        ".cnt{width:128px;font:800 11px/1.35 \"PingFang SC\",\"Noto Sans CJK SC\";color:#FFE8F0}",
        1,
    )
    html = html.replace(
        ".issue{position:absolute;left:16px;top:540px;z-index:6;background:#fff;border:2px solid #4A1730;font:900 11px \"Inter Tight\";padding:4px 9px;border-radius:999px;letter-spacing:.1em}",
        ".issue{position:absolute;left:16px;top:540px;z-index:6;background:#fff;border:2px solid #FF5BA8;color:#1A0A10;font:900 11px \"Inter Tight\";padding:4px 9px;border-radius:999px;letter-spacing:.1em}",
        1,
    )
    html = html.replace(
        ".head h2{font:900 46px/1.05 \"Noto Serif SC\",\"Noto Serif CJK SC\",serif;margin:2px 0 4px;letter-spacing:-.02em}",
        ".head h2{font:900 46px/1.05 \"Noto Serif SC\",\"Noto Serif CJK SC\",serif;margin:2px 0 4px;letter-spacing:-.02em;color:#FFF6F8}",
        1,
    )
    # barcode
    html = html.replace('fill="#4A1730"', 'fill="#FFE8F0"')
    if "#4A1730" in html:
        raise SystemExit("unmapped #4A1730 remains in blackpink html")
    return inject_halo(html, pal["halo"])


def write_html():
    src = SRC.read_text()
    for name, pal in PALETTES.items():
        dest = OUT / name
        dest.mkdir(parents=True, exist_ok=True)
        html = recolor(src, pal)
        (dest / "index.html").write_text(html)
        print("wrote", dest / "index.html", "bytes", len(html))
        # sanity: layout tokens still present
        for needle in ("BUNNY", " Sample event", " Try another look", "bunny_peek", "R-20261112-02"):
            if needle not in html:
                raise SystemExit(f"{name} missing {needle}")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, *a):
        pass


def start_server():
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
    httpd.allow_reuse_address = True
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd


async def shot_all():
    shots = [("pink", "opt1/index.html", OUT / "pink" / "pink.png")]
    (OUT / "pink").mkdir(parents=True, exist_ok=True)
    for name in PALETTES:
        shots.append((name, f"colors/{name}/index.html", OUT / name / f"{name}.png"))

    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name, rel, path in shots:
            page = await browser.new_page(
                viewport={"width": 390, "height": 844},
                device_scale_factor=2,
            )
            msgs = []
            page.on("pageerror", lambda e: msgs.append(str(e)))
            page.on(
                "console",
                lambda m: msgs.append(m.text) if m.type == "error" else None,
            )
            await page.goto(f"http://127.0.0.1:{PORT}/{rel}", wait_until="networkidle")
            try:
                await page.evaluate("document.fonts.ready")
            except Exception:
                pass
            await page.wait_for_timeout(2800)
            path.parent.mkdir(parents=True, exist_ok=True)
            await page.screenshot(path=str(path), type="png")
            bad = await page.evaluate(
                "[...document.images].filter(i=>i.naturalWidth===0).length"
            )
            sw = await page.evaluate(
                "[document.documentElement.scrollWidth, document.documentElement.scrollHeight, document.title]"
            )
            print(name, "errors", msgs, "broken", bad, "size", sw, "->", path, "bytes", path.stat().st_size)
            if bad:
                raise SystemExit(f"broken images in {name}")
            if msgs:
                print("WARN js errors in", name)
            results[name] = path
            await page.close()
        await browser.close()
    return results


def font(size, bold=False):
    path = (
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
        if bold
        else "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    )
    # TTC index 0 is typically JP; SC is often index 5? Pillow font index:
    # NotoSansCJK: 0=JP, 1=KR, 2=SC? Let’s try a few. Commonly:
    # 0 JP, 1 KR, 2 SC, 3 TC, 4 HK — actually it varies.
    # We’ll use index that renders SC correctly; try 2 first, fallback 0.
    last = None
    for idx in (2, 0, 1, 3):
        try:
            return ImageFont.truetype(path, size=size, index=idx)
        except Exception as e:
            last = e
    raise last


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def build_collage(paths: dict):
    # Phone-readable 4+3 grid. Each frame ~390px wide so when the
    # image is opened full-size the type is clear; still compact enough
    # to scan on a phone with a pinch-zoom.
    thumb_w = 390
    thumb_h = 844
    gap = 28
    side = 36
    top = 92
    label_h = 72
    cols = 4
    rows = 2
    width = side * 2 + cols * thumb_w + (cols - 1) * gap
    height = top + rows * (thumb_h + label_h) + (rows - 1) * gap + side
    bg = (250, 246, 247)
    img = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img)
    title_font = font(36, bold=True)
    sub_font = font(18, bold=False)
    label_font = font(28, bold=True)
    title = " Pink Wardrobe  ·  color story option"
    # center title
    tw = draw.textlength(title, font=title_font)
    draw.text(((width - tw) / 2, 22), title, fill=(40, 24, 32), font=title_font)
    sub = "0 original version  pink　1–6  new color story　layout and outfit  not change"
    sw = draw.textlength(sub, font=sub_font)
    draw.text(((width - sw) / 2, 64), sub, fill=(120, 96, 108), font=sub_font)

    # row 1: 0-3, row 2: 4-6 centered in the 4-col grid
    items = LABELS  # 7
    row_items = [items[:4], items[4:]]

    def paste_cell(key, label, bgc, pri, ink, x, y):
        shot = Image.open(paths[key]).convert("RGB")
        if shot.size != (thumb_w * 2, thumb_h * 2) and shot.size != (thumb_w, thumb_h):
            # accept either dsf 1 or 2; scale to thumb
            pass
        shot = shot.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        # shadow
        shadow = Image.new("RGBA", (thumb_w + 12, thumb_h + 12), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.rounded_rectangle((4, 6, thumb_w + 8, thumb_h + 10), 10, fill=(0, 0, 0, 40))
        img.paste(Image.alpha_composite(Image.new("RGBA", shadow.size, bg + (255,)), shadow).convert("RGB"), (x - 4, y - 2))
        # frame
        frame = Image.new("RGB", (thumb_w, thumb_h), (255, 255, 255))
        frame.paste(shot, (0, 0))
        img.paste(frame, (x, y))
        draw.rounded_rectangle((x, y, x + thumb_w, y + thumb_h), 0, outline=(0, 0, 0, 255) if False else (220, 214, 216), width=1)
        # label + swatches
        ly = y + thumb_h + 12
        # three palette dots
        dots = [bgc, pri, ink]
        dot_r = 9
        label_w = draw.textlength(label, font=label_font)
        total = 3 * (dot_r * 2 + 6) + 8 + label_w
        lx = x + (thumb_w - total) / 2
        cx = lx
        for c in dots:
            rgb = hex_rgb(c)
            # outline so cream/white/black dots stay visible
            draw.ellipse((cx, ly + 8, cx + dot_r * 2, ly + 8 + dot_r * 2), fill=rgb, outline=(80, 70, 74), width=1)
            cx += dot_r * 2 + 6
        draw.text((cx + 8, ly + 2), label, fill=(32, 22, 28), font=label_font)

    for r, row in enumerate(row_items):
        n = len(row)
        row_w = n * thumb_w + (n - 1) * gap
        # center leftover row
        start_x = (width - row_w) // 2
        y = top + r * (thumb_h + label_h + gap)
        for i, (key, label, bgc, pri, ink) in enumerate(row):
            x = start_x + i * (thumb_w + gap)
            paste_cell(key, label, bgc, pri, ink, x, y)

    out = OUT / "palettes.png"
    # Try to keep under ~3MB
    img.save(out, "PNG", optimize=True, compress_level=9)
    size = out.stat().st_size
    print("palettes.png", img.size, "bytes", size)
    if size > 3_000_000:
        # quantize a bit, or scale slightly
        print("too large, requantizing")
        q = img.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
        q.save(out, "PNG", optimize=True, compress_level=9)
        print("requantized", out.stat().st_size)
        if out.stat().st_size > 3_000_000:
            # scale to 85%
            img2 = img.resize((int(img.width * 0.85), int(img.height * 0.85)), Image.Resampling.LANCZOS)
            img2.save(out, "PNG", optimize=True, compress_level=9)
            print("scaled", img2.size, out.stat().st_size)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    write_html()
    httpd = start_server()
    try:
        paths = asyncio.run(shot_all())
    finally:
        httpd.shutdown()
    build_collage(paths)


if __name__ == "__main__":
    main()
