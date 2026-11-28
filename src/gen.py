"""Generate Sprout Garden art (SVG) for the Notion workspace."""
import pathlib

OUT = pathlib.Path(__file__).parent / "svg"
OUT.mkdir(exist_ok=True)

# palette
CREAM = "#FBF6EA"
SKIN = "#FDEBDC"
LINE = "#4B3A2F"
HOOD = "#9CC48A"
HOOD_D = "#6E9A62"
LEAF = "#7DB36B"
LEAF_D = "#4F8A47"
BLUSH = "#F6A5A0"
GOLD = "#F2C94C"
GOLD_D = "#C99A2E"

STICKER = """
<filter id="sticker" x="-20%" y="-20%" width="140%" height="140%">
  <feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/>
  <feFlood flood-color="#ffffff"/>
  <feComposite in2="d" operator="in" result="w"/>
  <feGaussianBlur in="w" stdDeviation="0.6" result="wb"/>
  <feDropShadow in="wb" dx="0" dy="6" stdDeviation="6" flood-color="#3e5c3a" flood-opacity="0.25" result="s"/>
  <feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>"""


def chibi(eyes="open", mouth="smile", blush=True):
    """Chibi sprite head + tiny body, drawn in a 512 box, centered ~ (256, 250)."""
    if eyes == "open":
        eye = f"""
  <ellipse cx="208" cy="262" rx="19" ry="25" fill="{LINE}"/>
  <ellipse cx="304" cy="262" rx="19" ry="25" fill="{LINE}"/>
  <circle cx="201" cy="252" r="8" fill="#fff"/><circle cx="297" cy="252" r="8" fill="#fff"/>
  <circle cx="214" cy="272" r="4" fill="#fff" opacity=".8"/><circle cx="310" cy="272" r="4" fill="#fff" opacity=".8"/>"""
    elif eyes == "happy":
        eye = f"""
  <path d="M188 268 Q208 244 228 268" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M284 268 Q304 244 324 268" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>"""
    else:  # sleepy
        eye = f"""
  <path d="M188 262 Q208 280 228 262" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M284 262 Q304 280 324 262" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>"""
    mouths = {
        "smile": f'<path d="M240 300 Q256 316 272 300" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>',
        "open": f'<path d="M238 298 Q256 330 274 298 Z" fill="#E86F6F" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>',
        "cat": f'<path d="M236 300 Q246 312 256 300 Q266 312 276 300" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>',
        "o": f'<ellipse cx="256" cy="306" rx="8" ry="10" fill="{LINE}"/>',
    }
    cheeks = f"""
  <ellipse cx="176" cy="300" rx="22" ry="13" fill="{BLUSH}" opacity=".7"/>
  <ellipse cx="336" cy="300" rx="22" ry="13" fill="{BLUSH}" opacity=".7"/>""" if blush else ""
    return f"""
<g>
  <!-- body -->
  <path d="M170 360 Q160 470 210 478 L302 478 Q352 470 342 360 Z" fill="{HOOD}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <path d="M222 400 Q256 420 290 400" fill="none" stroke="{HOOD_D}" stroke-width="6" stroke-linecap="round"/>
  <ellipse cx="214" cy="480" rx="26" ry="14" fill="{HOOD_D}" stroke="{LINE}" stroke-width="6"/>
  <ellipse cx="298" cy="480" rx="26" ry="14" fill="{HOOD_D}" stroke="{LINE}" stroke-width="6"/>
  <!-- leaf ears on hood -->
  <path d="M120 200 Q70 150 92 96 Q150 112 158 176 Z" fill="{LEAF}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <path d="M392 200 Q442 150 420 96 Q362 112 354 176 Z" fill="{LEAF}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <path d="M102 112 Q126 146 140 178" fill="none" stroke="{LEAF_D}" stroke-width="5" stroke-linecap="round"/>
  <path d="M410 112 Q386 146 372 178" fill="none" stroke="{LEAF_D}" stroke-width="5" stroke-linecap="round"/>
  <!-- hood -->
  <circle cx="256" cy="250" r="160" fill="{HOOD}" stroke="{LINE}" stroke-width="7"/>
  <!-- face -->
  <ellipse cx="256" cy="272" rx="128" ry="116" fill="{SKIN}" stroke="{LINE}" stroke-width="6"/>
  <!-- hood rim shading -->
  <path d="M130 250 Q140 150 256 140 Q372 150 382 250" fill="none" stroke="{HOOD_D}" stroke-width="8" stroke-linecap="round" opacity=".55"/>
  <!-- sprout -->
  <path d="M256 92 Q252 70 258 52" fill="none" stroke="{LEAF_D}" stroke-width="8" stroke-linecap="round"/>
  <path d="M257 56 Q222 18 186 40 Q214 74 257 56 Z" fill="{LEAF}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M259 56 Q296 14 334 34 Q306 74 259 56 Z" fill="#A6D38F" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  {eye}
  {cheeks}
  {mouths[mouth]}
</g>"""


# ---------- props (drawn on top of chibi, in front of body) ----------
def p_book():
    return f"""
<g transform="translate(150 360) rotate(-6)">
  <path d="M0 20 Q50 0 106 18 L106 120 Q50 102 0 122 Z" fill="#F7E7C8" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M106 18 Q162 0 212 20 L212 122 Q162 102 106 120 Z" fill="#FFF4DE" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M24 42 Q54 32 86 40 M24 64 Q54 54 86 62 M128 40 Q160 32 190 42 M128 62 Q160 54 190 64" stroke="#C9B38F" stroke-width="5" stroke-linecap="round" fill="none"/>
  <path d="M-8 26 L-8 132 Q50 112 106 130 Q162 112 220 132 L220 26" fill="none" stroke="{LEAF_D}" stroke-width="8" stroke-linejoin="round"/>
</g>"""


def p_gradcap():
    return f"""
<g transform="translate(256 70)">
  <path d="M-70 40 L-70 78 Q0 104 70 78 L70 40 Z" fill="#3F5A3B" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M0 -10 L140 34 L0 78 L-140 34 Z" fill="#4E6E49" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M0 34 L110 54 L110 100" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
  <circle cx="110" cy="108" r="12" fill="{GOLD}" stroke="{LINE}" stroke-width="5"/>
  <circle cx="0" cy="34" r="8" fill="{GOLD}"/>
</g>"""


def p_coin():
    return f"""
<g transform="translate(330 330)">
  <circle cx="60" cy="60" r="70" fill="{GOLD}" stroke="{LINE}" stroke-width="7"/>
  <circle cx="60" cy="60" r="50" fill="none" stroke="{GOLD_D}" stroke-width="6"/>
  <path d="M60 30 Q36 50 60 90 Q84 50 60 30 Z" fill="{LEAF}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M60 40 L60 96" stroke="{LEAF_D}" stroke-width="4" stroke-linecap="round"/>
  <path d="M28 30 Q34 22 44 20" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".8"/>
</g>"""


def p_onigiri():
    return f"""
<g transform="translate(320 330)">
  <path d="M80 0 Q96 0 106 16 L156 108 Q166 132 140 134 L20 134 Q-6 132 4 108 L54 16 Q64 0 80 0 Z" fill="#fff" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <rect x="44" y="82" width="72" height="54" rx="6" fill="#2F3B2E" stroke="{LINE}" stroke-width="6"/>
  <ellipse cx="54" cy="70" rx="9" ry="6" fill="{BLUSH}" opacity=".8"/>
  <ellipse cx="106" cy="70" rx="9" ry="6" fill="{BLUSH}" opacity=".8"/>
  <circle cx="64" cy="56" r="5" fill="{LINE}"/><circle cx="96" cy="56" r="5" fill="{LINE}"/>
  <path d="M74 64 Q80 70 86 64" fill="none" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>
</g>"""


def p_magnifier():
    return f"""
<g transform="translate(320 300) rotate(-20)">
  <rect x="62" y="120" width="30" height="96" rx="14" fill="#B07D52" stroke="{LINE}" stroke-width="7"/>
  <circle cx="76" cy="70" r="66" fill="#DFF1F0" fill-opacity=".85" stroke="{LINE}" stroke-width="8"/>
  <circle cx="76" cy="70" r="52" fill="none" stroke="#9CC9C4" stroke-width="6"/>
  <g stroke="{LEAF_D}" stroke-width="4" fill="none">
    <ellipse cx="76" cy="70" rx="34" ry="12"/>
    <ellipse cx="76" cy="70" rx="34" ry="12" transform="rotate(60 76 70)"/>
    <ellipse cx="76" cy="70" rx="34" ry="12" transform="rotate(-60 76 70)"/>
  </g>
  <circle cx="76" cy="70" r="7" fill="{LEAF_D}"/>
  <path d="M40 40 Q48 30 60 26" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none"/>
</g>"""


def p_laptop():
    return f"""
<g transform="translate(130 350)">
  <path d="M30 0 L222 0 Q234 0 234 12 L234 110 L18 110 L18 12 Q18 0 30 0 Z" fill="#E9EFE4" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <rect x="36" y="16" width="180" height="80" rx="6" fill="#CFE6C4"/>
  <path d="M70 46 L56 58 L70 70 M182 46 L196 58 L182 70 M140 40 L112 78" fill="none" stroke="{LEAF_D}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M-6 110 L258 110 L246 132 L6 132 Z" fill="#C7D3BE" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
</g>"""


def p_briefcase():
    return f"""
<g transform="translate(320 352)">
  <path d="M50 10 Q50 -10 70 -10 L110 -10 Q130 -10 130 10 L130 24 L114 24 L114 8 L66 8 L66 24 L50 24 Z" fill="#8A5E3B" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <rect x="0" y="22" width="180" height="116" rx="16" fill="#B07D52" stroke="{LINE}" stroke-width="7"/>
  <path d="M0 66 L180 66" stroke="{LINE}" stroke-width="6"/>
  <rect x="74" y="54" width="32" height="26" rx="6" fill="{GOLD}" stroke="{LINE}" stroke-width="5"/>
  <path d="M150 34 Q160 30 166 40" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none" opacity=".7"/>
</g>"""


def p_diary():
    return f"""
<g transform="translate(150 350) rotate(-4)">
  <rect x="0" y="0" width="170" height="130" rx="12" fill="#F3B9B2" stroke="{LINE}" stroke-width="7"/>
  <rect x="20" y="14" width="140" height="102" rx="6" fill="#FFF4E8"/>
  <path d="M40 44 L130 44 M40 66 L130 66 M40 88 L100 88" stroke="#E2C9B6" stroke-width="6" stroke-linecap="round"/>
  <path d="M138 -10 L138 40 L150 30 L162 40 L162 -10" fill="{LEAF}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
</g>
<g transform="translate(330 300) rotate(30)">
  <rect x="0" y="0" width="26" height="150" rx="6" fill="{GOLD}" stroke="{LINE}" stroke-width="6"/>
  <path d="M0 150 L13 186 L26 150 Z" fill="#F6E1C3" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M8 172 L13 186 L18 172 Z" fill="{LINE}"/>
  <rect x="0" y="0" width="26" height="22" rx="6" fill="{BLUSH}" stroke="{LINE}" stroke-width="6"/>
</g>"""


def p_check():
    return f"""
<g transform="translate(320 330)">
  <rect x="0" y="0" width="150" height="150" rx="30" fill="#FFF8EC" stroke="{LINE}" stroke-width="7"/>
  <path d="M34 78 L64 108 L118 44" fill="none" stroke="{LEAF_D}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
</g>"""


def p_zzz():
    return f"""
<g fill="none" stroke="{HOOD_D}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M370 70 L404 70 L370 104 L404 104"/>
  <path d="M420 20 L446 20 L420 46 L446 46"/>
</g>
<g transform="translate(140 380)">
  <path d="M0 40 Q116 -10 232 40 L232 100 L0 100 Z" fill="#F7E7C8" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <path d="M20 54 Q116 20 212 54" fill="none" stroke="#E2CDA6" stroke-width="6"/>
</g>"""


def p_wave():
    return f"""
<g transform="translate(372 300) rotate(-25)">
  <ellipse cx="30" cy="40" rx="34" ry="40" fill="{HOOD}" stroke="{LINE}" stroke-width="7"/>
  <circle cx="30" cy="0" r="26" fill="{SKIN}" stroke="{LINE}" stroke-width="6"/>
</g>
<g fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round">
  <path d="M440 230 L466 214"/><path d="M450 270 L480 268"/><path d="M430 196 L444 172"/>
</g>"""


def p_basket():
    return f"""
<g transform="translate(300 350)">
  <path d="M20 20 Q100 -70 180 20" fill="none" stroke="#9A6B43" stroke-width="12" stroke-linecap="round"/>
  <path d="M30 18 Q100 -54 170 18" fill="none" stroke="{LINE}" stroke-width="4" opacity=".4"/>
  <circle cx="64" cy="24" r="26" fill="#E8605C" stroke="{LINE}" stroke-width="6"/>
  <path d="M110 0 Q130 -30 150 0 L148 30 L112 30 Z" fill="{LEAF}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>
  <ellipse cx="120" cy="30" rx="30" ry="18" fill="#F3D27A" stroke="{LINE}" stroke-width="6"/>
  <path d="M0 30 L200 30 L180 130 Q176 140 166 140 L34 140 Q24 140 20 130 Z" fill="#D9A86C" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>
  <path d="M14 64 L186 64 M8 98 L192 98 M60 30 L66 140 M100 30 L100 140 M140 30 L134 140" stroke="#B0844E" stroke-width="5"/>
</g>"""


ICONS = {
    "home": dict(eyes="happy", mouth="open", prop=p_wave),
    "academics": dict(eyes="open", mouth="smile", prop=lambda: p_gradcap() + p_book()),
    "finance": dict(eyes="happy", mouth="cat", prop=p_coin),
    "meals": dict(eyes="open", mouth="open", prop=p_onigiri),
    "grocery": dict(eyes="happy", mouth="smile", prop=p_basket),
    "research": dict(eyes="open", mouth="o", prop=p_magnifier),
    "projects": dict(eyes="open", mouth="cat", prop=p_laptop),
    "career": dict(eyes="open", mouth="smile", prop=p_briefcase),
    "journal": dict(eyes="happy", mouth="smile", prop=p_diary),
    "tasks": dict(eyes="happy", mouth="open", prop=p_check),
    "archive": dict(eyes="sleepy", mouth="smile", prop=p_zzz),
}


def icon_svg(name, spec):
    # gradcap must sit above the sprout; draw the head first then props
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="-20 -20 552 552">
<defs>{STICKER}</defs>
<g filter="url(#sticker)">
{chibi(spec['eyes'], spec['mouth'])}
{spec['prop']()}
</g>
</svg>"""


# ---------- covers ----------
def flowers(seed, n, ymin, ymax, w):
    import random
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(ymin, ymax)
        s = r.uniform(0.6, 1.3)
        col = r.choice(["#FFFFFF", "#FFFFFF", "#F9C6C2", "#FBE3A6"])
        petals = "".join(
            f'<circle cx="{6*__import__("math").cos(k*1.2566):.1f}" cy="{6*__import__("math").sin(k*1.2566):.1f}" r="5" fill="{col}"/>'
            for k in range(5))
        out.append(f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})" opacity=".95">{petals}<circle r="3.5" fill="#F2C94C"/></g>')
    return "".join(out)


def grass(seed, n, ymin, ymax, w, color):
    import random
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(ymin, ymax)
        h = r.uniform(10, 22)
        out.append(f'<path d="M{x:.0f} {y:.0f} q-3 -{h*.6:.0f} -6 -{h:.0f} M{x:.0f} {y:.0f} q3 -{h*.6:.0f} 7 -{h*.9:.0f}" stroke="{color}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>')
    return "".join(out)


def leaves(seed, n, w, h):
    import random
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(40, h * .55)
        a = r.uniform(0, 360)
        s = r.uniform(.6, 1.2)
        c = r.choice(["#8DBF7A", "#A9D292", "#6FA463"])
        out.append(f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})" d="M0 0 Q14 -14 28 0 Q14 14 0 0 Z" fill="{c}" opacity=".85"/>')
    return "".join(out)


def cloud(x, y, s):
    return f"""<g transform="translate({x} {y}) scale({s})" fill="#FFFFFF" opacity=".92">
  <ellipse cx="0" cy="0" rx="70" ry="34"/><ellipse cx="50" cy="-22" rx="52" ry="40"/>
  <ellipse cx="104" cy="-4" rx="56" ry="34"/><ellipse cx="54" cy="12" rx="90" ry="24"/></g>"""


def tree(x, y, s, c1="#5E9156", c2="#77AB69"):
    return f"""<g transform="translate({x} {y}) scale({s})">
  <rect x="-7" y="-10" width="14" height="46" rx="5" fill="#8A6648"/>
  <circle cx="0" cy="-46" r="40" fill="{c1}"/><circle cx="-24" cy="-26" r="28" fill="{c1}"/>
  <circle cx="24" cy="-24" r="30" fill="{c1}"/><circle cx="-6" cy="-58" r="24" fill="{c2}"/>
  <circle cx="-14" cy="-40" r="10" fill="#9AC98A" opacity=".7"/></g>"""


SCENES = {
    # name: (sky top, sky bottom, sun color, scene props, chibi icon to place)
    "home": ("#DDEFD6", "#FBF4E2", "#FFF1C7", "wave"),
    "academics": ("#D7EBDF", "#F7F3E6", "#FFF5D6", "books"),
    "finance": ("#E3EFD2", "#FBF3DF", "#FFE9A8", "coins"),
    "meals": ("#E2F0D9", "#FDF1E2", "#FFE7C2", "picnic"),
    "research": ("#B9D6CF", "#E9F1E4", "#F7F3D9", "stars"),
    "projects": ("#D5E9D2", "#F6F2E4", "#FFF1C7", "lantern"),
    "career": ("#DCEBDD", "#FAF3E6", "#FFEBC2", "path"),
    "journal": ("#E8EEDC", "#FBF2EA", "#FDE1D7", "petals"),
}


def scene_extra(kind, W, H):
    if kind == "books":
        return f"""<g transform="translate(1290 395)">
  <rect x="0" y="0" width="120" height="24" rx="5" fill="#E9A99F" stroke="{LINE}" stroke-width="4"/>
  <rect x="10" y="-24" width="104" height="24" rx="5" fill="#9CC48A" stroke="{LINE}" stroke-width="4"/>
  <rect x="-4" y="-48" width="116" height="24" rx="5" fill="#F3D27A" stroke="{LINE}" stroke-width="4"/>
  <path d="M60 -48 Q58 -70 64 -84" stroke="{LEAF_D}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M64 -82 Q50 -100 36 -90 Q48 -76 64 -82 Z" fill="{LEAF}"/><path d="M64 -82 Q80 -102 96 -92 Q82 -76 64 -82 Z" fill="#A6D38F"/></g>"""
    if kind == "coins":
        return "".join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="26" ry="10" fill="{GOLD_D}"/><ellipse cx="0" cy="-6" rx="26" ry="10" fill="{GOLD}" stroke="{LINE}" stroke-width="3"/></g>'
                       for x, y in [(1300, 420), (1300, 408), (1300, 396), (1300, 384), (1350, 425), (1350, 413), (1260, 428)])
    if kind == "picnic":
        return f"""<g transform="translate(1220 380)">
  <path d="M0 40 L200 10 L240 70 L30 110 Z" fill="#F4B6AE" stroke="#E08C83" stroke-width="3"/>
  <path d="M50 32 L80 102 M100 25 L130 95 M150 18 L180 86 M14 62 L214 30 M22 86 L226 52" stroke="#FFFFFF" stroke-width="10" opacity=".55"/>
  <path d="M120 10 Q132 -10 144 10 L170 54 Q176 66 162 66 L102 66 Q88 66 94 54 Z" fill="#fff" stroke="{LINE}" stroke-width="4"/>
  <rect x="112" y="40" width="40" height="27" rx="3" fill="#2F3B2E"/>
  <circle cx="60" cy="48" r="16" fill="#E8605C" stroke="{LINE}" stroke-width="3"/></g>"""
    if kind == "stars":
        import random
        r = random.Random(7)
        return "".join(f'<path transform="translate({r.uniform(0,W):.0f} {r.uniform(20,220):.0f}) scale({r.uniform(.5,1.2):.2f})" d="M0 -10 L3 -3 L10 0 L3 3 L0 10 L-3 3 L-10 0 L-3 -3 Z" fill="#FFF8D6" opacity=".9"/>' for _ in range(40))
    if kind == "lantern":
        return "".join(f'<g transform="translate({x} {y})"><path d="M0 -40 L0 0" stroke="#7A6A55" stroke-width="2"/><ellipse cx="0" cy="18" rx="16" ry="20" fill="#FFD98A" opacity=".95"/><ellipse cx="0" cy="18" rx="26" ry="30" fill="#FFE9A8" opacity=".25"/></g>'
                       for x, y in [(300, 120), (520, 90), (1250, 110), (1480, 80)])
    if kind == "path":
        return f'<path d="M820 600 Q880 470 960 420 Q1030 380 1100 360" fill="none" stroke="#EADBB8" stroke-width="40" stroke-linecap="round" opacity=".9"/>'
    if kind == "petals":
        import random
        r = random.Random(3)
        return "".join(f'<ellipse transform="translate({r.uniform(0,W):.0f} {r.uniform(40,400):.0f}) rotate({r.uniform(0,180):.0f})" rx="9" ry="5" fill="#F7C1C0" opacity=".85"/>' for _ in range(45))
    return ""


def cover_svg(name):
    W, H = 1800, 600
    top, bot, sun, kind = SCENES[name]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>
  <radialGradient id="sun"><stop offset="0" stop-color="{sun}"/><stop offset=".55" stop-color="{sun}" stop-opacity=".6"/><stop offset="1" stop-color="{sun}" stop-opacity="0"/></radialGradient>
  <filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .2  0 0 0 .09 0"/></filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
  <filter id="wash" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="18"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="1480" cy="150" r="190" fill="url(#sun)"/>
{cloud(240, 120, 1.0)}{cloud(760, 80, .7)}{cloud(1120, 170, .85)}{cloud(1600, 90, .6)}
{scene_extra(kind, W, H) if kind in ("stars", "lantern") else ""}
<g filter="url(#wash)">
  <path d="M0 330 Q200 250 420 300 T860 280 T1300 300 T1800 250 L1860 660 L-60 660 Z" fill="#CFE3BF"/>
  <path d="M0 380 Q260 300 520 360 T1040 340 T1500 360 T1800 330 L1860 660 L-60 660 Z" fill="#AFCF9D"/>
</g>
{tree(140, 330, .9)}{tree(230, 345, .7, "#6A9C5F", "#86B877")}{tree(1650, 300, .85)}{tree(1560, 330, .65, "#6A9C5F", "#86B877")}
<g filter="url(#wash)">
  <path d="M0 450 Q300 380 640 430 Q900 470 1180 420 Q1500 370 1800 430 L1860 660 L-60 660 Z" fill="#8DBA7E"/>
  <path d="M0 520 Q360 470 760 510 Q1160 550 1800 500 L1860 660 L-60 660 Z" fill="#6F9E63"/>
</g>
{grass(1, 140, 440, 600, W, "#4F7F47")}
{flowers(2, 70, 450, 590, W)}
{leaves(5, 18, W, H)}
{scene_extra(kind, W, H) if kind not in ("stars", "lantern") else ""}
<image href="ICON_{name}.png" x="760" y="250" width="280" height="280"/>
<rect width="{W}" height="{H}" filter="url(#paper)" opacity=".9"/>
</svg>"""


if __name__ == "__main__":
    for n, s in ICONS.items():
        (OUT / f"icon_{n}.svg").write_text(icon_svg(n, s))
    for n in SCENES:
        (OUT / f"cover_{n}.svg").write_text(cover_svg(n))
    print("ok")
