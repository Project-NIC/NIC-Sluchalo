"""Jezevec — the principle, rough: what a buried object gives back against what the coil leaks,
and what sets the depth — the converter, the receiving preamplifier or the coil.

Assumed (not from a sheet unless named):
- Tlapa: the sending and the listening windings as loops of radius a = 10 cm (a head of ~20 cm),
  45 turns each (~1 mH: L = mu0 N^2 a (ln(8a/b) - 2), wire bundle b = 2 mm), ~6 ohm.
- the drive: a tone of 1 V amplitude at the winding (the sum of eight tones some 2-3 V peak);
  its current V / |R + jwL|.
- the object a sphere of equivalent radius r, its response |chi| (0 none, 1 full; ~0.5 near its
  own frequency, up to ~2 for iron at low frequency); its moment m = 2 pi r^3 chi B / mu0.
- on the axis: the sending field at depth z  B = mu0 N I a^2 / (2 (a^2 + z^2)^1.5); the flux of
  a dipole through the listening loop by reciprocity — so the object's flux over the direct flux
  of the sending loop through the listening one is |chi| (r a / (a^2 + z^2))^3.
- the null: what the listening winding still takes of the sending one directly, eps = 1e-3
  (a good mechanical balance; 1e-2 a poor one).
- the listening preamplifier ~3.3 nV/sqrt(Hz) (a THS4551 class); a 0.1 s narrow filter, 10 Hz.
- the converters: the H723's 16-bit ADC, 81 dB differential over 1.024 MHz at 2.048 MS/s (ST
  DS13313 Rev 5, Table 82); the ADS127L14, 112 dB over ~100 kHz at 200 kS/s (TI SBASAM0B).
    python3 jezevec.py > jezevec.out
"""
import math
MU0 = 4e-7 * math.pi
A, N, B_W, R_W = 0.10, 45, 0.002, 6.0
L = MU0 * N ** 2 * A * (math.log(8 * A / B_W) - 2)
EN, BW = 3.3e-9, 10.0
noise_front = EN * math.sqrt(BW)
print(f"== Tlapa: a = {A*100:.0f} cm, {N} turns: L {L*1e3:.2f} mH")

def direct_emf(f, i):
    return 2 * math.pi * f * MU0 * N * N * i * math.pi * A / 2      # the sending loop's flux through the listening one, whole

def ratio(r, z, chi):
    return chi * (r * A / (A * A + z * z)) ** 3

OBJ = [("a coin (r 0.8 cm, chi 0.5)", 0.008, 0.5), ("a pipe (r 2 cm, chi 0.5)", 0.02, 0.5),
       ("large iron (r 5 cm, chi 1)", 0.05, 1.0)]
for f in (1e3, 4e3, 16e3, 64e3):
    i = 1.0 / abs(complex(R_W, 2 * math.pi * f * L))
    d = direct_emf(f, i)
    print(f"\n-- {f/1e3:.0f} kHz: {i*1e3:.1f} mA a volt, the direct flux's voltage {d*1e3:.0f} mV, "
          f"leaked through the null (1e-3) {d*1e-3*1e6:.0f} uV")
    for lab, r, chi in OBJ:
        row = []
        for z in (0.1, 0.2, 0.3, 0.4, 0.5, 0.7):
            s = d * ratio(r, z, chi)
            row.append(f"{z*100:2.0f} cm {20*math.log10(s/noise_front):5.1f}")
        print(f"  {lab:28s} dB over the preamp's noise | " + " | ".join(row))

print("\n== the converter against the preamp: its noise referred back to the winding")
print("   (the gain set so that the leak through the null fills half the converter)")
for eps in (1e-2, 1e-3, 1e-4):
    d = direct_emf(16e3, 1.0 / abs(complex(R_W, 2 * math.pi * 16e3 * L)))
    leak = d * eps
    for name, fs_rms, snr, nyq in (("H723 16-bit", 1.65 / math.sqrt(2), 81.0, 1.024e6),
                                   ("ADS127L14", 4.096 / math.sqrt(2), 112.0, 1.0e5)):
        gain = fs_rms / 2 / leak
        adc_n = fs_rms / 10 ** (snr / 20) * math.sqrt(BW / nyq) / gain
        print(f"  null {eps:.0e}: {name:12s} gain {gain:7.0f}, its noise at the winding {adc_n*1e9:6.3f} nV "
              f"against the preamp's {noise_front*1e9:.1f} nV")

print("\n== more current, more depth: the coin at 16 kHz, 1 V against 5 V a tone")
d1 = direct_emf(16e3, 1.0 / abs(complex(R_W, 2 * math.pi * 16e3 * L)))
for v in (1.0, 5.0):
    for z in (0.3, 0.4, 0.5):
        s = v * d1 * ratio(0.008, z, 0.5)
        print(f"  {v:.0f} V, {z*100:.0f} cm: {20*math.log10(s/noise_front):5.1f} dB")
