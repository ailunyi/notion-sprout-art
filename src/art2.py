"""Sprout Garden v2: character-free botanical badge icons + painted landscape covers."""
import math
import pathlib
import random

import gen
from gen import LINE, LEAF, LEAF_D, GOLD, GOLD_D, BLUSH

OUT = pathlib.Path(__file__).parent / "svg2"
OUT.mkdir(exist_ok=True)

INK = "#3E5440"  # softer outline for objects


def soft(svg):
    """Swap the cartoon outline colour for a softer ink."""
    return svg.replace(LINE, INK)


def place(inner, cx, cy, s):
    """Center content whose bbox center is (cx, cy) onto the 512 badge."""
    return f'<g transform="translate(256 262) scale({s}) translate({-cx} {-cy})">{soft(inner)}</g>'


def sprig(x, y, rot, s=1.0, c=LEAF):
    return f"""<g transform="translate({x} {y}) rotate({rot}) scale({s})" opacity=".9">
  <path d="M0 0 Q4 -60 0 -120" stroke="{LEAF_D}" stroke-width="5" fill="none" stroke-linecap="round"/>
  {''.join(f'<path transform="translate(0 {-20 - i*24}) rotate({-40 if i%2 else 40})" d="M0 0 Q16 -18 34 -6 Q16 10 0 0 Z" fill="{c}"/>' for i in range(4))}
</g>"""


def badge(content, tint="#E7F1DC", edge="#C6DDB3"):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<defs>
  <radialGradient id="bg" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#FBF8EE"/><stop offset=".55" stop-color="{tint}"/><stop offset="1" stop-color="{edge}"/></radialGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .3  0 0 0 0 .2  0 0 0 .10 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
  <clipPath id="c"><circle cx="256" cy="256" r="236"/></clipPath>
</defs>
<circle cx="256" cy="256" r="244" fill="#FBF6EA"/>
<circle cx="256" cy="256" r="236" fill="url(#bg)"/>
<g clip-path="url(#c)">
  <path d="M0 420 Q130 370 256 400 T512 380 L512 512 L0 512 Z" fill="#B9D6A6" opacity=".55"/>
  <path d="M0 460 Q160 420 300 450 T512 440 L512 512 L0 512 Z" fill="#9CC48A" opacity=".55"/>
  {sprig(92, 430, -28, 1.05)}{sprig(420, 430, 28, 1.05, "#A6D38F")}
  {content}
  <circle cx="256" cy="256" r="236" filter="url(#grain)" fill="#000"/>
</g>
<circle cx="256" cy="256" r="236" fill="none" stroke="#7FA872" stroke-width="5"/>
<circle cx="256" cy="256" r="222" fill="none" stroke="#FBF6EA" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round" opacity=".9"/>
</svg>"""


# ---------- new centered objects ----------
def pot():
    return f"""<g stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
  <path d="M256 300 Q250 220 262 150" fill="none" stroke="{LEAF_D}" stroke-width="9"/>
  <path d="M260 196 Q196 128 132 168 Q186 230 260 196 Z" fill="{LEAF}"/>
  <path d="M262 160 Q320 86 392 116 Q340 192 262 160 Z" fill="#A6D38F"/>
  <path d="M258 236 Q306 206 344 236 Q300 262 258 236 Z" fill="{LEAF}"/>
  <path d="M168 170 Q200 182 238 196 M300 132 Q330 124 360 120" fill="none" stroke="{LEAF_D}" stroke-width="4"/>
  <path d="M170 296 L342 296 L320 410 Q316 424 302 424 L210 424 Q196 424 192 410 Z" fill="#D98E6A"/>
  <rect x="158" y="282" width="196" height="38" rx="10" fill="#E8A383"/>
  <ellipse cx="256" cy="286" rx="84" ry="10" fill="#6B4A36" stroke="none"/>
</g>
<path d="M214 350 Q256 368 298 350" stroke="#F2C1A6" stroke-width="6" fill="none" stroke-linecap="round"/>"""


def books():
    return f"""<g stroke="{INK}" stroke-width="7" stroke-linejoin="round">
  <rect x="136" y="356" width="246" height="56" rx="10" fill="#E9A99F"/>
  <rect x="150" y="300" width="220" height="56" rx="10" fill="#9CC48A"/>
  <rect x="124" y="244" width="236" height="56" rx="10" fill="#F3D27A"/>
  <path d="M152 356 L152 412 M168 300 L168 356 M142 244 L142 300" stroke="#FBF6EA" stroke-width="6"/>
  <path d="M250 244 Q246 200 254 168" fill="none" stroke="{LEAF_D}" stroke-width="8" stroke-linecap="round"/>
  <path d="M254 176 Q214 134 172 154 Q206 196 254 176 Z" fill="{LEAF}"/>
  <path d="M255 172 Q296 128 340 146 Q306 192 255 172 Z" fill="#A6D38F"/>
</g>
<path d="M200 266 L300 266 M214 322 L320 322 M190 378 L320 378" stroke="#FBF6EA" stroke-width="5" stroke-linecap="round" opacity=".8"/>"""


def bowl():
    return f"""<g stroke-linecap="round" fill="none" stroke="#C9D8C0" stroke-width="7" opacity=".9">
  <path d="M206 186 Q190 160 206 136 Q222 112 206 88"/><path d="M256 176 Q240 150 256 126 Q272 102 256 78"/><path d="M306 186 Q290 160 306 136 Q322 112 306 88"/>
</g>
<g stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
  <path d="M156 256 Q148 200 256 196 Q364 200 356 256 Z" fill="#FFFDF6"/>
  <path d="M120 256 L392 256 Q384 352 300 380 L212 380 Q128 352 120 256 Z" fill="#8FB9A8"/>
  <path d="M206 380 L306 380 L296 404 L216 404 Z" fill="#6E9A8A"/>
  <path d="M330 120 L420 250 M354 108 L436 236" stroke="#B07D52" stroke-width="10"/>
</g>
<path d="M150 300 Q256 330 362 300" stroke="#FBF6EA" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>
<path d="M232 214 Q250 196 270 212 Q252 228 232 214 Z" fill="{LEAF}"/>
<ellipse cx="290" cy="226" rx="16" ry="10" fill="#F4B6AE"/>"""


def crate():
    return f"""<g stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
  <path d="M190 200 Q170 150 196 120 Q224 152 214 204 Z" fill="{LEAF}"/>
  <path d="M300 204 Q330 150 360 150 Q358 196 318 214 Z" fill="#A6D38F"/>
  <path d="M244 200 Q250 140 286 124 Q296 176 266 206 Z" fill="#8DBF7A"/>
  <rect x="136" y="206" width="240" height="190" rx="14" fill="#C99A6B"/>
  <path d="M136 268 L376 268 M136 332 L376 332" stroke="#A97B50"/>
  <rect x="136" y="206" width="240" height="190" rx="14" fill="none"/>
  <rect x="216" y="286" width="80" height="30" rx="6" fill="#F3E3C3"/>
</g>"""


def coins():
    return f"""<g stroke="{INK}" stroke-width="6">
  {''.join(f'<ellipse cx="190" cy="{400 - i*26}" rx="70" ry="22" fill="{GOLD}"/><path d="M120 {400 - i*26} L120 {412 - i*26} Q190 {440 - i*26} 260 {412 - i*26} L260 {400 - i*26}" fill="{GOLD_D}"/>' for i in range(4))}
</g>
<g transform="translate(326 286)">{soft(f'''<circle r="96" fill="{GOLD}" stroke="{LINE}" stroke-width="7"/>
  <circle r="72" fill="none" stroke="{GOLD_D}" stroke-width="6"/>
  <path d="M0 -44 Q-32 -14 0 46 Q32 -14 0 -44 Z" fill="{LEAF}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M0 -30 L0 56" stroke="{LEAF_D}" stroke-width="4" stroke-linecap="round"/>
  <path d="M-52 -50 Q-40 -64 -22 -70" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none" opacity=".8"/>''')}</g>
<path d="M190 300 Q186 262 194 236" stroke="{LEAF_D}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M194 244 Q166 214 136 230 Q160 260 194 244 Z" fill="{LEAF}" stroke="{INK}" stroke-width="5"/>
<path d="M195 240 Q222 208 254 222 Q230 254 195 240 Z" fill="#A6D38F" stroke="{INK}" stroke-width="5"/>"""


ICONS = {
    "home": pot(),
    "academics": books(),
    "finance": coins(),
    "meals": bowl(),
    "grocery": place(gen.p_basket(), 400, 385, 1.45),
    "research": place(gen.p_magnifier(), 429, 377, 1.35),
    "projects": place(gen.p_laptop(), 256, 416, 1.3),
    "career": place(gen.p_briefcase(), 410, 410, 1.45),
    "journal": place(gen.p_diary(), 250, 392, 1.4),
    "tasks": place(gen.p_check(), 395, 405, 1.45),
    "archive": crate(),
}


# ---------- covers: painted landscapes ----------
def cumulus(x, y, s, seed):
    r = random.Random(seed)
    puffs = []
    for i in range(9):
        px = r.uniform(-140, 140)
        py = -abs(r.gauss(0, 34)) - (60 - abs(px) * .35)
        pr = r.uniform(38, 70) * (1 - abs(px) / 260)
        puffs.append((px, py, pr))
    body = "".join(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{pr:.0f}"/>' for px, py, pr in puffs)
    return f"""<g transform="translate({x} {y}) scale({s})">
  <g fill="#D9E3E6" transform="translate(6 10)">{body}<ellipse cx="0" cy="0" rx="170" ry="30"/></g>
  <g fill="url(#cloud)">{body}<ellipse cx="0" cy="-4" rx="168" ry="28"/></g>
</g>"""


def big_tree(x, y, s):
    r = random.Random(11)
    blobs = "".join(
        f'<circle cx="{r.uniform(-120,120):.0f}" cy="{r.uniform(-230,-90):.0f}" r="{r.uniform(46,78):.0f}" fill="{c}"/>'
        for c in ["#4F7F47", "#5E9156", "#5E9156", "#6FA463", "#4F7F47", "#77AB69", "#5E9156", "#6FA463", "#86B877", "#77AB69", "#5E9156", "#86B877"])
    hi = "".join(f'<circle cx="{r.uniform(-90,60):.0f}" cy="{r.uniform(-240,-150):.0f}" r="{r.uniform(18,32):.0f}" fill="#A9D292" opacity=".55"/>' for _ in range(7))
    return f"""<g transform="translate({x} {y}) scale({s})">
  <ellipse cx="10" cy="4" rx="150" ry="18" fill="#4F7F47" opacity=".35"/>
  <path d="M-16 0 Q-10 -70 -30 -130 M16 0 Q12 -80 40 -140 M0 0 L0 -120" stroke="#6B4E37" stroke-width="22" stroke-linecap="round" fill="none"/>
  <path d="M-18 4 Q0 -10 18 4 L10 -110 L-10 -110 Z" fill="#6B4E37"/>
  {blobs}{hi}
</g>"""


def rays(cx, cy):
    return "".join(
        f'<path d="M{cx} {cy} L{cx + 1400*math.cos(a):.0f} {cy + 1400*math.sin(a):.0f} L{cx + 1400*math.cos(a+.05):.0f} {cy + 1400*math.sin(a+.05):.0f} Z" fill="#FFF8DC" opacity=".16"/>'
        for a in [1.9, 2.15, 2.4, 2.65, 2.85])


SCENES = {
    # sky top, sky bottom, sun, far mountain, extra
    "home": ("#CFE6E0", "#FBF3DC", "#FFF1C7", "#B7D0C6", None),
    "academics": ("#CBE3DE", "#F7F1E1", "#FFF5D6", "#B2CCC4", "books"),
    "finance": ("#D9E9CF", "#FBF0D6", "#FFE29A", "#BFD3B8", "coins"),
    "meals": ("#D6EADD", "#FDEEDB", "#FFE2B8", "#BCD3C3", "picnic"),
    "research": ("#9FC1C0", "#E3EDE2", "#F7F3D9", "#8FB0AC", "stars"),
    "projects": ("#C9E1D6", "#F6EFDD", "#FFEBB8", "#B3CCC0", "lantern"),
    "career": ("#CFE3DA", "#FAF0DE", "#FFE6B8", "#B5CEC2", "path"),
    "journal": ("#DDE7DA", "#FBEFE6", "#FDDCD2", "#C3D3C2", "petals"),
}


def cover(name):
    W, H = 1800, 600
    top, bot, sun, mtn, kind = SCENES[name]
    ex = gen.scene_extra(kind, W, H) if kind else ""
    back_ex = ex if kind in ("stars", "lantern") else ""
    front_ex = "" if kind in ("stars", "lantern") else ex
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>
  <linearGradient id="cloud" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#FBFBF6"/><stop offset="1" stop-color="#E6ECEA"/></linearGradient>
  <radialGradient id="sun"><stop offset="0" stop-color="{sun}"/><stop offset=".5" stop-color="{sun}" stop-opacity=".55"/><stop offset="1" stop-color="{sun}" stop-opacity="0"/></radialGradient>
  <linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C5DDB2"/><stop offset="1" stop-color="#A9CB98"/></linearGradient>
  <linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CC48A"/><stop offset="1" stop-color="#7FAE72"/></linearGradient>
  <linearGradient id="hill3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7BA96D"/><stop offset="1" stop-color="#5C8C55"/></linearGradient>
  <filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .2  0 0 0 .08 0"/></filter>
  <filter id="wash" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".01 .035" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="16"/></filter>
  <filter id="blur"><feGaussianBlur stdDeviation="2.5"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="1420" cy="140" r="240" fill="url(#sun)"/>
{rays(1420, 140)}
{cumulus(330, 190, 1.15, 1)}{cumulus(980, 150, .8, 2)}{cumulus(1640, 230, .7, 3)}
{back_ex}
<g filter="url(#blur)" opacity=".85">
  <path d="M-60 330 L120 250 L240 300 L420 190 L600 290 L760 230 L980 300 L1160 210 L1360 290 L1520 240 L1700 300 L1860 260 L1860 420 L-60 420 Z" fill="{mtn}"/>
</g>
<g filter="url(#wash)">
  <path d="M-60 360 Q200 290 440 330 T900 310 T1360 330 T1860 290 L1860 660 L-60 660 Z" fill="url(#hill1)"/>
</g>
{gen.tree(300, 345, .8, "#6A9C5F", "#86B877")}{gen.tree(1180, 335, .7, "#6A9C5F", "#86B877")}{gen.tree(1250, 345, .55, "#7AAE6C", "#93C384")}
<g filter="url(#wash)">
  <path d="M-60 430 Q320 360 700 410 Q980 450 1260 400 Q1560 350 1860 410 L1860 660 L-60 660 Z" fill="url(#hill2)"/>
</g>
{big_tree(560, 420, 1.0)}
<g filter="url(#wash)">
  <path d="M-60 510 Q380 460 820 500 Q1220 540 1860 490 L1860 660 L-60 660 Z" fill="url(#hill3)"/>
</g>
{gen.grass(1, 170, 430, 600, W, "#4A7843")}
{gen.flowers(2, 80, 450, 592, W)}
{gen.leaves(5, 14, W, H)}
{front_ex}
<rect width="{W}" height="{H}" filter="url(#paper)" opacity=".9"/>
</svg>"""


if __name__ == "__main__":
    tints = {"finance": ("#F4EED6", "#E3D7A8"), "meals": ("#F3EBDD", "#E0CFB4"), "research": ("#E2EFEC", "#B9D3CF"),
             "journal": ("#F5E9E4", "#E4CCC4"), "career": ("#F0E9DD", "#D8C7AC"), "archive": ("#EEEBE3", "#D2CBBB")}
    for n, c in ICONS.items():
        t, e = tints.get(n, ("#E7F1DC", "#C6DDB3"))
        (OUT / f"icon_{n}.svg").write_text(badge(c, t, e))
    for n in SCENES:
        (OUT / f"cover_{n}.svg").write_text(cover(n))
    print("ok")
