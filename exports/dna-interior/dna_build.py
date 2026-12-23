#!/usr/bin/env python3
"""ה-DNA היומי: full-wrap cover (concept A, the year as one DNA strand) + two front-only alternatives.
Units: points. Fonts: Karantina Bold (headings, as in Book 1), Assistant (body)."""
import base64, math, random, sys, os

OUT = "build_dna"; os.makedirs(OUT, exist_ok=True)
TRIM_W, TRIM_H, BLEED = 432, 648, 9
PAGES = int(sys.argv[1]) if len(sys.argv) > 1 else 400
PAPER = 0.0025
SPINE = round(PAGES * PAPER * 72, 2)
W = BLEED + TRIM_W + SPINE + TRIM_W + BLEED
H = BLEED + TRIM_H + BLEED
BACK_X0, SPINE_X0 = BLEED, BLEED + TRIM_W
FRONT_X0 = SPINE_X0 + SPINE
FRONT_X1 = FRONT_X0 + TRIM_W
SPINE_CX = SPINE_X0 + SPINE / 2
FCX = (FRONT_X0 + FRONT_X1) / 2

TEAL, TEAL_DK, TEAL_LT = "#0f4a50", "#0a3a3f", "#14606a"
CREAM, SAGE = "#f6efe4", "#c6e1e4"
GOLD_LT, GOLD, GOLD_DP = "#edd4a2", "#d3a96a", "#b08850"
CORAL = "#f5877b"
HF = "font-family=\"'Karantina', sans-serif\" font-weight=\"700\""
def BF(w): return f'font-family="Assistant, sans-serif" font-weight="{w}"'
STAR = "M12 0 C12.6 7.2 16.8 11.4 24 12 C16.8 12.6 12.6 16.8 12 24 C11.4 16.8 7.2 12.6 0 12 C7.2 11.4 11.4 7.2 12 0 Z"
def star(cx, cy, size, fill):
    s = size / 24
    return f'<path d="{STAR}" transform="translate({cx-size/2:.2f} {cy-size/2:.2f}) scale({s:.4f})" fill="{fill}"/>'
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
LOGO = b64("build/logo_gold.png")

MONTHS = [("ינואר", "חזון", 31), ("פברואר", "מיינדסט", 29), ("מרץ", "אחריות", 31), ("אפריל", "קהל", 30),
          ("מאי", "תוכן", 31), ("יוני", "מכירה", 30), ("יולי", "תמחור", 31), ("אוגוסט", "מוצרים", 31),
          ("ספטמבר", "זמן", 30), ("אוקטובר", "בעלים", 31), ("נובמבר", "אומץ", 30), ("דצמבר", "חופש", 31)]
START = [sum(m[2] for m in MONTHS[:i]) for i in range(12)]   # day index of each month start
NDAYS = sum(m[2] for m in MONTHS)                           # 366 (the book has a 29 Feb bonus page)

# ---------- timeline: day index -> x.  Jan-Jun on the front, July on the spine, Aug-Dec on the back ----------
XR, XL = W + 6, -6
bp = [(0, XR), (START[6], FRONT_X0), (START[7], SPINE_X0), (NDAYS, XL)]
def xday(df):
    for (d0, x0), (d1, x1) in zip(bp, bp[1:]):
        if df <= d1: return x0 + (x1 - x0) * (df - d0) / (d1 - d0)
    return XL
def phase(df):
    m = max(i for i in range(12) if START[i] <= df) if df < NDAYS else 11
    return 2 * math.pi * (m + (df - START[m]) / MONTHS[m][2])

def helix(yc, A, today_day=22):
    o = []; a = o.append
    # strand A (gold) y=yc+A sin, strand B (cream) y=yc-A sin; A is "in front" while cos(phase)>0
    step = 0.6; df = 0.0
    pts = []
    while df <= NDAYS:
        p = phase(df); pts.append((xday(df), p)); df += step / 2.3
    def runs(sign_fn, ysign):
        res = []; cur = None
        for x, p in pts:
            front = sign_fn(p)
            y = yc + ysign * A * math.sin(p)
            if cur is None or cur[0] != front:
                if cur is not None: cur[1].append((x, y))
                cur = [front, [(x, y)]]; res.append(cur)
            else: cur[1].append((x, y))
        return res
    pathd = lambda ps: "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in ps)
    ra, rb = runs(lambda p: math.cos(p) > 0, +1), runs(lambda p: math.cos(p) <= 0, -1)
    a('<g id="helix">')
    a('<g id="strand-back" fill="none" stroke-linecap="round" stroke-linejoin="round">')
    for front, ps in ra:
        if not front: a(f'<path d="{pathd(ps)}" stroke="url(#gStrand)" stroke-width="2.4" opacity="0.55"/>')
    for front, ps in rb:
        if not front: a(f'<path d="{pathd(ps)}" stroke="{CREAM}" stroke-width="2.4" opacity="0.4"/>')
    a('</g><g id="rungs" stroke-linecap="round">')
    d = 0
    for m, (mn, th, ln) in enumerate(MONTHS):
        for k in range(ln):
            x = xday(d + 0.5); p = phase(d + 0.5); y1 = yc + A * math.sin(p); y2 = yc - A * math.sin(p)
            if d == today_day:
                a(f'<line id="rung-today" x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{CORAL}" stroke-width="7" opacity="0.28"/>')
                a(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{CORAL}" stroke-width="2.4"/>')
                a(f'<circle cx="{x:.1f}" cy="{y1:.1f}" r="3.6" fill="{CORAL}"/><circle cx="{x:.1f}" cy="{y2:.1f}" r="3.6" fill="{CORAL}"/>')
            else:
                wk = (k % 7 == 0)
                a(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{CREAM}" stroke-width="0.8" opacity="{0.62 if wk else 0.3}"/>')
            d += 1
    a('</g><g id="month-knots">')
    for m in range(12):
        x = xday(START[m])
        a(f'<circle cx="{x:.1f}" cy="{yc}" r="3.4" fill="{GOLD_LT}"/><circle cx="{x:.1f}" cy="{yc}" r="6.6" fill="none" stroke="{GOLD}" stroke-width="0.7" opacity="0.8"/>')
    a('</g><g id="strand-front" fill="none" stroke-linecap="round" stroke-linejoin="round">')
    for front, ps in ra:
        if front: a(f'<path d="{pathd(ps)}" stroke="url(#gStrand)" stroke-width="5.4"/>')
    for front, ps in rb:
        if front: a(f'<path d="{pathd(ps)}" stroke="{CREAM}" stroke-width="5.4"/>')
    a('</g></g>')
    return "\n".join(o)

def month_labels(yc, A, x_limit):
    o = ['<g id="month-labels">']
    for m, (mn, th, ln) in enumerate(MONTHS):
        x0, x1 = xday(START[m]), xday(START[m] + ln)
        cx = (x0 + x1) / 2
        if m == 6: cx = SPINE_CX
        cx = min(cx, x_limit)
        o.append(f'<text x="{cx:.1f}" y="{yc+A+24}" {BF(600)} font-size="9" fill="{CREAM}" opacity="0.92" direction="rtl" text-anchor="middle">{mn}</text>')
        o.append(f'<text x="{cx:.1f}" y="{yc+A+35}" {BF(300)} font-size="8.2" fill="{SAGE}" direction="rtl" text-anchor="middle">{th}</text>')
    o.append('</g>')
    return "\n".join(o)

DEFS = f'''<defs>
  <linearGradient id="gStrand" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">
    <stop offset="0" stop-color="{GOLD_DP}"/><stop offset="0.25" stop-color="{GOLD_LT}"/><stop offset="0.5" stop-color="{GOLD}"/><stop offset="0.75" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD_DP}"/>
  </linearGradient>
  <linearGradient id="gGold" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">
    <stop offset="0" stop-color="{GOLD_DP}"/><stop offset="0.5" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD_DP}"/>
  </linearGradient>
  <linearGradient id="gGoldF" gradientUnits="userSpaceOnUse" x1="{FRONT_X0}" y1="0" x2="{FRONT_X1}" y2="0">
    <stop offset="0" stop-color="{GOLD}"/><stop offset="0.5" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD}"/>
  </linearGradient>
  <linearGradient id="gGoldB" gradientUnits="userSpaceOnUse" x1="{BACK_X0}" y1="0" x2="{SPINE_X0}" y2="0">
    <stop offset="0" stop-color="{GOLD}"/><stop offset="0.5" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD}"/>
  </linearGradient>
  <linearGradient id="gGround" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{H}">
    <stop offset="0" stop-color="{TEAL_DK}"/><stop offset="0.45" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL_DK}"/>
  </linearGradient>
</defs>'''

def wrap():
    TS1, TS2 = float(sys.argv[2]) if len(sys.argv) > 2 else 200, float(sys.argv[3]) if len(sys.argv) > 3 else 120
    YC, A = 402, 48
    o = []; a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}" direction="rtl">')
    a(f'<title>ה-DNA היומי - כריכה מלאה 6x9 אינץ, {PAGES} עמודים (הערכה), שדרה {SPINE/72:.3f} אינץ</title>')
    a(DEFS)
    a(f'<rect id="background" x="0" y="0" width="{W}" height="{H}" fill="url(#gGround)"/>')
    # spine slightly deeper
    a(f'<rect id="spine-tint" x="{SPINE_X0}" y="0" width="{SPINE}" height="{H}" fill="#000" opacity="0.18"/>')
    a(helix(YC, A))
    a(month_labels(YC, A, FRONT_X1 - 32))
    # ---------- FRONT ----------
    a('<g id="front-cover">')
    tx = FCX
    a(f'<text id="title-1" x="{tx:.2f}" y="{BLEED+40+TS1*0.72:.2f}" {HF} font-size="{TS1}" fill="{CREAM}" direction="rtl" text-anchor="middle">ה-DNA</text>')
    a(f'<text id="title-2" x="{tx:.2f}" y="{BLEED+40+TS1*0.72+TS2*0.78+10:.2f}" {HF} font-size="{TS2}" fill="url(#gGoldF)" direction="rtl" text-anchor="middle">היומי</text>')
    a(f'<text id="today-caption" x="{xday(22.5)+14:.1f}" y="{YC-A-12}" {BF(600)} font-size="10" fill="{CORAL}" direction="rtl" text-anchor="start">יאללה, מתחילים.</text>')
    a(f'<text id="subtitle-1" x="{tx:.2f}" y="{BLEED+TRIM_H-112:.2f}" {HF} font-size="34" fill="{CREAM}" direction="rtl" text-anchor="middle">משפט אחד. משימה אחת.</text>')
    a(f'<text id="subtitle-2" x="{tx:.2f}" y="{BLEED+TRIM_H-88:.2f}" {BF(300)} font-size="13.5" fill="{SAGE}" direction="rtl" text-anchor="middle">365 ימים. עד 10 דקות ביום. היום, לא מחר.</text>')
    a(star(tx, BLEED + TRIM_H - 62, 9, "url(#gGoldF)"))
    a(f'<text id="author" x="{tx:.2f}" y="{BLEED+TRIM_H-34:.2f}" {HF} font-size="36" fill="{CREAM}" direction="rtl" text-anchor="middle">רחלי חדד</text>')
    a('</g>')
    # ---------- SPINE ----------
    a('<g id="spine">')
    a(f'<g transform="translate({SPINE_CX:.2f} 0) rotate(90)">')
    a(f'<text id="spine-title" x="{190:.1f}" y="{SPINE*0.27:.2f}" {HF} font-size="{SPINE*0.72:.1f}" fill="#e6c887" direction="rtl" text-anchor="middle">ה-DNA היומי</text>')
    a(f'<text id="spine-author" x="{572:.1f}" y="{SPINE*0.16:.2f}" {HF} font-size="{SPINE*0.46:.1f}" fill="{CREAM}" direction="rtl" text-anchor="middle">רחלי חדד</text>')
    a('</g>')
    a(star(SPINE_CX, BLEED + 34, SPINE * 0.24, "#e6c887")); a(star(SPINE_CX, H - BLEED - 28, SPINE * 0.24, "#e6c887"))
    a('</g>')
    # ---------- BACK ----------
    a('<g id="back-cover">')
    bx_r, bx_l = SPINE_X0 - 40, BACK_X0 + 40
    a(star(bx_r - 8, 62, 14, "url(#gGoldB)"))
    a(f'<text id="back-h1" x="{bx_r}" y="112" {HF} font-size="40" fill="{CREAM}" direction="rtl" text-anchor="start">את כל מה שלמדתי בדרך</text>')
    a(f'<text id="back-h2" x="{bx_r}" y="150" {HF} font-size="40" fill="{CREAM}" direction="rtl" text-anchor="start">לא קראתי בספר.</text>')
    a(f'<text id="back-h3" x="{bx_r}" y="188" {HF} font-size="40" fill="url(#gGoldB)" direction="rtl" text-anchor="start">שילמתי עליו.</text>')
    body = [("יום אחד, עמוד אחד.", 600), ("קוראים את המשפט. קוראים את השורות שלי.", 300), ("ועושים את המשימה. היום, לא מחר.", 300),
            ("כל משימה לוקחת עד 10 דקות. אין פה תיאוריה", 300), ("ואין שיעורי בית ארוכים. יש פעולה אחת קטנה", 300), ("שמזיזה משהו.", 300)]
    y = 226
    for i, (t, w) in enumerate(body):
        a(f'<text id="back-body-{i}" x="{bx_r}" y="{y}" {BF(w)} font-size="12.5" fill="{CREAM}" direction="rtl" text-anchor="start">{t}</text>'); y += 19
    a(f'<text id="back-quote-1" x="{bx_r}" y="{YC+A+58}" {HF} font-size="27" fill="url(#gGoldB)" direction="rtl" text-anchor="start">אנשים מכפילים ומשלשים הכנסות.</text>')
    a(f'<text id="back-quote-2" x="{bx_r}" y="{YC+A+82}" {HF} font-size="27" fill="{CREAM}" direction="rtl" text-anchor="start">לא כולם. למי שעושה את המשימות.</text>')
    bio = ["רחלי חדד, מאסטרית בעסקים וחופש כלכלי. בנתה", "שלושה עסקים שמכניסים שש ספרות בחודש, ולימדה", "למעלה מ-1,000 בעלי עסקים ומשפחות."]
    for i, t in enumerate(bio):
        a(f'<text id="bio-{i}" x="{bx_r}" y="{YC+A+111+i*13.5}" {BF(300)} font-size="9.3" fill="{CREAM}" direction="rtl" text-anchor="start">{t}</text>')
    lw = 104; lh = lw * 322 / 1200
    a(f'<image id="logo" x="{bx_r-lw}" y="{BLEED+TRIM_H-27-lh:.1f}" width="{lw}" height="{lh:.1f}" xlink:href="data:image/png;base64,{LOGO}"/>')
    # ISBN barcode as issued by the Israeli ISBN agency (vector, supplied PDF page 2), 1:1 scale + white quiet zone
    raw=open("barcode/bc_page.svg",encoding="utf-8").read()
    inner=raw[raw.index("<defs>"):raw.rindex("</svg>")].replace("xlink:href","href")
    BX,BY,BW,BH=220.3,241.4,153.8,118.8; PAD=6; SC=0.62   # SC 0.62 of the supplied art = ~90% of nominal EAN-13 size (allowed 80-200%)
    bc_w, bc_h = BW*SC+2*PAD, BH*SC+2*PAD
    bc_x, bc_y = BACK_X0 + 27, BLEED + TRIM_H - 27 - bc_h
    a(f'<g id="barcode-isbn"><rect x="{bc_x}" y="{bc_y:.1f}" width="{bc_w}" height="{bc_h}" fill="#ffffff"/>'
      f'<svg x="{bc_x+PAD}" y="{bc_y+PAD:.1f}" width="{BW*SC:.2f}" height="{BH*SC:.2f}" viewBox="{BX} {BY} {BW} {BH}" overflow="hidden">{inner}</svg></g>')
    a('</g>')
    a(f'<g id="guides" display="none" fill="none" stroke-width="0.5"><rect x="{BLEED}" y="{BLEED}" width="{W-2*BLEED}" height="{TRIM_H}" stroke="#ff00aa"/>'
      f'<line x1="{SPINE_X0}" y1="0" x2="{SPINE_X0}" y2="{H}" stroke="#00aaff"/><line x1="{FRONT_X0}" y1="0" x2="{FRONT_X0}" y2="{H}" stroke="#00aaff"/>'
      f'<rect x="{BACK_X0+27}" y="{BLEED+27}" width="{TRIM_W-54}" height="{TRIM_H-54}" stroke="#00cc66" stroke-dasharray="3 3"/>'
      f'<rect x="{FRONT_X0+27}" y="{BLEED+27}" width="{TRIM_W-54}" height="{TRIM_H-54}" stroke="#00cc66" stroke-dasharray="3 3"/></g>')
    a('</svg>')
    open(f"{OUT}/wrap.svg", "w").write("\n".join(o))
    print(f"wrap: W={W/72:.3f}in H={H/72:.3f}in spine={SPINE/72:.3f}in pages={PAGES}")

# ---------------- alternatives: front only (450 x 666 pt, 6x9 + bleed on 3 sides) ----------------
FW, FH = TRIM_W + BLEED * 2, H
def front_open(title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{FW}pt" height="{FH}pt" viewBox="0 0 {FW} {FH}" direction="rtl"><title>{title}</title>']

def concept_b():
    """Rain: 366 strokes of rain, three gold ones (the three daily actions), sun on the sea horizon."""
    rnd = random.Random(366)
    cx = FW / 2; HOR = 470
    o = front_open("DNA - כיוון ב: גשם"); a = o.append
    a(f'''<defs>
  <linearGradient id="bg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{HOR}"><stop offset="0" stop-color="{TEAL_DK}"/><stop offset="1" stop-color="{TEAL_LT}"/></linearGradient>
  <radialGradient id="sun" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{HOR}" r="80"><stop offset="0" stop-color="{GOLD_LT}"/><stop offset="0.7" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD_DP}"/></radialGradient>
  <radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{HOR}" r="230"><stop offset="0" stop-color="{GOLD}" stop-opacity="0.38"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  <linearGradient id="gG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{FW}" y2="0"><stop offset="0" stop-color="{GOLD_DP}"/><stop offset="0.5" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD_DP}"/></linearGradient>
  <clipPath id="sky"><rect x="0" y="0" width="{FW}" height="{HOR}"/></clipPath>
</defs>''')
    a(f'<rect width="{FW}" height="{FH}" fill="{TEAL_DK}"/><rect width="{FW}" height="{HOR}" fill="url(#bg)"/>')
    a(f'<circle cx="{cx}" cy="{HOR}" r="230" fill="url(#glow)" clip-path="url(#sky)"/>')
    a('<g id="rain" stroke-linecap="round">')
    for i in range(366):
        x = rnd.uniform(6, FW - 6); ln = rnd.uniform(14, 64); y0 = rnd.uniform(-10, HOR - ln - 10)
        a(f'<line x1="{x:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y0+ln:.1f}" stroke="{SAGE}" stroke-width="{rnd.choice([0.7,0.9,1.2]):.1f}" opacity="{rnd.uniform(0.1,0.45):.2f}"/>')
    a('</g>')
    a('<g id="three-actions" stroke-linecap="round">')
    for dx in (-34, 0, 34):
        a(f'<line x1="{cx+dx}" y1="{300+abs(dx)*0.6:.0f}" x2="{cx+dx}" y2="{HOR-92}" stroke="url(#gG)" stroke-width="3"/>')
    a('</g>')
    a(f'<circle cx="{cx}" cy="{HOR}" r="80" fill="url(#sun)" clip-path="url(#sky)"/>')
    a(f'<rect x="0" y="{HOR}" width="{FW}" height="{FH-HOR}" fill="#082f33"/>')
    for i in range(22):
        y = HOR + 8 + i * i * 0.42 + i * 3
        if y > FH: break
        amp = 1 + i * 0.18
        d = "M -10 %.1f " % y + " ".join(f"Q {x+10:.0f} {y-amp:.1f} {x+20:.0f} {y:.1f} T {x+40:.0f} {y:.1f}" for x in range(-10, int(FW) + 40, 40))
        a(f'<path d="{d}" fill="none" stroke="url(#gG)" stroke-width="0.8" opacity="{max(0.12, 0.7-i*0.03):.2f}"/>')
    a(f'<text x="{cx}" y="{BLEED+40+150*0.72:.1f}" {HF} font-size="150" fill="{CREAM}" direction="rtl" text-anchor="middle">ה-DNA</text>')
    a(f'<text x="{cx}" y="{BLEED+40+150*0.72+96*0.78+8:.1f}" {HF} font-size="96" fill="url(#gG)" direction="rtl" text-anchor="middle">היומי</text>')
    a(f'<text x="{cx}" y="{FH-70}" {BF(300)} font-size="13" fill="{SAGE}" direction="rtl" text-anchor="middle">משפט אחד ומשימה אחת בכל יום. פעולות שמורידות גשם.</text>')
    a(f'<text x="{cx}" y="{FH-34}" {HF} font-size="34" fill="{CREAM}" direction="rtl" text-anchor="middle">רחלי חדד</text></svg>')
    open(f"{OUT}/B_front.svg", "w").write("\n".join(o))

def concept_c():
    """Type-first planner: cream, giant teal type, coral highlighter, twelve month check boxes."""
    cx = FW / 2
    o = front_open("DNA - כיוון ג: היום"); a = o.append
    a(f'''<defs><linearGradient id="gG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{FW}" y2="0"><stop offset="0" stop-color="{GOLD_DP}"/><stop offset="0.5" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD_DP}"/></linearGradient></defs>''')
    a(f'<rect width="{FW}" height="{FH}" fill="{CREAM}"/>')
    a(f'<text x="{FW-30}" y="{BLEED+30+198*0.72:.1f}" {HF} font-size="198" fill="{TEAL}" direction="rtl" text-anchor="start">ה-DNA</text>')
    a(f'<rect x="{FW-30-262}" y="262" width="262" height="92" fill="{CORAL}" transform="rotate(-1.5 {FW-30-131} 308)"/>')
    a(f'<text x="{FW-40}" y="{262+80}" {HF} font-size="128" fill="{TEAL}" direction="rtl" text-anchor="start">היומי</text>')
    a(f'<text x="{FW-30}" y="410" {HF} font-size="44" fill="{TEAL}" direction="rtl" text-anchor="start">משפט אחד. משימה אחת.</text>')
    a(f'<text x="{FW-30}" y="436" {BF(400)} font-size="14" fill="{TEAL}" direction="rtl" text-anchor="start">עד 10 דקות ביום. היום, לא מחר.</text>')
    # twelve month check boxes, first two done
    bx, by, bs, gap = FW - 30 - 26, 470, 26, 10
    for i in range(12):
        col, row = i % 6, i // 6
        x = bx - col * (bs + gap) * 1.0 - col * 22; y = by + row * 52
        done = i < 3
        a(f'<rect x="{x:.1f}" y="{y}" width="{bs}" height="{bs}" rx="5" fill="{TEAL if done else "none"}" stroke="{TEAL}" stroke-width="1.6"/>')
        if done: a(f'<path d="M {x+6:.1f} {y+13} L {x+11.5:.1f} {y+19} L {x+20:.1f} {y+7}" fill="none" stroke="{GOLD_LT}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
        a(f'<text x="{x+bs/2:.1f}" y="{y+bs+13}" {BF(600)} font-size="8.5" fill="{TEAL}" direction="rtl" text-anchor="middle">{MONTHS[i][0]}</text>')
    a(f'<text x="{cx}" y="{FH-34}" {HF} font-size="34" fill="{TEAL}" direction="rtl" text-anchor="middle">רחלי חדד</text></svg>')
    open(f"{OUT}/C_front.svg", "w").write("\n".join(o))

if __name__ == "__main__":
    wrap(); concept_b(); concept_c()
