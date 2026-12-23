"""Original line drawings used as project cover plates. No logos or third-party imagery."""
import math

W, H = 640, 360
GOLD, LINE, FAINT = "#B69A63", "#8995A3", "#2F4159"


def _l(x1, y1, x2, y2, c=LINE, w=1.2, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {extra}/>'


def _c(x, y, r, c=LINE, w=1.2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'


def _r(x, y, w_, h, c=LINE, w=1.2):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w_:.1f}" height="{h:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'


def _p(d, c=LINE, w=1.2):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'


def caterpillar():
    """Crawler track and drive wheels."""
    o = [_l(40, 282, 600, 282, GOLD)]
    for r in (78, 64):
        o.append(_p(f"M170 {204-r} L470 {204-r} A{r} {r} 0 0 1 470 {204+r} L170 {204+r} A{r} {r} 0 0 1 170 {204-r} Z", w=1.4))
    for x in range(170, 471, 20):
        o += [_l(x, 126, x, 140), _l(x, 268, x, 282)]
    for k in range(1, 9):
        a = math.pi / 2 + math.pi * k / 9
        for cx, s in ((170, 1), (470, -1)):
            o.append(_l(cx + s*64*math.cos(a), 204 - 64*math.sin(a), cx + s*78*math.cos(a), 204 - 78*math.sin(a)))
    for cx in (170, 470):
        o += [_c(cx, 204, 48, GOLD), _c(cx, 204, 14)]
        for k in range(6):
            a = math.pi * k / 3
            o.append(_l(cx + 14*math.cos(a), 204 + 14*math.sin(a), cx + 48*math.cos(a), 204 + 48*math.sin(a)))
    for x in (260, 320, 380):
        o += [_c(x, 244, 18), _c(x, 244, 5)]
    o += [_p("M150 96 L280 96 L312 58 L396 58 L412 96 L500 96", GOLD)]
    return o


def microsoft():
    """Server racks on a floor grid."""
    o = []
    for i in range(-6, 7):
        o.append(_l(320 + i*26, 250, 320 + i*85, 360, FAINT))
    for y in (250, 268, 294, 330):
        o.append(_l(0, y, 640, y, FAINT))
    for i in range(6):
        x = 92 + i*78
        top = 70 if i in (2, 3) else 100
        o.append(_r(x, top, 58, 250-top, GOLD if i == 3 else LINE))
        for y in range(top + 12, 244, 14):
            o += [_l(x+8, y, x+38, y), _c(x+48, y, 1.6, GOLD)]
    return o


def jpmorgan():
    """Two rate curves and the spread between them."""
    o = [_l(70, 40, 70, 310), _l(70, 310, 600, 310)]
    for x in range(110, 600, 40):
        top = 250 - 165*(1-math.exp(-(x-70)/170))
        low = 290 - 120*(1-math.exp(-(x-70)/230))
        o.append(_l(x, top, x, low, FAINT, 6))
    for base, amp, k, c in ((250, 165, 170, GOLD), (290, 120, 230, LINE)):
        d = "M" + " L".join(f"{x} {base-amp*(1-math.exp(-(x-70)/k)):.1f}" for x in range(70, 601, 10))
        o.append(_p(d, c, 1.8))
    return o


def walmart():
    """Store shelving bays."""
    o = []
    for bay in range(4):
        x = 66 + bay*130
        o.append(_r(x, 62, 118, 236))
        for row in range(4):
            y = 62 + (row+1)*59
            o.append(_l(x, y, x+118, y))
            cx, n = x + 8, 0
            while cx < x + 96:
                wd = 12 + ((bay*7 + row*5 + n*11) % 14)
                ht = 22 + ((bay*3 + row*13 + n*5) % 24)
                o.append(_r(cx, y-ht, wd, ht, GOLD if (bay, row) == (1, 2) else LINE, 1))
                cx += wd + 5
                n += 1
    o.append(_l(40, 298, 600, 298, GOLD))
    return o


def exxonmobil():
    """Distillation columns and pipework."""
    o = [_l(40, 310, 600, 310, GOLD)]
    for x, top, w_ in ((130, 50, 66), (290, 110, 54), (440, 80, 82)):
        o.append(_p(f"M{x} 310 V{top+22} Q{x} {top} {x+w_/2} {top} Q{x+w_} {top} {x+w_} {top+22} V310", w=1.4))
        for y in range(top+40, 300, 26):
            o.append(_l(x, y, x+w_, y, FAINT, 1.5))
    o += [_p("M163 50 V30 H258 V150 H290", GOLD), _p("M344 190 H392 V130 H440", GOLD),
          _p("M522 110 H566 V310"), _p("M196 250 H290"), _p("M344 270 H440")]
    return o


def nextera():
    """Wind turbines and a transmission line."""
    o = [_l(30, 310, 610, 310)]
    for x, y, r in ((160, 130, 92), (300, 178, 62)):
        o += [_p(f"M{x-7} 310 L{x-2} {y} L{x+2} {y} L{x+7} 310"), _c(x, y, 6, GOLD)]
        for k in range(3):
            a = -math.pi/2 + k*2*math.pi/3 + .2
            tx, ty = x + r*math.cos(a), y + r*math.sin(a)
            o.append(_p(f"M{x} {y} Q{x+r*.45*math.cos(a+.28):.1f} {y+r*.45*math.sin(a+.28):.1f} {tx:.1f} {ty:.1f} L{x} {y}", GOLD))
    for x in (430, 540):
        o += [_p(f"M{x-28} 310 L{x} 110 L{x+28} 310"), _l(x-34, 140, x+34, 140), _l(x-26, 172, x+26, 172)]
        for y in (180, 215, 250):
            w1, w2 = (y-110)*.14, (y+35-110)*.14
            o += [_l(x-w1, y, x+w2, y+35, FAINT), _l(x+w1, y, x-w2, y+35, FAINT)]
    for y in (140, 172):
        o.append(_p(f"M340 {y+40} Q390 {y+34} 404 {y} M464 {y} Q485 {y+30} 506 {y} M574 {y} Q600 {y+25} 640 {y+28}", GOLD, 1))
    return o


def generic():
    """Plain fallback for a company without its own drawing."""
    return [_l(70, 310, 600, 310, GOLD)] + [_r(100 + i*85, 270 - i*32, 48, 40 + i*32) for i in range(6)]


PLATES = {"caterpillar": caterpillar, "microsoft": microsoft, "jpmorgan-chase": jpmorgan,
          "walmart": walmart, "exxonmobil": exxonmobil, "nextera-energy": nextera}


def plate(slug, label):
    grid = "".join(_l(x, 0, x, H, "#1D2B40", 1) for x in range(40, W, 40))
    grid += "".join(_l(0, y, W, y, "#1D2B40", 1) for y in range(40, H, 40))
    return (f'<svg class="plate" viewBox="0 0 {W} {H}" role="img" aria-label="Line drawing: {label}" '
            f'preserveAspectRatio="xMidYMid slice"><rect width="{W}" height="{H}" fill="#101B2B"/>{grid}'
            f'{"".join(PLATES.get(slug, generic)())}</svg>')
