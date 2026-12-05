"""Generate the 4 December 2026 world news infographic (world.png)."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 768
BG = (247, 245, 240)       # Warm editorial newsprint
CARD_BG = (255, 255, 255)  # Crisp card white
INK = (18, 22, 28)         # Deep charcoal ink
MUTED = (86, 94, 106)      # Secondary text
BORDER = (214, 210, 202)   # Subtle hairline border
ACCENT_RED = (188, 38, 38) # Breaking / alert
ACCENT_BLUE = (24, 82, 152)# Diplomacy / markets
ACCENT_GOLD = (184, 126, 20)
ACCENT_TEAL = (20, 120, 110)


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_wrapped(draw, text, x, y, max_w, font, fill, line_gap=4):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        bbox = draw.textbbox((x, y), line, font=font)
        y += (bbox[3] - bbox[1]) + line_gap
    return y


def draw_lead_hormuz(draw, x, y, w, h):
    # Sea & sky band
    draw.rectangle([x, y, x + w, y + h], fill=(232, 241, 249), outline=BORDER, width=1)
    sea_y = y + int(h * 0.64)
    draw.rectangle([x, sea_y, x + w, y + h], fill=(28, 78, 128))
    # Radar / Strait arc
    draw.arc([x + w - 130, y + 12, x + w - 18, y + 124], 200, 340, fill=(140, 180, 220), width=2)
    # Parachute + pilot
    px, py = x + int(w * 0.34), y + int(h * 0.30)
    draw.pieslice([px - 28, py - 24, px + 28, py + 12], 180, 360, fill=ACCENT_RED, outline=INK, width=2)
    draw.line([(px - 24, py - 6), (px, py + 24)], fill=INK, width=2)
    draw.line([(px + 24, py - 6), (px, py + 24)], fill=INK, width=2)
    draw.ellipse([px - 5, py + 22, px + 5, py + 32], fill=INK)
    # Rescue vessel
    bx, by = x + int(w * 0.65), sea_y - 6
    draw.polygon([(bx - 34, by), (bx + 34, by), (bx + 24, by + 16), (bx - 24, by + 16)], fill=(235, 238, 242), outline=INK)
    draw.rectangle([bx - 10, by - 12, bx + 12, by], fill=ACCENT_GOLD, outline=INK)
    # Jet trail
    draw.line([(x + 28, y + 26), (x + 110, y + 72)], fill=(120, 140, 165), width=3)


def draw_lead_ukraine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(238, 242, 248), outline=BORDER, width=1)
    # Diplomatic table
    cx, cy = x + w // 2, y + int(h * 0.60)
    draw.ellipse([cx - 95, cy - 30, cx + 95, cy + 30], fill=(214, 224, 238), outline=ACCENT_BLUE, width=3)
    # EU/NATO/Ukraine nodes around table
    nodes = [(-78, -22, ACCENT_BLUE), (-36, -38, ACCENT_BLUE), (36, -38, ACCENT_BLUE), (78, -22, ACCENT_GOLD), (0, 36, ACCENT_RED)]
    for dx, dy, col in nodes:
        draw.ellipse([cx + dx - 11, cy + dy - 11, cx + dx + 11, cy + dy + 11], fill=col, outline=CARD_BG, width=2)
    # Shield / peace talks badge
    draw.rectangle([x + 18, y + 16, x + 148, y + 42], fill=ACCENT_BLUE)
    draw.text((x + 26, y + 21), "JOINT CALL", font=load_font(13, True), fill=CARD_BG)


def draw_lead_gaza(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(236, 240, 242), outline=BORDER, width=1)
    ground_y = y + int(h * 0.68)
    draw.rectangle([x, ground_y, x + w, y + h], fill=(72, 108, 134))
    # Rain streaks
    for rx in range(x + 24, x + w - 20, 28):
        draw.line([(rx, y + 14), (rx - 10, y + 44)], fill=(120, 152, 178), width=2)
    # Tent silhouettes in floodwater
    for tx, tw in [(x + 36, 62), (x + 116, 68), (x + 202, 60)]:
        draw.polygon([(tx, ground_y + 8), (tx + tw // 2, ground_y - 44), (tx + tw, ground_y + 8)], fill=(210, 214, 218), outline=INK, width=2)
    # UN alert pill
    draw.rectangle([x + 18, y + 16, x + 132, y + 42], fill=ACCENT_RED)
    draw.text((x + 26, y + 21), "UN WARNING", font=load_font(13, True), fill=CARD_BG)


def draw_mini_icon(draw, kind, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(242, 244, 247), outline=BORDER, width=1)
    if kind == "papua":
        # Bar spike
        bars = [16, 24, 34, 58]
        for i, bh in enumerate(bars):
            bx = x + 10 + i * 14
            col = ACCENT_RED if i == 3 else (150, 160, 175)
            draw.rectangle([bx, y + h - 14 - bh, bx + 10, y + h - 14], fill=col)
    elif kind == "tunisia":
        # Sea wave + boat
        draw.rectangle([x, y + h // 2, x + w, y + h], fill=(42, 92, 142))
        draw.polygon([(x + 14, y + h // 2 - 4), (x + w - 14, y + h // 2 - 4), (x + w - 20, y + h // 2 + 12), (x + 20, y + h // 2 + 12)], fill=ACCENT_RED)
    elif kind == "us_jobs":
        # -6K dip + 4.0%
        draw.line([(x + 8, y + h // 2), (x + w - 8, y + h // 2)], fill=MUTED, width=2)
        draw.rectangle([x + 12, y + h // 2 - 20, x + 24, y + h // 2], fill=ACCENT_BLUE)
        draw.rectangle([x + 30, y + h // 2 - 12, x + 42, y + h // 2], fill=ACCENT_BLUE)
        draw.rectangle([x + 48, y + h // 2, x + 60, y + h // 2 + 16], fill=ACCENT_RED)
    elif kind == "india_rbi":
        # Rate step-up 5.50 -> 6.00
        draw.line([(x + 14, y + h - 22), (x + 48, y + h - 22), (x + 48, y + 22), (x + w - 14, y + 22)], fill=ACCENT_TEAL, width=5)
        draw.ellipse([x + w - 20, y + 16, x + w - 8, y + 28], fill=ACCENT_RED)
    elif kind == "sydney":
        # Thermometer 41.7C
        cx = x + w // 2
        draw.rectangle([cx - 6, y + 14, cx + 6, y + h - 24], fill=CARD_BG, outline=INK, width=2)
        draw.rectangle([cx - 3, y + 24, cx + 3, y + h - 22], fill=ACCENT_RED)
        draw.ellipse([cx - 11, y + h - 30, cx + 11, y + h - 8], fill=ACCENT_RED, outline=INK, width=2)
    elif kind == "paris":
        # Tanker + blockade ring
        cx, cy = x + w // 2, y + h // 2
        draw.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=ACCENT_BLUE, width=4)
        draw.line([(cx - 16, cy + 16), (cx + 16, cy - 16)], fill=ACCENT_RED, width=4)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_date = load_font(30, True)
    f_sub = load_font(14, True)
    f_lead_tag = load_font(11, True)
    f_lead_title = load_font(18, True)
    f_lead_body = load_font(13, False)
    f_sec_tag = load_font(11, True)
    f_sec_title = load_font(14, True)
    f_sec_body = load_font(12, False)
    f_ticker = load_font(12, True)
    f_footer = load_font(11, False)

    # Masthead
    draw.rectangle([0, 0, W, 68], fill=INK)
    draw.text((24, 14), "4 DECEMBER 2026", font=f_date, fill=CARD_BG)
    draw.text((310, 24), "WORLD NEWS IN ONE IMAGE  ·  FRIDAY", font=f_sub, fill=(210, 214, 222))
    draw.rectangle([W - 164, 18, W - 24, 50], fill=ACCENT_RED)
    draw.text((W - 150, 26), "9 VERIFIED STORIES", font=load_font(12, True), fill=CARD_BG)

    # 3 Illustrated Leads
    leads = [
        {
            "tag": "1 · STRAIT OF HORMUZ",
            "title": "U.S. F-16 CRASHES; PILOT RESCUED",
            "body": "Jet went down near Oman coast; CENTCOM says cause is under investigation.",
            "art": draw_lead_hormuz,
            "color": ACCENT_RED,
        },
        {
            "tag": "2 · UKRAINE / EUROPE",
            "title": "EU & NATO PUSH PEACE TALKS",
            "body": "European allies & Kyiv issue joint call; Kremlin demands clarity on terms.",
            "art": draw_lead_ukraine,
            "color": ACCENT_BLUE,
        },
        {
            "tag": "3 · GAZA / MIDDLE EAST",
            "title": "WINTER FLOODS HIT GAZA CAMPS",
            "body": "UN chief warns of worsening crisis as heavy rains flood tents amid aid delays.",
            "art": draw_lead_gaza,
            "color": ACCENT_TEAL,
        },
    ]

    pad_x = 24
    gap = 16
    lead_w = (W - 2 * pad_x - 2 * gap) // 3
    lead_y = 82
    lead_h = 258

    for i, item in enumerate(leads):
        lx = pad_x + i * (lead_w + gap)
        draw.rectangle([lx, lead_y, lx + lead_w, lead_y + lead_h], fill=CARD_BG, outline=BORDER, width=2)
        draw.rectangle([lx, lead_y, lx + lead_w, lead_y + 5], fill=item["color"])
        item["art"](draw, lx + 12, lead_y + 12, lead_w - 24, 110)
        draw.text((lx + 12, lead_y + 130), item["tag"], font=f_lead_tag, fill=item["color"])
        y_next = draw_wrapped(draw, item["title"], lx + 12, lead_y + 148, lead_w - 24, f_lead_title, INK, 3)
        draw_wrapped(draw, item["body"], lx + 12, y_next + 4, lead_w - 24, f_lead_body, MUTED, 3)

    # 6 Illustrated Secondary Cards (3x2 grid)
    secs = [
        ("4 · PAPUA, INDONESIA", "At least 62 killed in unrest", "Police report Friday toll from week-long riots.", "papua", ACCENT_RED),
        ("5 · OFF TUNISIA", "23+ migrants die in sinking", "Boat carrying African migrants sinks off coast.", "tunisia", ACCENT_BLUE),
        ("6 · UNITED STATES", "Nov payrolls -6,000; 4.0% rate", "BLS Friday report shows flat jobs, low mobility.", "us_jobs", ACCENT_BLUE),
        ("7 · INDIA (RBI)", "Repo rate hiked +50 bps to 6.00%", "MPC votes for calibrated tightening on Friday.", "india_rbi", ACCENT_TEAL),
        ("8 · SYDNEY, AUSTRALIA", "Airport hits 41.7°C in heatwave", "Extreme Friday heat grips New South Wales.", "sydney", ACCENT_RED),
        ("9 · PARIS, FRANCE", "France & UK target shadow fleet", "Ministerial summit tackles sanctions evasion.", "paris", ACCENT_BLUE),
    ]

    sec_y0 = 354
    sec_h = 144
    sec_gap_y = 14
    for idx, (tag, title, body, kind, col) in enumerate(secs):
        row, col_idx = divmod(idx, 3)
        sx = pad_x + col_idx * (lead_w + gap)
        sy = sec_y0 + row * (sec_h + sec_gap_y)
        draw.rectangle([sx, sy, sx + lead_w, sy + sec_h], fill=CARD_BG, outline=BORDER, width=2)
        draw_mini_icon(draw, kind, sx + 10, sy + 14, 72, sec_h - 28)
        tx = sx + 92
        tw = lead_w - 102
        draw.text((tx, sy + 14), tag, font=f_sec_tag, fill=col)
        yn = draw_wrapped(draw, title, tx, sy + 32, tw, f_sec_title, INK, 2)
        draw_wrapped(draw, body, tx, yn + 4, tw, f_sec_body, MUTED, 2)

    # Bottom Global Digest Strip
    tick_y = 668
    draw.rectangle([pad_x, tick_y, W - pad_x, tick_y + 60], fill=(236, 233, 226), outline=BORDER, width=2)
    draw.text((pad_x + 12, tick_y + 10), "MARKETS: OECD warns of AI correction risk; KOSPI, Nikkei & Nvidia slip.", font=f_ticker, fill=INK)
    draw.text((pad_x + 12, tick_y + 32), "SYRIA: Israeli strikes in south; interim govt refuses Assad-era debt.  |  SCIENCE: Prof. K. Vijay Raghavan named Royal Society Foreign Sec.", font=f_ticker, fill=MUTED)

    # Source Footer
    draw.text(
        (pad_x, 738),
        "Verified 4 Dec 2026 sources: AP, Reuters, CENTCOM, UN, BLS, RBI, France Diplomatie, ABC Australia, The Guardian, OECD. Full ledger in SOURCES.md.",
        font=f_footer,
        fill=MUTED,
    )

    out = Path(__file__).with_name("world.png")
    img.save(out, format="PNG", optimize=True)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
