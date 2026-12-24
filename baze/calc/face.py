"""The Báze's front: the cameras' strip beside each head, and what a camera beside the sound's axis
would cost Netopýr.

The box is 245 x 122 mm (../README.md); its wall is taken as 3 mm, the box not being drawn yet.
Every head is centred on the box. Lengths in mm, from the box's middle.
Sources:
  the camera's board  25 x 24 mm, Arducam B0033 (the OV5647 on a Raspberry Pi camera's outline)
  the thermal camera  13 x 13 x 8 mm, InfiRay's product page of the Tiny1-C
  the rangefinder     16.57 x 17.03 mm, Meskernel's parameter table of the LDL-S
  Ucho's propeller    18 cm across (../../netopyr/calc/ucho18.csv); its spot 64 cm at 10 m
                      (../../netopyr/calc/spiral8.out)
  Rys's row           antennas of 38.5 x 12.7 mm, 10 mm apart, the axis half a pitch from Předseda
                      (../../rys/calc/rows.py, "Předseda + 9 staggered, axis at their edge")
Run: python3 face.py > face.out
"""
import math

BOX_W, BOX_H, WALL, GAP = 245.0, 122.0, 3.0, 4.0
SIDE = BOX_W / 2 - WALL                        # the inside of the side wall
STRIP = [("the camera's board", 25.0, 24.0), ("the thermal camera", 13.0, 13.0),
         ("the rangefinder", 16.57, 17.03)]
R_UCHO = 90.0
ANT_L, ANT_W, PITCH = 38.5, 12.7, 22.7


def ucho_edge(lo, hi):
    """How far the propeller reaches to the side between the heights lo and hi."""
    y = 0.0 if lo <= 0 <= hi else min(abs(lo), abs(hi))
    return math.sqrt(R_UCHO ** 2 - y ** 2) if y < R_UCHO else 0.0


def main():
    top = BOX_H / 2 - WALL - 1
    height = sum(h for _, _, h in STRIP) + GAP * (len(STRIP) - 1)
    print(f"== the strip: {max(w for _, w, _ in STRIP):.0f} x {height:.0f} mm, its parts {GAP:.0f} mm"
          f" apart, from the top of the box down")
    print("== beside Ucho, the propeller of 18 cm")
    y = top
    for name, w, h in STRIP:
        lo, hi = y - h, y
        room = SIDE - ucho_edge(lo, hi)
        print(f"  {name:20s} {w:5.1f} mm wide, {lo:5.1f} to {hi:5.1f} mm above the middle:"
              f" {room:4.1f} mm of room, {'fits' if room >= w else 'DOES NOT FIT'}")
        y = lo - GAP
    print(f"  below them {y + GAP + BOX_H / 2 - WALL:.0f} mm of the side stay free")
    right = PITCH * 5 + ANT_W / 2 - PITCH / 2
    left = PITCH / 2 + ANT_L / 2
    print("== beside Rys's row")
    print(f"  the antennas reach {left:.1f} mm to Předseda's side and {right:.1f} mm to the other:"
          f" {SIDE - left:.0f} and {SIDE - right:.0f} mm of room")
    b = SIDE - 1 - STRIP[0][1] / 2             # the strip's camera from the middle
    print(f"== the strip's camera stands {b:.0f} mm beside the sound's axis")
    for d, at in ((3.0, 5.0), (5.0, 3.0), (10.0, 5.0)):
        off = b * abs(1 - d / at) / 10
        print(f"  a leak at {d:4.0f} m, the rangefinder's dot on something at {at:.0f} m: its spot"
              f" {off:4.1f} cm beside its place ({64 * d / 10:3.0f} cm across)")
    print("  through the propeller's middle: 0 cm at any distance")


if __name__ == "__main__":
    main()
