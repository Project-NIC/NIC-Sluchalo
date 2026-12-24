"""The Báze's main board in the box: does everything find its place? Draws ../board.svg.

Seen from the front, the side of the head; millimetres, the origin in the box's middle, x to the
right, y up. The box is 245 x 122 mm outside (../README.md), its wall taken as 3 mm. The places are
a plan for the drawing, not the drawing itself.
Sources:
  the display         164.90 x 100.00 mm; its flex 80.18 mm long, 20.5 mm wide at its end, there
                      67.05 to 87.55 mm from the panel's left edge (Riverdi, RVT70HSMNWN00 Rev 1.0)
  the module          68 x 50 mm, holes 64 x 46 mm, its parts 1.8 + 0.2 mm high above, 1.5 mm under
                      it (Forlinx's manual V1.6, 2.3); P1 to P4 by the photograph of its underside
                      (2.1), about: their exact places are in Forlinx's DXF
  the connectors      their sheets, the sizes in ../HARDWARE.md
  round the chips     zones for the small parts, by estimate
  the antennas        at least 5 mm from metal (Molex, AS-2111400100, 6.1)
Run: python3 board.py > board.out
"""
import os
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../board.svg")

INNER = (-119.5, 119.5, -58, 58)                   # the box inside
DISPLAY = (-82.45, 82.45, -50, 50)                 # behind the board
OUTLINE = [(-108, -57), (55.5, -57), (55.5, 57), (48, 57), (48, 46), (-84, 46), (-84, 57),
           (-92, 57), (-92, -9), (-108, -9)]
SLOT = (-6.5, 16.8, 3.5, 7.0)                      # the display's flex comes through here
CELL = (57.5, 119.5, -57.5, 57.5)
STRIP = (-118.5, -93.5, -5, 57)                    # the cameras' strip (face.py)
PLUG = (-119.5, -110, -45, -21)                    # the charging connector and its small board
HOLES = [(-88, 53.5), (51.8, 53.5), (52, -53.5), (-22, -53.5), (-104, -53.5)]     # M3
ANTENNAS = {"Wi-Fi, Bluetooth": (0, 50, 57.5, 58), "the radio": (-50, -12, 57.5, 58)}
SHEET = (-82, 17, -56, 14)                         # the aluminium over the module
SOCKETS = {"P4": (-75.6, -4), "P2": (-75.6, -38), "P3": (-32.4, -4), "P1": (-32.4, -38)}


def at(name, x, y, w, h, high, way=""):
    """A part by its middle, its size and its height; way: where its cable comes from."""
    return name, (x - w / 2, x + w / 2, y - h / 2, y + h / 2), high, way


PARTS = [
    at("the module", -54, -21, 50, 68, 5.1),
    at("J4 display", 5.15, -1.95, 24.4, 6.1, 2.0, "up"),
    at("J7 camera", -88.1, 33, 6.8, 22, 2.5, "left"),
    at("J12", -88.4, 13.2, 6.1, 15.4, 2.0, "left"),
    at("J13", -88.4, -1.9, 6.1, 12.4, 2.0, "left"),
    at("J3 charging", -104.4, -33, 6.1, 14.4, 2.0, "left"),
    at("J19", -100, -12.6, 9.4, 6.1, 2.0, "up"),
    at("J20", 52.4, -31, 6.1, 9.4, 2.0, "right"),
    at("J5 heads", -70.6, 42.4, 24.4, 6.1, 2.0, "down"),
    at("J6 rail", -47.2, 42.4, 19.4, 6.1, 2.0, "down"),
    at("J16 B", -27.8, 42.4, 16.4, 6.1, 2.0, "down"),
    at("J15 A", -9.9, 42.4, 16.4, 6.1, 2.0, "down"),
    at("J17 C", 8.0, 42.4, 16.4, 6.1, 2.0, "down"),
    at("J18 D", -46, 18.5, 16.4, 6.1, 2.0, "up"),
    at("J14 camera", -68, 18.5, 22, 6.8, 2.5, "up"),
    at("S31", 29, 35.75, 18, 20.5, 3.2),
    at("J9", 44, 42.5, 4.3, 6, 3.0),
    at("J1 cell", 48, 19, 12.7, 12.2, 8.8, "up"),
    at("J8 knock", 24, -48, 9.7, 9.9, 5.6, "right"),
    at("BZ1", 44, -44, 12, 12, 3.0),
    at("U22 5.2 V", -20, 21, 16, 13, 3.0),
    at("U23 3.3 V", -2, 21, 16, 13, 2.2),
    at("U20 charger", 30, 10, 20, 18, 3.1),
    at("F1, U24", 49, 1, 10, 18, 1.5),
    at("U30, U31", 30, -13, 18, 16, 3.0),
    at("U44-U49", -60, 30.5, 22, 7, 1.2),
    at("U60-U67", -20, 32.3, 28, 7, 1.2),
]
# room for a cable before its connector: nothing over 1.3 mm high there
CABLE = {"up": (0, 0, 0, 8), "down": (0, 0, 8, 0), "left": (9, 0, 0, 0), "right": (0, 8, 0, 0)}


def hit(a, b, m=0.0):
    return a[0] < b[1] + m and b[0] < a[1] + m and a[2] < b[3] + m and b[2] < a[3] + m


def inside(x, y):
    odd = False
    for (x0, y0), (x1, y1) in zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            odd = not odd
    return odd


def check():
    bad = []
    post = lambda hx, hy: (hx - 3, hx + 3, hy - 3, hy + 3)
    for i, (n, r, _, way) in enumerate(PARTS):
        e = 0.01
        if not all(inside(x, y) for x in (r[0] + e, r[1] - e) for y in (r[2] + e, r[3] - e)):
            bad.append(f"{n} over the edge")
        if hit(r, SLOT):
            bad.append(f"{n} on the slot")
        bad += [f"{n} against {m}" for m, q, _, _ in PARTS[i + 1:] if hit(r, q, 0.8)]
        bad += [f"{n} on the hole {h}" for h in HOLES if hit(r, post(*h))]
        if way:
            d = CABLE[way]
            f = (r[0] - d[0], r[1] + d[1], r[2] - d[2], r[3] + d[3])
            bad += [f"the cable of {n} over {m}" for m, q, high, _ in PARTS
                    if m != n and high > 1.3 and hit(f, q)]
    metal = [("the cell", CELL), ("the display", DISPLAY)] + [(m, q) for m, q, _, _ in PARTS]
    for n, a in ANTENNAS.items():
        bad += [f"the antenna, {n}, within 5 mm of {m}" for m, q in metal if hit(a, q, 5.0)]
    bad += [f"the post {h} under the display" for h in HOLES if hit(post(*h), DISPLAY)]
    return bad


def main():
    ring = list(zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1]))
    area = abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in ring)) / 200
    used = sum((r[1] - r[0]) * (r[3] - r[2]) for _, r, _, _ in PARTS) / 100
    print("== the board: 147.5 x 103 mm, with its ears 114 mm high, under the strip 163.5 mm wide")
    print(f"  {area:.0f} cm2, its large parts take {used:.0f} cm2")
    # round the panel's edge, up behind it, through the slot, back down, 2 mm to J4, 4 mm in it
    need = 9.5 + 50 + (SLOT[2] + SLOT[3]) / 2 + 7.2 + 2 + 4
    print(f"== the display's flex: {need:.1f} mm of its 80.2")
    print("== the depth behind the display, 3 mm of it free")
    print(f"  the board, the module, 1 mm of pad and 1.5 mm of aluminium: {3 + 1.6 + 5.1 + 2.5:.1f}")
    print(f"  J1: {3 + 1.6 + 8.8:.1f}; the cell's bay: 12")
    print("== the antennas on the top wall: 12 mm from the board, 8 mm from the display")
    bad = check()
    print("== collisions:", "; ".join(bad) or "none")
    open(OUT, "w", encoding="utf-8").write(svg())
    return 1 if bad else 0


def svg():
    s, w, h = 5, 250, 126
    fx, fy = (lambda x: (x + w / 2) * s), (lambda y: (h / 2 - y) * s)

    def rect(r, look):
        return (f'<rect x="{fx(r[0]):.1f}" y="{fy(r[3]):.1f}" width="{(r[1] - r[0]) * s:.1f}"'
                f' height="{(r[3] - r[2]) * s:.1f}" {look}/>')

    def text(r, t, size=13, look=""):
        cx, cy = fx((r[0] + r[1]) / 2), fy((r[2] + r[3]) / 2)
        turn = r[1] - r[0] < 10.5 and r[3] - r[2] > r[1] - r[0] and len(t) > 3
        spin = f' transform="rotate(-90 {cx:.1f} {cy:.1f})"' if turn else ""
        return (f'<text x="{cx:.1f}" y="{cy + size / 3:.1f}" text-anchor="middle"'
                f' font-size="{size}"{spin}{look}>{t}</text>')

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w * s} {h * s}"'
         ' font-family="sans-serif">',
         f'<rect width="{w * s}" height="{h * s}" fill="#fff"/>',
         rect(INNER, 'fill="#f4f4f2" stroke="#555" stroke-width="3"'),
         rect(CELL, 'fill="#cfe0f5" stroke="#345"'), text(CELL, "the cell", 16),
         rect(STRIP, 'fill="#fbe6c8" stroke="#a70"'), text(STRIP, "the cameras' strip", 14),
         rect(PLUG, 'fill="#ddd" stroke="#555"'), text(PLUG, "charging"),
         '<polygon points="' + " ".join(f"{fx(x):.1f},{fy(y):.1f}" for x, y in OUTLINE)
         + '" fill="#d6ecd4" stroke="#262" stroke-width="2"/>',
         rect(DISPLAY, 'fill="none" stroke="#888" stroke-dasharray="8 6"')]
    for n, r, _, _ in PARTS:
        o += [rect(r, 'fill="#fff" stroke="#222"'), text(r, n)]
    for n, (x, y) in SOCKETS.items():
        r = (x - 1.7, x + 1.7, y - 11.1, y + 11.1)
        o += [rect(r, 'fill="#ddd" stroke="#555"'), text(r, n, 12)]
    o += [rect(SLOT, 'fill="#fff" stroke="#262"'),
          text((-35, 0, -45, -41), "the aluminium sheet", 12, ' fill="#567"'),
          rect(SHEET, 'fill="#b9c4cc" fill-opacity="0.3" stroke="#567" stroke-dasharray="3 3"')]
    o += [f'<circle cx="{fx(x):.1f}" cy="{fy(y):.1f}" r="{1.6 * s:.0f}" fill="#fff"'
          ' stroke="#262"/>' for x, y in HOLES]
    for n, a in ANTENNAS.items():
        o += [rect((a[0], a[1], 56.6, 58), 'fill="#c33"'),
              text((a[0], a[1], 50.5, 54.5), n, 13, ' fill="#c33"')]
    return "\n".join(o + ["</svg>"]) + "\n"


if __name__ == "__main__":
    sys.exit(main())
