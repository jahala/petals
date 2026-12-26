#!/usr/bin/env python3
"""Which measure sorts the owner's verdicts on colour pairs? The numbers behind
docs/research/telling-colours-apart.md. Run: python3 scripts/research/colours_apart.py"""
import functools
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "petals", "lib"))
from petals.colour import apart, cam16_ucs, linear_to_oklab, rgb, to_linear

CLOSE = [("#FA9074", "#FA88AD"), ("#FA9074", "#EB9F2C"), ("#B7376B", "#BC3D17"), ("#C799F6", "#FAB2F2"),
         ("#E95AB4", "#B1257C"), ("#3FC7CB", "#319ECD"), ("#541026", "#793620"), ("#5C136F", "#541026")]
FIFTH = ["#185ACD", "#309BC8", "#F56F8C", "#46DBCD", "#B8A6F6", "#94208F"]
SIXTH = ["#185ACD", "#319ECD", "#F791A8", "#3FC7CB", "#C799F6", "#8C29A7", "#BEE745", "#4AE9BE", "#868CF3", "#FAB2F2", "#E95AB4", "#B1257C"]
EIGHTH = ["#185ACD", "#2F97DC", "#A5216D", "#3BBDB9", "#C3A6F7", "#5C136F", "#DC7B7F", "#793620", "#9EDE94", "#6BE5FA", "#3923AB", "#DD60CC"]
# Machado, Oliveira and Fernandes 2009, severity 1, on linear sRGB
VISION = {"protan": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
          "deutan": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881))}


def hex_to_oklch(h):
    L, a, b = linear_to_oklab(*(to_linear(c / 255) for c in rgb(h)))
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def _hex_to_lab(h):
    r, g, b = (to_linear(c / 255) for c in rgb(h))
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883

    def f(t):
        return t ** (1 / 3) if t > (6 / 29) ** 3 else t / (3 * (6 / 29) ** 2) + 4 / 29
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def ciede2000(lab1, lab2):
    """CIEDE2000 colour difference of two CIELAB colours (Sharma, Wu and Dalal, 2005)."""
    L1, a1, b1 = lab1
    L2, a2, b2 = lab2
    cbar = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2
    g = 0.5 * (1 - math.sqrt(cbar ** 7 / (cbar ** 7 + 25 ** 7)))
    a1p, a2p = (1 + g) * a1, (1 + g) * a2
    c1p, c2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = 0.0 if a1p == 0 and b1 == 0 else math.degrees(math.atan2(b1, a1p)) % 360
    h2p = 0.0 if a2p == 0 and b2 == 0 else math.degrees(math.atan2(b2, a2p)) % 360
    dlp, dcp = L2 - L1, c2p - c1p
    if c1p * c2p == 0:
        dhp = 0.0
    else:
        dhp = h2p - h1p
        if dhp > 180:
            dhp -= 360
        elif dhp < -180:
            dhp += 360
    dHp = 2 * math.sqrt(c1p * c2p) * math.sin(math.radians(dhp / 2))
    lbarp, cbarp = (L1 + L2) / 2, (c1p + c2p) / 2
    if c1p * c2p == 0:
        hbarp = h1p + h2p
    elif abs(h1p - h2p) <= 180:
        hbarp = (h1p + h2p) / 2
    elif h1p + h2p < 360:
        hbarp = (h1p + h2p + 360) / 2
    else:
        hbarp = (h1p + h2p - 360) / 2
    t = (1 - 0.17 * math.cos(math.radians(hbarp - 30)) + 0.24 * math.cos(math.radians(2 * hbarp))
         + 0.32 * math.cos(math.radians(3 * hbarp + 6)) - 0.20 * math.cos(math.radians(4 * hbarp - 63)))
    dtheta = 30 * math.exp(-(((hbarp - 275) / 25) ** 2))
    rc = 2 * math.sqrt(cbarp ** 7 / (cbarp ** 7 + 25 ** 7))
    sl = 1 + 0.015 * (lbarp - 50) ** 2 / math.sqrt(20 + (lbarp - 50) ** 2)
    sc = 1 + 0.045 * cbarp
    sh = 1 + 0.015 * cbarp * t
    rt = -math.sin(math.radians(2 * dtheta)) * rc
    return math.sqrt((dlp / sl) ** 2 + (dcp / sc) ** 2 + (dHp / sh) ** 2 + rt * (dcp / sc) * (dHp / sh))


def delta_e(h1, h2):
    return ciede2000(_hex_to_lab(h1), _hex_to_lab(h2))


def pairs(colours):
    return [p for p in itertools.combinations(colours, 2) if p not in CLOSE and p[::-1] not in CLOSE]


@functools.lru_cache(None)
def lab(h, vision=None):
    c = [to_linear(v / 255) for v in rgb(h)]
    if vision:
        c = [min(1, max(0, sum(m * v for m, v in zip(row, c)))) for row in VISION[vision]]
    return linear_to_oklab(*c)


@functools.lru_cache(None)
def oklab(a, b, vision=None):
    return 100 * math.dist(lab(a, vision), lab(b, vision))


@functools.lru_cache(None)
def colour_blind(a, b):
    return min(oklab(a, b, v) for v in VISION)


ciede = functools.lru_cache(None)(delta_e)


@functools.lru_cache(None)
def hue_gap(a, b):
    return abs((hex_to_oklch(a)[2] - hex_to_oklch(b)[2] + 180) % 360 - 180)


def frange(a, b, step):
    return [round(a + i * step, 2) for i in range(int((b - a) / step) + 1)]


def main():
    different, held = pairs(FIFTH), [("6", p) for p in pairs(SIXTH)] + [("8", p) for p in pairs(EIGHTH)]
    # the instrument on a known case: colorjs.io gives sRGB red J 46.03, M 81.25, h 27.4, so 59.2 40.8 21.2 here
    print("CAM16-UCS of white and of red:", [[round(v, 1) for v in cam16_ucs(h)] for h in ("#FFFFFF", "#FF0000")])
    print("close %d, apart %d, held back %d" % (len(CLOSE), len(different), len(held)))
    print("%-15s %7s %7s %7s %7s %5s" % ("close", "CIEDE", "CAM16", "OKLab", "blind", "hue"))
    for p in CLOSE + sorted(different, key=lambda p: apart(*p))[:5]:
        print("%s %s %7.1f %7.1f %7.1f %7.1f %5.0f" % (*p, delta_e(*p), apart(*p), oklab(*p), colour_blind(*p), hue_gap(*p)))
    rules = {
        "1 CIEDE2000": [((t,), lambda p, t=t: ciede(*p) >= t) for t in frange(5, 60, 0.5)],
        "2 OKLab": [((t,), lambda p, t=t: oklab(*p) >= t) for t in frange(5, 30, 0.25)],
        "2b CAM16-UCS": [((t,), lambda p, t=t: apart(*p) >= t) for t in frange(5, 60, 0.5)],
        "4b CAM16-UCS + hue": [((t, h), lambda p, t=t, h=h: apart(*p) >= t and hue_gap(*p) >= h) for t in frange(8, 50, 0.5) for h in range(0, 41, 4)],
        "3 worst vision": [((t,), lambda p, t=t: min(oklab(*p), colour_blind(*p)) >= t) for t in frange(2, 30, 0.25)],
        "4 OKLab + hue": [((t, h), lambda p, t=t, h=h: oklab(*p) >= t and hue_gap(*p) >= h) for t in frange(8, 20, 0.5) for h in range(0, 41, 2)],
        "5 + blind": [((t, h, b), lambda p, t=t, h=h, b=b: oklab(*p) >= t and hue_gap(*p) >= h and colour_blind(*p) >= b)
                      for t in frange(10, 18, 0.5) for h in range(0, 31, 4) for b in range(0, 17, 2)],
    }
    for name, settings in rules.items():
        scored = []
        for limit, says in settings:
            wrong = sum(says(p) for p in CLOSE) + sum(not says(p) for p in different)
            scored.append((wrong, sum(not says(p) for _, p in held), limit))
        best = min(s[0] for s in scored)
        kept = [s for s in scored if s[0] == best]
        print("\n%s: fewest wrong of 23: %d, at %d settings; held back called close %d to %d of %d"
              % (name, best, len(kept), min(s[1] for s in kept), max(s[1] for s in kept), len(held)))
        for i, axis in enumerate(zip(*(s[2] for s in kept))):
            print("  limit %d from %s to %s" % (i + 1, min(axis), max(axis)))
        for s in sorted(kept, key=lambda s: s[1])[:3]:
            print("  %s: held back %d" % (s[2], s[1]))
    print("\nthe closest held-back pairs")
    for sheet, p in sorted(held, key=lambda x: apart(*x[1]))[:14]:
        print("%s %s %s %7.1f %7.1f %7.1f %7.1f %5.0f" % (sheet, *p, delta_e(*p), apart(*p), oklab(*p), colour_blind(*p), hue_gap(*p)))
    print("held back with a hue gap under 20:", [(p, round(oklab(*p), 1), round(hue_gap(*p))) for _, p in held if hue_gap(*p) < 20])


if __name__ == "__main__":
    main()
