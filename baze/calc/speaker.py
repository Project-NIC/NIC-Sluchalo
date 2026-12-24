"""A speaker on the Báze — its magnetic field at the heads' coils, rough (for a thought).

A dynamic speaker's voice coil carries the sound's current: a magnetic dipole in the very band
where Jezevec and Klubok listen. What it puts into their windings, against their noise.

Assumed (not from a sheet unless named):
- the speaker: 8 ohm, 1 W at the most, 0.1 W for ordinary listening (Same Sky CMS-2039-128SP
  rev. 1.01: 8 ohm, 1.2 W rated, 83 dB at 1 W and 50 cm, Fo 1 kHz). Its voice coil is not in its
  sheet: the wire's length l 0.4-0.9 m (Bl / B of such a speaker), the coil's diameter d
  6-10 mm. A coil of wire length l on a diameter d has the moment m = l d I / 4, whatever its
  turns.
- the iron round the coil (the pole piece, the frame) is left out: it may change the field
  several times either way — to be measured with a search coil.
- a dipole's field: on its axis mu0 m / (2 pi r^3) (taken here, the worst), beside it a half.
- Jezevec's listening winding and its noise from jezevec.py, Klubok's rod (150 turns, the front
  x1) and its noise from ariadne.py — both in 0.1 s.
- a tone df away from a measured tone, through a plain average of T = 0.1 s: 1 / (pi df T);
  a window takes it down further.
- the amplifier's carrier: MAX98357A, 330 kHz, spread +-20 kHz (19-6779 Rev 7); its first
  harmonic at the most (2 / pi) x 3.7 V into the coil's ~30 uH (assumed).
- the piezo beeper instead: no magnet and no coil; what is left is the current in its wires,
  5.2 V over the 1 kohm across it, round a loop of ~1 cm2 (assumed).
    python3 speaker.py > speaker.out
"""
import contextlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for sub in ("jezevec", "ariadne"):
    sys.path.insert(0, os.path.join(HERE, "..", "..", sub, "calc"))
with contextlib.redirect_stdout(io.StringIO()):
    import ariadne
    import jezevec

MU0 = 4e-7 * math.pi
R_SPK, T_AVG = 8.0, 0.1
COILS = [("small", 0.4, 0.006), ("middle", 0.65, 0.008), ("large", 0.9, 0.010)]


def moment(l, d, i):
    return l * d * i / 4


def b_axis(m, r):
    return MU0 * m / (2 * math.pi * r ** 3)


def db(x):
    return 20 * math.log10(x)


def v_jez(f, b):
    return 2 * math.pi * f * jezevec.N * math.pi * jezevec.A ** 2 * b


N_KLU = math.sqrt(ariadne.EN_FRONT ** 2 + ariadne.ADC_N ** 2) * math.sqrt(ariadne.BW)

print("== the voice coil as a dipole: its field on the axis, pT r.m.s.")
for p in (1.0, 0.1):
    i = math.sqrt(p / R_SPK)
    print(f"  {p:.1f} W ({i*1e3:.0f} mA)")
    for name, l, d in COILS:
        m = moment(l, d, i)
        row = " | ".join(f"{r:.1f} m {b_axis(m, r)*1e12:9.1f}" for r in (0.1, 0.7, 1.0, 1.3))
        print(f"    {name:6s} coil, {m*1e6:5.0f} uA m2: {row}")

print("\n== Jezevec, Tlapa 1.0 m and 1.3 m from the speaker: the tone ON a measured tone,")
print("   dB over the preamplifier's noise in 0.1 s (the middle coil)")
for p in (1.0, 0.1):
    m = moment(0.65, 0.008, math.sqrt(p / R_SPK))
    for r in (1.0, 1.3):
        row = " | ".join(f"{f/1e3:.1f} kHz {db(v_jez(f, b_axis(m, r)) / jezevec.noise_front):5.1f}"
                         for f in (500, 1e3, 2e3, 4e3))
        print(f"  {p:.1f} W, {r:.1f} m: {row}")
print("   for scale, a coin at 30 cm is 17-20 dB over that noise (jezevec.out)")

print("\n== Klubok, the lower rods 0.7 m and 1.0 m from the speaker: the tone ON a followed")
print("   frequency, dB over the noise in 0.1 s (150 turns, the front x1; the middle coil)")
for p in (1.0, 0.1):
    m = moment(0.65, 0.008, math.sqrt(p / R_SPK))
    for r in (0.7, 1.0):
        row = " | ".join(f"{f/1e3:.2f} kHz {db(ariadne.volts(150, f, b_axis(m, r)) / N_KLU):5.1f}"
                         for f in (512, 1e3, 3e3))
        print(f"  {p:.1f} W, {r:.1f} m: {row}")

print("\n== the tone kept df away from a measured tone: what a 0.1 s average leaves of it")
for df in (50, 100, 250, 500):
    print(f"  {df:3d} Hz away: {db(1 / (math.pi * df * T_AVG)):6.1f} dB")

print("\n== the amplifier's carrier at Tlapa, 1.0 m (the middle coil)")
i_c = (2 / math.pi) * 3.7 / (2 * math.pi * 330e3 * 30e-6) / math.sqrt(2)
b_c = b_axis(moment(0.65, 0.008, i_c), 1.0)
v_c = v_jez(330e3, b_c)
print(f"  {i_c*1e3:.0f} mA r.m.s. at 330 kHz: {b_c*1e12:.1f} pT, {v_c*1e6:.1f} uV in the winding,")
print(f"  spread over 40 kHz: {v_c/math.sqrt(40e3)*1e9:.0f} nV/sqrt(Hz) round 330 kHz against the")
print(f"  preamplifier's {jezevec.EN*1e9:.1f}; 202 kHz above the top tone — the front's filter's.")

print("\n== the piezo beeper instead: its wires' loop as a dipole, on a measured tone at 1.0 m")
m_p = (5.2 / 1e3) * 1e-4
for f in (2e3, 4e3):
    print(f"  {m_p*1e6:.2f} uA m2, {b_axis(m_p, 1.0)*1e15:.0f} fT: at {f/1e3:.0f} kHz "
          f"{db(v_jez(f, b_axis(m_p, 1.0)) / jezevec.noise_front):5.1f} dB against Jezevec's noise")
