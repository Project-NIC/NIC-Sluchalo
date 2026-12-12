"""Iljič — rough sums for its two halves: the plate (voltage) and the coil (current).

The plate: its output at a 10 pF feedback is NIC-Sluchalo's calc/iljic_amp.out (a cable 3 cm deep);
scaled here to the one fixed 47 pF, and set against everything that makes noise at the output,
in a 0.1 s narrow filter (10 Hz):
- the DC path, one resistor R across the 47 pF: its own noise sqrt(4kTR), shaped by R and C_f;
- the amplifier's voltage noise times the noise gain, with the plate, its trace and the input
  together 20 pF (assumed in iljic_amp.py, not from a sheet). The LMP7721's 1/f corner is
  fitted to its sheet's 8 nV at 400 Hz and 7 nV at 1 kHz (TI SNOSAW6E, 2.5 V table), the
  TLV9062's to its 16 nV at 1 kHz and 10 nV broadband (TI SBOS839N);
- the amplifier's current noise through the feedback. The sheets give it at 1 kHz only
  (LMP7721 10 fA, TLV9062 23 fA): the worst case holds that figure flat down to 50 Hz, the best
  case is the shot noise of the input bias (3 fA, 0.5 pA);
- the converter: the processor's own, 77 dB single ended at 3.6 MS/s over 3.3 V (ST DS13313
  Rev 5, Table 82), or the ADS127L14, 7.33 uV r.m.s. with the wideband filter at 200 kS/s, -3 dB
  at 87.48 kHz (TI SBASAM0B, Tables 6-1 and 7-2), the plate on two channels averaged.
The coil: a small ferrite into a differential transimpedance input on a THS4551, ~3.3 nV/sqrt(Hz)
(TI SBOS778D); its noise referred to the coil's voltage, the feedback sized so that the
converter's own noise lies below it. Ferrite of initial permeability ~1000, 200 turns; the shape's
own permeability as in Ariadné's calc/ariadne.py.
    python3 iljic.py > iljic.out
"""
import math
MU0 = 4e-7 * math.pi
K, T, Q = 1.380649e-23, 300.0, 1.602e-19
BW = 10.0
CF, CIN = 47e-12, 20e-12

H723 = (3.3 / 2 / math.sqrt(2)) / 10 ** (77.0 / 20) / math.sqrt(1.8e6)
ADS = 7.33e-6 / math.sqrt(87.48e3) / math.sqrt(2)
AMPS = {"TLV9062": (10e-9, 1560.0, 23e-15, 0.5e-12), "LMP7721": (6.25e-9, 256.0, 10e-15, 3e-15)}


def noise(f, r, amp, conv, worst):
    w = 2 * math.pi * f
    zf = r / complex(1, w * r * CF)
    ew, fc, i1k, ib = AMPS[amp]
    en = ew * math.sqrt(1 + fc / f) * abs(1 + zf * 1j * w * CIN)
    i_n = (i1k if worst else math.sqrt(2 * Q * ib)) * abs(zf)
    er = math.sqrt(4 * K * T * r) / abs(complex(1, w * r * CF))
    return math.sqrt(er ** 2 + en ** 2 + i_n ** 2 + conv ** 2), (er, en, i_n, conv)


print("== the plate: one fixed 47 pF, its output against the noise at the output, 0.1 s")
print(f"   the converter at the output: the processor's own {H723*1e9:.0f} nV/sqrt(Hz); the ADS127L14,"
      f" two channels averaged, {ADS*1e9:.1f} nV/sqrt(Hz)")
SIG = {"the mains 50 Hz, a bone-dry wall": (50, 717.3e-3), "the mains 50 Hz, a damp wall": (50, 0.2314e-3),
       "a tracer 33 kHz, a damp wall": (33e3, 6.579e-3)}
CASES = [("TLV9062", 0.7e9, "the processor's", H723), ("TLV9062", 0.7e9, "ADS127L14", ADS),
         ("LMP7721", 0.7e9, "ADS127L14", ADS), ("LMP7721", 3e9, "ADS127L14", ADS),
         ("LMP7721", 10e9, "ADS127L14", ADS)]
for amp, r, cname, conv in CASES:
    print(f"\n  {amp}, DC path {r/1e9:4.1f} Gohm (settles in {r*CF*1e3:.0f} ms), {cname} converter")
    for f in (50, 33e3):
        for worst in (False, True):
            tot, (er, en, i_n, cv) = noise(f, r, amp, conv, worst)
            case = "its current noise flat at its 1 kHz figure" if worst else "its current noise the bias's shot"
            print(f"    {f:6.0f} Hz, {case:42s}: {tot*1e9:6.1f} nV/sqrt(Hz) = the resistor {er*1e9:5.1f},"
                  f" en x gain {en*1e9:5.1f}, in {i_n*1e9:6.1f}, converter {cv*1e9:5.1f}")
    for name, (f, v10) in SIG.items():
        v = v10 * 10e-12 / CF / math.sqrt(2)
        best = 20 * math.log10(v / (noise(f, r, amp, conv, False)[0] * math.sqrt(BW)))
        worst = 20 * math.log10(v / (noise(f, r, amp, conv, True)[0] * math.sqrt(BW)))
        print(f"    {name}: {v*math.sqrt(2)*1e3:8.3f} mV, {worst:5.1f} to {best:5.1f} dB over the noise")

print("\n== the discharges' band, the converter's whole band against the front's (LMP7721, 20 pF)")
front = 6.25e-9 * (1 + CIN / CF)
for lab, fd, bw3, n in (("1066.6 kS/s, sinc4 OSR 12, high speed", 1066.6e3, 242.3e3, 66.1e-6),
                        ("1024 kS/s, sinc4 OSR 16, max speed", 1024e3, 232.7e3, 25.1e-6),
                        ("512 kS/s, wideband OSR 32, max speed", 512e3, 223.9e3, 10.9e-6)):
    print(f"  {lab}: the converter {n*1e6:5.1f} uV r.m.s. ({n/math.sqrt(2)*1e6:5.1f} two averaged),"
          f" the front {front*math.sqrt(bw3)*1e6:4.1f} uV to {bw3/1e3:.1f} kHz (SBASAM0B Tables 6-1,"
          f" 6-2, 7-2, 7-3)")


def amu(d, l, mui=1000.0):
    m = l / d
    nd = (math.log(2 * m) - 1) / m ** 2
    return math.pi * d * d / 4 * mui / (1 + nd * (mui - 1))


print("\n== the coil: a ferrite, 200 turns, its axis square to the surface")
CASES = [("a tracer, 5 mA at 33 kHz, 1 m", 33e3, MU0 * 0.005 / (2 * math.pi * 1.0)),
         ("a tracer, 5 mA at 33 kHz, 3 cm", 33e3, MU0 * 0.005 / (2 * math.pi * 0.03)),
         ("the mains, 1 A, 30 cm", 50, MU0 * 1 * 0.005 / (2 * math.pi * 0.3 ** 2)),
         ("the mains, 1 A, 3 cm", 50, MU0 * 1 * 0.005 / (2 * math.pi * 0.03 ** 2))]
ref = amu(0.010, 0.100)
for d, l in ((0.004, 0.025), (0.006, 0.030), (0.006, 0.040), (0.008, 0.060), (0.010, 0.080),
             (0.010, 0.100)):
    a = amu(d, l)
    row = []
    for lab, f, b in CASES:
        emf = 2 * math.pi * f * 200 * a * b
        row.append(f"{lab}: {20*math.log10(emf/(3.3e-9*math.sqrt(BW))):5.1f} dB")
    print(f"  {d*1000:.0f} x {l*1000:.0f} mm ({20*math.log10(a/ref):5.1f} dB against 10 x 100 mm) | " + " | ".join(row))
