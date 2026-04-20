from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1080, 1080

# ── Refined Color Palette ──────────────────────────────────────
BG          = (245, 239, 224)      # warm ivory
DARK_OLIVE  = (30, 40, 20)         # near-black olive ink
OLIVE_MID   = (56, 74, 36)         # botanical stem
OLIVE_LEAF  = (66, 88, 44)         # leaf fill
LEAF_DARK   = (42, 56, 26)         # leaf vein / shadow
GOLD        = (162, 128, 44)       # antiqued gold
GOLD_MID    = (192, 160, 84)       # mid gold
GOLD_PALE   = (218, 194, 128)      # pale gold accent
CREAM_RULE  = (208, 196, 168)      # cream rule
TEXT_DIM    = (110, 100, 80)       # dimmed text

# ── Fonts ──────────────────────────────────────────────────────
FW = os.path.join("C:\\Windows", "Fonts")
def fw(name, size):
    return ImageFont.truetype(os.path.join(FW, name), size)

font_brand   = fw("georgiai.ttf",  52)   # Zeytinyağı headline
font_head    = fw("georgiab.ttf",  17)   # small caps header
font_sub     = fw("cambriai.ttf",  16)   # secondary info
font_tiny    = fw("cambriai.ttf",  14)   # tiny marks
font_mid     = fw("georgia.ttf",   20)   # mid-size elements
print("Fonts loaded.")

# ── Canvas ─────────────────────────────────────────────────────
img  = Image.new('RGB', (W, H), BG)
draw = ImageDraw.Draw(img)

# ── Background: very subtle warm radial vignette ───────────────
for step in range(260):
    r = 540 - step * 2.0
    if r < 1: break
    f2 = (step / 260) ** 2.4
    s  = int(f2 * 26)
    c  = (max(0, BG[0]-s), max(0, BG[1]-s-1), max(0, BG[2]-s-3))
    draw.ellipse([540-r, 540-r, 540+r, 540+r], outline=c, width=2)

# ── Frame: outer thin dark, inner gold double rule ─────────────
for m, col, lw in [(30, DARK_OLIVE, 1), (38, GOLD, 1), (41, GOLD, 1)]:
    draw.rectangle([m, m, W-m, H-m], outline=col, width=lw)

# ── Corner ornaments: diamond + L-shaped micro rules ──────────
def corner_mark(cx, cy, sx, sy):
    s = 6
    draw.polygon([
        (cx, cy - s*sy),
        (cx + s*sx, cy),
        (cx, cy + s*sy),
        (cx - s*sx, cy),
    ], fill=GOLD)
    # Short L-lines extending inward along border
    draw.line([(cx + sx*3, cy - sy*14), (cx + sx*3, cy - sy*4)], fill=GOLD, width=1)
    draw.line([(cx + sx*14, cy - sy*3), (cx + sx*4,  cy - sy*3)], fill=GOLD, width=1)

for (cx, cy, sx, sy) in [(40,40,1,1),(W-40,40,-1,1),(40,H-40,1,-1),(W-40,H-40,-1,-1)]:
    corner_mark(cx, cy, sx, sy)

# ── Subtle gold circle (behind branch) ────────────────────────
CCX, CCY, CR = 540, 438, 240
# Faint wash inside circle
for off in range(20):
    r2  = CR - off - 1
    alpha = off / 20
    shade = int(alpha * 10)
    wash = (min(255, BG[0]+shade), BG[1], BG[2])
    draw.ellipse([CCX-r2, CCY-r2, CCX+r2, CCY+r2], outline=wash, width=2)
# Circle ring
draw.ellipse([CCX-CR,   CCY-CR,   CCX+CR,   CCY+CR],   outline=GOLD_MID,  width=1)
draw.ellipse([CCX-CR+3, CCY-CR+3, CCX+CR-3, CCY+CR-3], outline=GOLD_PALE, width=1)

# ══════════════════════════════════════════════════════════════
# BOTANICAL ILLUSTRATION — meticulous olive branch
# ══════════════════════════════════════════════════════════════
def draw_leaf(draw, ox, oy, angle, length, wf=0.25, fill=OLIVE_LEAF, vein=LEAF_DARK):
    """Precisely shaped olive leaf with midrib."""
    n = 80
    half = n // 2
    top, bot = [], []
    for i in range(half + 1):
        t   = i / half
        lx  = ox + math.cos(angle) * length * t
        ly  = oy + math.sin(angle) * length * t
        w   = math.sin(t * math.pi) * length * wf
        px  = -math.sin(angle) * w
        py  =  math.cos(angle) * w
        top.append((lx + px, ly + py))
        bot.append((lx - px, ly - py))
    draw.polygon(top + list(reversed(bot)), fill=fill)
    ex = ox + math.cos(angle) * length
    ey = oy + math.sin(angle) * length
    draw.line([(ox, oy), (ex, ey)], fill=vein, width=1)

def branch_seg(draw, x1, y1, x2, y2, n_pairs=3, ll=36, spread=0.37):
    dx, dy = x2-x1, y2-y1
    ba = math.atan2(dy, dx)
    draw.line([(x1,y1),(x2,y2)], fill=DARK_OLIVE, width=2)
    for i in range(n_pairs):
        t   = (i + 0.5) / n_pairs
        px  = x1 + dx * t
        py  = y1 + dy * t
        ll2 = ll + (i % 3 - 1) * 4
        for side in [1, -1]:
            draw_leaf(draw, px, py, ba + side * spread * math.pi, ll2)

# Main spine (gentle central axis)
spine = [
    (540, 848), (534, 764), (528, 688), (532, 612),
    (540, 542), (548, 476), (549, 416), (545, 354),
    (540, 298), (537, 244), (540, 198),
]
for i in range(len(spine)-1):
    draw.line([spine[i], spine[i+1]], fill=DARK_OLIVE, width=2)

# Left branches — parameters: (start, end, n_pairs, leaf_len)
for s, e, np, ll in [
    ((534,766),(430,678),3,42), ((528,690),(424,610),3,40),
    ((528,614),(426,538),3,38), ((532,542),(440,466),3,37),
    ((540,474),(452,402),3,36), ((546,406),(464,338),3,34),
    ((547,342),(468,280),2,32), ((542,282),(474,228),2,28),
]:
    branch_seg(draw, s[0],s[1], e[0],e[1], np, ll)

# Right branches
for s, e, np, ll in [
    ((536,748),(638,662),3,42), ((528,678),(634,596),3,40),
    ((530,606),(636,528),3,38), ((534,538),(636,462),3,37),
    ((540,470),(636,396),3,36), ((546,400),(637,332),3,34),
    ((547,336),(630,272),2,32), ((542,272),(618,218),2,28),
]:
    branch_seg(draw, s[0],s[1], e[0],e[1], np, ll)

# Filler leaves directly on spine
for i, (sx, sy) in enumerate(spine[1:-2]):
    ang = -0.16 if i % 2 == 0 else math.pi + 0.16
    draw_leaf(draw, sx, sy, ang, 20, fill=OLIVE_MID, vein=LEAF_DARK)

# Olives (berries) — meticulously placed
berries = [
    (443,644),(432,576),(430,508),(447,440),(464,376),(472,318),(476,264),
    (638,626),(642,558),(640,490),(633,424),(626,360),(616,300),(606,246),
    (540,198), (540,848),
]
for bx, by in berries:
    r = 8
    draw.ellipse([bx-r, by-r, bx+r, by+r], fill=DARK_OLIVE)
    # Tiny gold sheen (specular highlight)
    draw.ellipse([bx-4, by-5, bx,   by-2], fill=GOLD_PALE)
    draw.ellipse([bx-3, by-4, bx-1, by-3], fill=(240,230,200))

# ══════════════════════════════════════════════════════════════
# TYPOGRAPHY — precision layout
# ══════════════════════════════════════════════════════════════
def ctext(txt, y, font, color=DARK_OLIVE, ls=0):
    """Centered text with optional letter spacing."""
    if ls == 0:
        bb = draw.textbbox((0,0), txt, font=font)
        tw = bb[2] - bb[0]
        draw.text(((W-tw)//2, y), txt, font=font, fill=color)
    else:
        # Manual letter spacing
        chars = list(txt)
        widths = []
        for ch in chars:
            bb = draw.textbbox((0,0), ch, font=font)
            widths.append(bb[2]-bb[0])
        total = sum(widths) + ls * (len(chars)-1)
        x = (W - total) // 2
        for ch, w in zip(chars, widths):
            draw.text((x, y), ch, font=font, fill=color)
            x += w + ls

# ── Top zone ──────────────────────────────────────────────────
TOP_LINE1 = 106
TOP_LINE2 = TOP_LINE1 + 8

draw.line([(84, TOP_LINE1),   (W-84, TOP_LINE1)],   fill=DARK_OLIVE, width=1)
draw.line([(84, TOP_LINE2),   (W-84, TOP_LINE2)],   fill=GOLD,       width=1)

# Brand header — letter-spaced elegant small caps feeling
ctext("DOĞANIN  EN  SAF  HALİ", 118, font_head, DARK_OLIVE, ls=2)

# Small gold diamond ornaments flanking header
MID_Y = 126
for dx in [-148, 148]:
    x = W//2 + dx
    s = 3
    draw.polygon([(x, MID_Y-s),(x+s, MID_Y),(x, MID_Y+s),(x-s, MID_Y)], fill=GOLD)

# Second divider under header text
draw.line([(84, 140),   (W-84, 140)],   fill=GOLD,       width=1)
draw.line([(84, 148),   (W-84, 148)],   fill=DARK_OLIVE, width=1)

# ── Bottom zone ───────────────────────────────────────────────
BOT_LINE1 = 872
BOT_LINE2 = BOT_LINE1 + 8

draw.line([(84, BOT_LINE1),   (W-84, BOT_LINE1)],   fill=DARK_OLIVE, width=1)
draw.line([(84, BOT_LINE2),   (W-84, BOT_LINE2)],   fill=GOLD,       width=1)

# Primary italic brand name — the hero word
ctext("Zeytinyağı", 886, font_brand, DARK_OLIVE)

# Gold diamond ornaments flanking brand name
for dx in [-168, 168]:
    x = W//2 + dx
    sy = 912
    s  = 3
    draw.polygon([(x, sy-s),(x+s, sy),(x, sy+s),(x-s, sy)], fill=GOLD_MID)

# Fine inner rule
draw.line([(224, 942), (W-224, 942)], fill=GOLD_MID, width=1)

# Secondary info block
ctext("PURE MEDITERRANEAN OLIVE OIL", 950, font_sub, TEXT_DIM, ls=1)
ctext("URLA  ·  TÜRKİYE", 970, font_sub, TEXT_DIM)

# Year mark inside bottom border
draw.line([(224, 994), (W-224, 994)], fill=CREAM_RULE, width=1)
ctext("Est.  MMXXV", 1000, font_tiny, CREAM_RULE)

# ── Save ──────────────────────────────────────────────────────
out = r"c:\Users\burci\OneDrive\Desktop\urla600-ai\olive_post.png"
img.save(out, 'PNG', dpi=(300, 300))
print("Saved: " + out)
