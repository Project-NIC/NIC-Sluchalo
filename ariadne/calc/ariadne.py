"""Ariadné — the principle, rough: the rods, their front, the converter, the depth, the place.

Assumed (not from a sheet unless a source is named):
- a rod: ferrite, 8 mm across, 60 mm long, initial permeability ~1000; the winding over 80 % of
  it, wire 0.2 mm; its own capacitance ~20 pF.
- the converter's class: 24 bit, ±4.096 V full scale, ~112 dB dynamic range at 200 kS/s
  (TI SBASAM0B rev. B, front page), so ~23 nV/√Hz at its input.
- the front's own noise ~4 nV/√Hz (a low-noise amplifier's class).
- a reading's narrow filter: 0.1 s, so 10 Hz of noise bandwidth.
- a tracer's current goes out on one conductor and back far away: one current, its field falling
  as 1/r. The mains' current goes and comes back in one cable, 5 mm apart: a pair, its field
  falling as 1/r².
    python3 ariadne.py > ariadne.out
"""
import math
MU0 = 4e-7 * math.pi
D, LEN, MUI = 0.008, 0.060, 1000.0
m = LEN / D
ND = (math.log(2 * m) - 1) / m ** 2                 # a long cylinder's demagnetising factor
MUR = MUI / (1 + ND * (MUI - 1))                    # the rod's own permeability
AREA = math.pi * D ** 2 / 4
CSELF, WIRE, RHO = 20e-12, 0.2e-3, 1.72e-8
FS, DR, ODR = 4.096, 112, 200e3
ADC_N = (FS / math.sqrt(2)) / 10 ** (DR / 20) / math.sqrt(ODR / 2)
EN_FRONT, BW = 4e-9, 10.0


def b_one(i, r):
    return MU0 * i / (2 * math.pi * r)


def b_pair(i, r, a=0.005):
    return MU0 * i * a / (2 * math.pi * r ** 2)


def coil(n):
    ind = MU0 * MUR * n ** 2 * AREA / (0.8 * LEN)
    return ind, 1 / (2 * math.pi * math.sqrt(ind * CSELF)), RHO * n * math.pi * (D + WIRE) / (math.pi * WIRE ** 2 / 4)


def volts(n, f, b):
    return 2 * math.pi * f * n * AREA * MUR * b


STRONG = [("a tracer, 1 A at 130 kHz, 2 cm", 130e3, b_one(1, 0.02)),
          ("a tracer, 1 A at 33 kHz, 2 cm", 33e3, b_one(1, 0.02)),
          ("the mains, 16 A, 1 cm", 50, b_pair(16, 0.01))]
WEAK = [("a tracer, 5 mA at 33 kHz, 1 m", 33e3, b_one(0.005, 1)),
        ("a tracer, 5 mA at 512 Hz, 1 m", 512, b_one(0.005, 1)),
        ("the mains, 1 A, 30 cm", 50, b_pair(1, 0.3))]
SCHEMES = [("150 turns, the front x1 flat", 150, lambda f: 1.0),
           ("300 turns, the front x10 to 1 kHz, falling as 1/f above", 300, lambda f: 10.0 * min(1, 1e3 / f))]

print(f"== the rod: 8 x 60 mm, its own permeability {MUR:.1f} (demagnetising factor {ND:.4f})")
for n in (150, 300):
    ind, f0, r = coil(n)
    print(f"  {n} turns: {ind*1e3:.2f} mH, resonance ~{f0/1e3:.0f} kHz, {r:.1f} ohm; "
          f"{volts(n, 1, 1e-9)*1e9:.2f} nV per nT per Hz")
print(f"  the converter's noise ~{ADC_N*1e9:.0f} nV/sqrt(Hz); the front's {EN_FRONT*1e9:.0f}")

for name, n, g in SCHEMES:
    print(f"\n== {name}")
    for lab, f, b in STRONG:
        pk = volts(n, f, b) * g(f) * math.sqrt(2)
        print(f"  {lab:34s} {b*1e9:10.1f} nT -> {pk:7.3f} V peak at the converter, "
              f"{pk/FS*100:5.1f} % of full scale")
    for lab, f, b in WEAK:
        v = volts(n, f, b)
        noise = math.sqrt((EN_FRONT * g(f)) ** 2 + ADC_N ** 2) / g(f) * math.sqrt(BW)
        print(f"  {lab:34s} {b*1e9:10.3f} nT -> {v*1e9:9.1f} nV at the rod, "
              f"{20*math.log10(v/noise):5.1f} dB over the noise in 0.1 s")

print("\n== the depth from one place: the two level rods' ratio R, d = s / (R - 1) for one current")
print("   (the error if the two rods differ by 1 %; and if the field is a pair's, falling as 1/r^2)")
for s in (0.20, 0.25, 0.30):
    row = []
    for d in (0.05, 0.1, 0.3, 0.5, 1.0):
        rr = (d + s) / d
        e1 = rr / (rr - 1) * 0.01
        rp = ((d + s) / d) ** 2
        ep = (s / (rp - 1)) / d - 1
        row.append(f"{d*100:3.0f} cm: {e1*100:4.1f} %, pair {ep*100:+4.0f} %")
    print(f"  s {s*100:.0f} cm | " + " | ".join(row))

print("\n== the place: a tilt of the tool moves the upright field's zero by d x tan(tilt)")
for t in (1, 2, 5, 10):
    print(f"  {t:2d} deg: {math.tan(math.radians(t))*100:4.1f} % of the depth")

print("\n== the copper near a rod: copper's skin depth")
for f in (50, 33e3, 130e3):
    print(f"  {f/1e3:7.2f} kHz: {math.sqrt(2*1.72e-8/(2*math.pi*f*MU0))*1e3:.2f} mm")

print("\n== steel round a cable (a conduit, a stud): skin depth and what 1.5 mm lets through")
print("   (mild steel: resistivity ~1.4e-7 ohm m; its permeability at weak fields ~100-1000, so rough)")
for f in (512, 1e3, 8e3, 33e3, 130e3):
    row = []
    for mur in (100, 1000):
        dl = math.sqrt(2 * 1.4e-7 / (2 * math.pi * f * MU0 * mur))
        row.append(f"mu {mur:4d}: {dl*1e3:5.2f} mm, {-8.686*1.5e-3/dl:6.0f} dB")
    print(f"  {f/1e3:7.3f} kHz | " + " | ".join(row))

print("\n== the rod's size: what a turn gets, area x own permeability, against 8 x 60 mm")
ref = AREA * MUR
for dd in (0.006, 0.008, 0.010):
    row = []
    for ll in (0.040, 0.060, 0.080, 0.100, 0.140):
        mm = ll / dd; nd = (math.log(2 * mm) - 1) / mm ** 2
        mur = MUI / (1 + nd * (MUI - 1))
        row.append(f"{ll*1000:3.0f} mm: x{math.pi*dd**2/4*mur/ref:4.2f}")
    print(f"  {dd*1000:2.0f} mm across | " + " | ".join(row))

print("\n== a level rod over a shallow cable sees the field's average along it, not the middle's")
print("   (a uniform average, rough; known, so taken into the depth's sum)")
for ll in (0.060, 0.100, 0.140):
    row = []
    for d in (0.02, 0.05, 0.10, 0.30):
        row.append(f"{d*100:3.0f} cm: {2*d/ll*math.atan(ll/(2*d))*100:3.0f} %")
    print(f"  {ll*1000:3.0f} mm | " + " | ".join(row))

print("\n== the rod into a virtual short (a transimpedance front, a fully differential amplifier):")
print("   its current is the field itself above R / (2 pi L); the front's own noise ~3.3 nV/sqrt(Hz)")
EN_T = 3.3e-9
def tia(n, dd, ll, rf):
    mm = ll / dd; nd = (math.log(2 * mm) - 1) / mm ** 2; mur = MUI / (1 + nd * (MUI - 1))
    ar = math.pi * dd ** 2 / 4
    ind = MU0 * mur * n ** 2 * ar / (0.8 * ll); r = RHO * n * math.pi * (dd + WIRE) / (math.pi * WIRE ** 2 / 4)
    print(f"  rod {dd*1000:.0f} x {ll*1000:.0f} mm, {n} turns: {ind*1e3:.2f} mH, {r:.1f} ohm, "
          f"flat in field above {r/(2*math.pi*ind):.0f} Hz; Rf {rf:.0f} ohm")
    for lab, f, b in STRONG + WEAK:
        e = 2 * math.pi * f * n * ar * mur * b; z = abs(complex(r, 2 * math.pi * f * ind))
        out = e / z * rf
        noise = math.sqrt((EN_T * (1 + rf / z)) ** 2 + ADC_N ** 2 + 4 * 1.380649e-23 * 300 * rf) * math.sqrt(BW)
        tag = f"{out*math.sqrt(2)/FS*100:5.1f} % of full scale" if b > 1e-7 else f"{20*math.log10(out/noise):5.1f} dB over the noise in 0.1 s"
        print(f"    {lab:34s} {tag}")
tia(300, 0.008, 0.060, 400)
tia(200, 0.010, 0.100, 200)

print("\n== a calibration loop in the Báze's box, ~20 cm over the upper rod and ~45 cm over the lower")
print("   (a small loop's field falls about as the distance cubed)")
up, lo = 0.20, 0.45
print(f"  the two level rods see fields {(lo/up)**3:.1f} times apart; a 1 mm shift moves the upper's "
      f"by {3*0.001/up*100:.1f} %")

print("\n== one current or a pair, told by a sweep across the cable, with no depth and no place known:")
print("   the field's turn from its direction over the cable, against its size there")
print("   (one current: |B| = cos(turn); a pair, any way it lies: |B| = cos^2(turn / 2))")
for t in (20, 40, 60, 80):
    c = math.cos(math.radians(t))
    print(f"  turned {t:2d} deg: one current {c*100:3.0f} %, a pair {math.cos(math.radians(t/2))**2*100:3.0f} %")

print("\n== why a peak spreads and a null does not: one current at depth d, the tool x to the side")
print("   (the level field's size against its value over the cable; the upright to the level, x / d)")
for d in (0.02, 0.5, 1.0):
    row = []
    for x in (0.02, 0.10, 0.50, 1.00):
        row.append(f"{x*100:3.0f} cm: {d/math.hypot(x, d)*100:3.0f} %, x/d {x/d:5.2f}")
    print(f"  depth {d*100:3.0f} cm | " + " | ".join(row))

print("\n== the material hardly matters: a 10 x 100 mm rod's own permeability against its ferrite's")
for mui in (500, 800, 1000, 2000):
    mm = 0.100 / 0.010; nd = (math.log(2 * mm) - 1) / mm ** 2
    print(f"  initial {mui:4d}: the rod's own {mui/(1+nd*(mui-1)):5.1f}")

print("\n== the link to the Báze: one UART at 4 Mbit/s, half the RK3576's highest (its datasheet Rev 1.6, 1.2.13)")
raw = 4 * 512e3 * 24
print(f"  the four rods raw: {raw/1e6:.1f} Mbit/s — stays in the head")
for t_s, bits in ((0.05, 24), (0.1, 16)):
    b = 4 * 512e3 * t_s * bits / 8
    print(f"  a snippet of {t_s*1000:.0f} ms at {bits} bit: {b/1e3:.0f} kB in the head's RAM (564 kB), sent in {b*8/4e6*1.25:.1f} s with framing")
b = 4 * 1024e3 * 0.05 * 24 / 8
print(f"  sparking, 50 ms at 1024 kS/s and 24 bit: {b/1e3:.0f} kB, over the RAM: in the PSRAM, sent in {b*8/4e6*1.25:.1f} s")
print(f"  the results, ~100 B 20 times a second: {100*20*8/1e3:.0f} kbit/s")

print("\n== the head's supply from the port's 3.3 V (rough)")
# 5 V analog: the converter's AVDD1 with its buffers <= 32 mA and the REF6041 1.1 mA (the figures a
# design of the same front quotes from SBASAM0B), eight THS4551 at ~1.92 mA plus their swing ~2.5 mA a channel
i5 = 0.032 + 0.0011 + 8 * 0.00192 + 4 * 0.0025
p_boost = 5.4 * i5 / 0.85
# 1.8 V digital: the H723 at 300 MHz ~71 mA typical (ST DS13313 Rev 5, Table 21), its peripherals ~20 mA,
# the converter's IOVDD <= 5 mA
i18 = 0.071 + 0.020 + 0.005
print(f"  5.0 V analog {i5*1e3:.0f} mA -> the boost to 5.4 V draws {p_boost/3.3*1e3:.0f} mA at 3.3 V")
print(f"  1.8 V digital {i18*1e3:.0f} mA through an LDO, {i18*1.5*1e3:.0f} mW lost in it")
print(f"  in all ~{(p_boost/3.3+i18)*1e3:.0f} mA from the port, {(p_boost+i18*3.3):.2f} W")

print("\n== two lengths of Ariadné: the Talíře s apart; the depth's error if the two level rods differ by 1 %")
print("   (one current; d = s / (R - 1))")
for s, tag in ((0.10, "the wall, 10 cm"), (0.25, "as drawn, 25 cm"), (0.75, "the ground, a 1 m rod, 75 cm")):
    row = []
    for d in (0.02, 0.05, 0.3, 1.0, 2.0, 3.0):
        rr = (d + s) / d
        row.append(f"{d*100:3.0f} cm {rr/(rr-1)*1:4.1f} %")
    print(f"  {tag:28s} | " + " | ".join(row))
print("\n== a bigger rod for the long one: 10 x 200 mm against 10 x 100 mm, and a tracer's 5 mA far off")
mm1, mm2 = 10, 20
g = []
for mm, l in ((mm1, 0.100), (mm2, 0.200)):
    nd = (math.log(2 * mm) - 1) / mm ** 2; mur = MUI / (1 + nd * (MUI - 1)); g.append(math.pi * 0.01 ** 2 / 4 * mur)
print(f"  10 x 200 mm gets x{g[1]/g[0]:.2f} ({20*math.log10(g[1]/g[0]):.1f} dB) a turn")
BASE = 58.6   # the 10 x 100 mm rod's figure above, its transimpedance front, 5 mA at 33 kHz, 1 m
for d in (1.0, 2.0, 3.0):
    print(f"  5 mA at {d:.0f} m: {20*math.log10(1/d):5.1f} dB against 1 m — with 10 x 100 mm ~{BASE+20*math.log10(1/d):.0f} dB over the noise, with 10 x 200 mm ~{BASE+20*math.log10(1/d)+20*math.log10(g[1]/g[0]):.0f} dB")

print("\n== a sonde in a plastic pipe: a magnetic dipole along the pipe (a thought)")
# Along the pipe, the level field of a dipole at depth d is (2x^2 - d^2)/r^5: zero at x = +-d/sqrt(2),
# so the depth is the distance between the two nulls over sqrt(2). Its field falls as 1/r^3.
print(f"  the nulls stand {math.sqrt(2):.3f} d apart: the depth is their distance x {1/math.sqrt(2):.3f}")
print(f"  1/r^3: at 2 m {60*math.log10(1/2):5.1f} dB, at 3 m {60*math.log10(1/3):5.1f} dB against 1 m")
for s, tag in ((0.10, "the wall, 10 cm"), (0.25, "as drawn, 25 cm")):
    row = []
    for d in (0.3, 1.0, 2.0, 3.0):
        rr = ((d + s) / d) ** 3
        d2 = s / ((rr * 1.01) ** (1 / 3) - 1)
        row.append(f"{d*100:3.0f} cm {abs(d2-d)/d*100:4.1f} %")
    print(f"  depth by the two level rods, d = s/(R^(1/3) - 1), rods 1 % apart, {tag:16s} | " + " | ".join(row))
print("  why not the water itself: tap water ~500 uS/cm in a 32 mm PE pipe (assumed)")
rho, ri, ro = 20.0, 13.1e-3, 16e-3
rw = rho / (math.pi * ri ** 2); cw = 2 * math.pi * 2.3 * 8.854e-12 / math.log(ro / ri)
print(f"    the water column {rw/1e3:.0f} kohm a metre; the wall {cw*1e9:.2f} nF a metre to the soil")
for f in (100, 975, 8025, 33025):
    import cmath
    a = cmath.sqrt(rw * 1j * 2 * math.pi * f * cw).real * 8.686
    print(f"    {f:6d} Hz: {a:5.2f} dB a metre, 60 dB lost after {60/a:5.1f} m")
