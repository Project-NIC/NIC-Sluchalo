"""Popov — its sums (README.md): tones, radio, scan, output.

Assumes: 4 Popovs, each a slot in every band; a neighbour five filter
bins away; the mains' harmonics on the 50 Hz and 60 Hz grids; LoRa with 8 bytes, coding 4/5,
preamble 8, explicit header, CRC on (Semtech's time-on-air formula, SX1276 datasheet §4.1.1.7);
ERC/REC 70-03 (March 2024), Annex 1, h1.7: 869.4-869.65 MHz, 500 mW e.r.p., duty <= 10 %;
the H723 at 550 MHz, one single-precision FMA a cycle; wet clay ~10 ohm m, very salty ground
~1 ohm m; a live line's own impedance small against the coupling capacitor's (assumed).
Run: python3 popov.py > popov.out
"""
import math

POPOVS = 4
BANDS = [            # name, first slot, step; away from the professional stations' frequencies
    ("low", 1025.0, 50.0),
    ("middle", 6625.0, 200.0),
    ("high", 27425.0, 200.0),
    ("fourth", 110425.0, 400.0),
]
COMPAT = [512, 577, 640, 982, 1000, 1090, 8192, 9820, 29000, 32768, 65536, 83077, 100000,
          131072, 200000]       # plain carriers of the professional stations (Radiodetection, Leica,
                                # 3M, Ridgid, SubSite, Amprobe, UNI-T)
H723_PEAK = 550e6 * 2


def mains_dist(f):
    return min(abs(f - 50 * round(f / 50)), abs(f - 60 * round(f / 60)))


def lora_toa(sf, bw, pl=8, cr=1, npre=8, crc=1, ih=0):
    ts = 2 ** sf / bw
    de = 1 if ts >= 0.016 else 0
    n = 8 + max(math.ceil((8 * pl - 4 * sf + 28 + 16 * crc - 20 * ih) / (4 * (sf - 2 * de)))
                * (cr + 4), 0)
    return (npre + 4.25) * ts + n * ts


def fft(n):
    return 5 * n * math.log2(n)


if __name__ == "__main__":
    print(f"The bands, {POPOVS} slots each (slot n = first + n x step)")
    for name, f0, step in BANDS:
        fs = [f0 + step * k for k in range(POPOVS)]
        print(f"  {name:7s} {fs[0]:9.1f}-{fs[-1]:9.1f} Hz, step {step:3.0f} Hz, filter {5/step*1e3:4.0f} ms,"
              f" nearest 50/60 Hz harmonic {min(map(mains_dist, fs)):4.1f} Hz")
    print(f"  a filter of 25 ms against 0.1 s: {10*math.log10(0.1/0.025):.1f} dB more noise")

    print("\nThe power shared among the tones, each against one tone alone")
    for n in (1, 2, 3, 4):
        print(f"  {n} tones: {-10*math.log10(n):5.1f} dB each")
    print("\nSkin depth 503 sqrt(rho/f), m")
    for f in (525, 3000, 8000, 33000, 125000):
        print(f"  {f/1e3:7.3f} kHz: wet clay {503*math.sqrt(10/f):5.1f}, very salty {503*math.sqrt(1/f):5.1f}")
    print("The low band moved up, against 525 Hz: leakage x f, steel's attenuation in dB x sqrt(f)")
    for f in (1000, 2000, 4000, 8025):
        r = f / 525
        print(f"  {f/1e3:5.3f} kHz: leakage x{r:4.1f}, steel x{math.sqrt(r):3.1f}"
              f" (1.5 mm: {16*math.sqrt(f/512):3.0f}-{50*math.sqrt(f/512):3.0f} dB, 16-50 dB at 512 Hz)")

    print("\nThe frame on the wire: 4 bytes + FEC 1:2 = 64 bits")
    for r in (16, 64, 100):
        print(f"  at {r:3d} bit/s: {64/r:4.1f} s, ~{1.35*r:4.0f} Hz wide")

    print("\nLoRa, 8 bytes; messages an hour within 10 % (360 s)")
    for sf in (7, 9, 12):
        t = lora_toa(sf, 125e3)
        print(f"  SF{sf:2d}, 125 kHz: {t*1e3:6.1f} ms, {360/t:6.0f} /h")
    print(f"  a beacon a minute at SF12: {lora_toa(12, 125e3)/60*100:.1f} % of the time")
    for sf, slot in ((9, 0.2), (12, 1.2)):
        print(f"  answers in {POPOVS} slots after the beacon, SF{sf}: {POPOVS*slot:.1f} s")

    fs_rx = 300e3
    survey = fft(1024) * 10
    print(f"\nThe receiver at {fs_rx/1e3:.0f} kS/s, four channels, against a third of the H723's peak")
    print(f"  the survey, FFT 1024 ({fs_rx/1024:.0f} Hz bins) ten times a second: {survey/1e6:.2f} MFLOP/s")
    for tones in (3, 4):
        car = POPOVS * tones * 3 * fs_rx          # one Goertzel filter a carrier, ~3 flops a sample
        print(f"  {POPOVS} Popovs x {tones} tones, a filter each: {(survey+car)/1e6:5.1f} MFLOP/s a channel,"
              f" {4*(survey+car)/(H723_PEAK/3)*100:3.0f} %")
    one = fft(32768) * fs_rx / 32768 * 2
    print(f"  one FFT of 32768 for all (fine enough for the low band), 50 % overlap: {one/1e6:5.1f}"
          f" MFLOP/s a channel, {4*one/(H723_PEAK/3)*100:3.0f} %")

    fd = 2.048e6
    print(f"\nThe DAC at {fd/1e6:.3f} MS/s, a 3rd-order Butterworth at 300 kHz")
    zoh = lambda f: abs(math.sin(math.pi * f / fd) / (math.pi * f / fd))
    bw = lambda f: 1 / math.sqrt(1 + (f / 300e3) ** 6)
    print(f"  at 131 kHz: the hold {20*math.log10(zoh(131e3)):.2f} dB, the filter {20*math.log10(bw(131e3)):.2f} dB")
    im = fd - 131e3
    print(f"  the image at {im/1e6:.3f} MHz: the hold {20*math.log10(zoh(im)):.1f} dB,"
          f" with the filter {20*math.log10(zoh(im)*bw(im)):.1f} dB")
    print("Slew rate for 131 kHz")
    for vp in (1.46, 10, 20, 40):
        print(f"  {vp:5.2f} V peak: {2*math.pi*131e3*vp/1e6:5.1f} V/us")
    tones = [b[1] for b in BANDS[:3]]                  # Popov 0's low, middle and high tones
    others = [b[1] + n * b[2] for b in BANDS for n in range(1, POPOVS)]
    best = []
    for i in range(3):
        for j in range(3):
            for a in (1, 2):
                for s in (1, -1):
                    if i == j:
                        continue
                    f = abs(a * tones[i] + s * tones[j])
                    o = min(others, key=lambda x: abs(x - f))
                    best.append((abs(o - f), a + 1, f, o))
    best = sorted(set(best))
    print("Popov 0's own intermodulation (2nd and 3rd order) nearest to another Popov's slot:")
    for d, order, f, o in best[:3]:
        print(f"  order {order}: {f:8.0f} Hz, {d:4.0f} Hz from a slot at {o:.0f} Hz")

    # ---- The output as settled: a full bridge, two branches, one switched in ----------------------
    R_S, R_SH, R_CH, V_RAIL_MAX = 20.0, 0.1, 7.0, 23.0     # 2 x 10 ohm, the shunt, the choke's winding
    C_HI, C_LO, L_LO = 0.47e-6, 1.0e-6, 22e-3             # X1 of 600 V AC, one a branch; Murata 22 mH
    R_A = 4.7                                             # to each output, behind the TVS
    W50 = 2 * math.pi * 50
    f_lo = 1 / (2 * math.pi * math.sqrt(L_LO * C_LO))
    print(f"\nThe output: high branch {C_HI*1e6:.2f} uF; low branch {C_LO*1e6:.1f} uF + {L_LO*1e3:.0f} mH,"
          f" resonance {f_lo:.0f} Hz, Q {1/(2*math.pi*f_lo*C_LO)/(R_S+R_SH+R_CH+2*R_A+1):.1f} (with a 1 ohm line)")
    zhi = lambda f, rl: complex(R_S + R_SH + 2 * R_A + rl, -1 / (2 * math.pi * f * C_HI))
    zlo = lambda f, rl: complex(R_S + R_SH + R_CH + 2 * R_A + rl, 2 * math.pi * f * L_LO - 1 / (2 * math.pi * f * C_LO))
    for name, f0, step in BANDS:
        z = zlo if name == "low" else zhi
        fs = [f0 + step * k for k in range(POPOVS)]
        print(f"  {name:7s} slots {fs[0]:.0f}-{fs[-1]:.0f} Hz: |Z| into 1 ohm "
              + ", ".join(f"{abs(z(f, 1.0)):5.1f}" for f in fs) + " ohm")
    print("  compatibility (one plain carrier): |Z| into 1 ohm, the better branch "
          + ", ".join(f"{f/1e3:g}k {min(abs(zhi(f, 1)), abs(zlo(f, 1))):.0f}" for f in COMPAT))
    print("The mains through the coupling (both branches on the line behind relay 1):")
    for v in (230, 400, 500):
        ih = v * W50 * C_HI
        il = v / (1 / (W50 * C_LO) - W50 * L_LO)
        print(f"  {v} V: high {ih*1e3:4.0f} mA, low {il*1e3:4.0f} mA, in 2 x 10 ohm {(ih+il)**2*R_S:.2f} W;"
              f" touching at the peak {v*math.sqrt(2)/R_S:4.1f} A, {0.5*(C_HI+C_LO)*(v*math.sqrt(2))**2*1e3:3.0f} mJ")
    print("A touch at the peak, the fuse's share: both branches charge through the 2 x 10 ohm, i2t = the")
    print("charging energy over the resistance. The leads moved with Popov running may meet the opposite")
    print("peak with the capacitors charged: twice the current, four times the i2t:")
    for v in (230, 400, 500):
        vp = v * math.sqrt(2)
        i2t = 0.5 * C_HI * vp**2 / (R_S + R_SH) + 0.5 * C_LO * vp**2 / (R_S + R_SH + R_CH)
        print(f"  {v} V: {i2t:.3f} A2s; moved, charged: {2*vp/R_S:4.1f} A, {4*i2t:.3f} A2s,"
              f" ~{2*vp/R_S*42/1e3:.1f} kW in a clamp at ~42 V")
    C_TVS = 3e-9                                          # Bourns SMCJ24CA, off its graph (REV. 09/20)
    print(f"A clamp of {C_TVS*1e9:.0f} nF behind the branches: {1/(2*math.pi*200e3*C_TVS):.0f} ohm at 200 kHz,"
          f" {1/(2*math.pi*111e3*C_TVS):.0f} ohm in the fourth band")
    print("The unselected branch's mains goes to the return lead, not through the amplifier; its share of")
    print("the selected band's current (into 1 / 50 ohm):")
    for name, f in (("low", 1075), ("middle", 6825), ("high", 27625), ("fourth", 111025)):
        for rl in (1.0, 50.0):
            zs, zo = (zlo, zhi) if name == "low" else (zhi, zlo)
            zl = complex(R_S + R_SH + rl, 0)
            zother = zo(f, 0) - complex(R_S + R_SH + 2 * R_A, 0)   # the other branch alone, from node M
            frac = abs(zl) / abs(zother + 0j) if abs(zother) > 0 else 0
            lost = abs(1 / zother) / abs(1 / zother + 1 / zl)
            print(f"    {name:7s} {f:7.0f} Hz, {rl:3.0f} ohm: {lost*100:4.1f} %", end="")
        print()
    def bridge(i_rms_list, z_list, i50, rail_floor=5.0):
        vpk = sum(math.sqrt(2) * i * abs(z) for i, z in zip(i_rms_list, z_list)) + 1.0
        rail = min(max(rail_floor, vpk), V_RAIL_MAX)
        itot = math.sqrt(sum(i * i for i in i_rms_list) + i50 * i50)
        p = rail * 0.8 * itot + 2 * 2.75e-3 * rail
        real = sum(i * i * z.real for i, z in zip(i_rms_list, z_list))
        return rail, p, p - real
    lvl = {}
    print("Into a dead line, 1 W from the rail, one mode at a time (rough: mean |i| 0.8 rms)")
    for rl in (1.0, 10.0, 50.0):
        for lab, fl, zf in (("middle + high", (6825, 27625), zhi), ("fourth alone", (111025,), zhi),
                            ("low alone", (1075,), zlo)):
            zs = [zf(f, rl) for f in fl]
            lo, hi = 0.0, 1.0
            for _ in range(60):
                m = (lo + hi) / 2
                rail, p, heat = bridge([m] * len(zs), zs, 0.0)
                lo, hi = (m, hi) if (p < 1.0 and sum(math.sqrt(2) * m * abs(z) for z in zs) + 1 <= V_RAIL_MAX) else (lo, m)
            rail, p, heat = bridge([lo] * len(zs), zs, 0.0)
            print(f"  {rl:3.0f} ohm, {lab:13s}: {lo*1e3:4.0f} mA each, rail {rail:4.1f} V, amplifier {heat:.2f} W")
            lvl[rl, lab] = lo
    print(f"A short on the line at the full supply: {(V_RAIL_MAX-2)/(R_S+R_SH+2*R_A):.2f} A peak through the series resistors")
    print("The low band on a live line, the rail held low (the amplifier, the resistors, the choke):")
    for v in (230, 400, 500):
        il = v / (1 / (W50 * C_LO) - W50 * L_LO); ih = v * W50 * C_HI
        for isig in (0.05, 0.10):
            rail, p, heat = bridge([isig], [zlo(1075, 1.0)], il)
            print(f"  {v} V, {isig*1e3:3.0f} mA: amplifier {heat:.2f} W, 2 x 10 ohm {((il+ih)**2+isig**2)*R_S:.2f} W,"
                  f" 2 x {R_A} ohm {(il**2+isig**2)*2*R_A:.2f} W,"
                  f" choke {(il**2+isig**2)*R_CH:.2f} W, choke peak {(il+isig)*math.sqrt(2):.2f} A (rated 0.4 A)")

    print("A choke across the amplifier in the high modes: from the high branch's amplifier end to the")
    print("return lead, the low branch's 22 mH again; relay 2 shorts it in the low mode:")
    zch = lambda f: complex(R_CH, 2 * math.pi * f * L_LO)
    print("  " + ", ".join(f"{abs(zch(f)):.0f} ohm at {f} Hz" for f in (50, 6625, 27625, 111025))
          + f"; with the {C_HI*1e6:.2f} uF it rings at {1/(2*math.pi*math.sqrt(L_LO*C_HI)):.0f} Hz")
    isig = lvl[10.0, "middle + high"]
    zs = [zhi(f, 10.0) for f in (6825, 27625)]
    for ra in (R_A,):
        keep = abs(zch(50)) / abs(2 * ra + zch(50))
        print(f"  {ra:4.1f} ohm to each output: the choke takes {2*ra/abs(2*ra+zch(50))*100:.0f} % of the branch's"
              f" 50 Hz, the amplifier keeps {keep*100:.0f} %;")
        for v in (230, 500):
            print(f"    {v} V, middle + high at {isig*1e3:.0f} mA each into 10 ohm: from the rail"
                  f" {bridge([isig]*2, zs, v*W50*C_HI)[1]:.2f} W without it, "
                  f"{bridge([isig]*2, zs, v*W50*C_HI*keep)[1]:.2f} W with it")
    for v in (230, 500):
        ih = v * W50 * C_HI
        gap = v * math.sqrt(2) * math.sin(W50 * 1e-3)
        print(f"  {v} V: the branch's end let go for 1 ms falls {gap:.0f} V behind the line and meets the"
              f" amplifier with {gap/R_S:.0f} A;")
        print(f"    on the choke it rests within {ih*abs(zch(50)):.1f} V of the return lead and rings by at most"
              f" {ih*math.sqrt(2)*math.sqrt(L_LO/C_HI):.0f} V when let go;")
        print(f"    the choke's peak {(ih*math.sqrt(2) + (V_RAIL_MAX-1)/abs(zch(6625)))*1e3:.0f} mA of its 400 mA")
    print("\nThe guard's values. The fuse, SIBA 7017240 (G17240-50 Rev. 3: the pre-arcing i2t at 10 x In,")
    print("a minimum); a pulse's share of it by Littelfuse's Fuseology, chart II: 22 % for 100 000")
    print("pulses, 29 % for 10 000, 38 % for 1 000, 48 % for 100. A mean move equals a touch at the peak:")
    FUSE = (("1 A", 0.32), ("0.63 A", 0.15))
    sq2 = math.sqrt(2)
    i2t = lambda v, rs: 0.5 * (v * sq2)**2 * (C_HI / (rs + R_SH) + C_LO / (rs + R_SH + R_CH))
    for v in (230, 400, 500):
        a = i2t(v, R_S)
        print(f"  {v} V: {a:.3f} A2s, the worst move {4*a:.3f} A2s: " + "; ".join(
              f"{100*a/f:.0f} % and {400*a/f:.0f} % of the {k} fuse's {f} A2s" for k, f in FUSE))
    for k, f in FUSE:
        rs = R_S
        while 4 * i2t(500, rs) > 0.22 * f:
            rs += 1
        print(f"  the worst move at 500 V under 22 % of the {k} fuse: {rs:.0f} ohm before the capacitors")
    V_BR, V_C, I_PP, V_F = 29.5, 38.9, 38.6, 0.5          # Bourns SMCJ24(C)A REV. 09/20; a Schottky's drop
    vcl = lambda i: V_BR + (V_C - V_BR) * i / I_PP        # the clamp's voltage, an upper bound for a short pulse
    def level(fl, zf, rl):
        zs = [zf(f, rl) for f in fl]
        lo, hi = 0.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            rail, p, heat = bridge([m] * len(zs), zs, 0.0)
            lo, hi = (m, hi) if (p < 1.0 and sum(sq2 * m * abs(z) for z in zs) + 1 <= V_RAIL_MAX) else (lo, m)
        return lo
    print("The resistors to the outputs: what the TVS's voltage pushes through them and the diodes into a")
    print("supply at 5 V (a touch at 230 V / moved at 230 V / moved at 500 V), and the level they leave at")
    print("1 W into 1 ohm (the fourth alone, middle + high each, the low alone). The amplifier's own limit")
    print("1.6-2.0 A, its peak output current 2.6 A at 5 V (SGM8434-2Q REV. A):")
    for ra in (0.0, 2.2, 3.3, 4.7, 6.8, 10.0):
        lv = [level(fl, zf, 1.0 + 2 * (ra - R_A)) * 1e3 for fl, zf in (((111025,), zhi), ((6825, 27625), zhi), ((1075,), zlo))]
        cur = "" if ra == 0 else " / ".join(f"{(vcl(k*v*sq2/R_S) - 5.0 - 2*V_F)/(2*ra):.1f}"
                                            for v, k in ((230, 1), (230, 2), (500, 2))) + " A; "
        print(f"  {ra:4.1f} ohm each: {cur}{lv[0]:.0f}, {lv[1]:.0f}, {lv[2]:.0f} mA; in them"
              f" {2*ra*(lv[0]/1e3)**2:.2f} W at the fourth's level")
    print(f"With {R_A} ohm each, the worst move at 500 V: the charge pushed into the supply, at most (the pulse")
    print("taken as an exponential from its peak; a slow pulse could bring the branch's whole charge):")
    for rail in (5.0, 23.0):
        for name, c, r in (("high", C_HI, R_S + R_SH), ("low", C_LO, R_S + R_SH + R_CH)):
            dv = 2 * 500 * sq2
            i0 = dv / r
            idm = (vcl(i0) - rail - 2 * V_F) / (2 * R_A)
            q = min(c * dv, idm * r * c * (1 + math.log(i0 / idm)))
            print(f"  supply {rail:4.1f} V, {name:4s} branch: {idm:.1f} A at most, {q*1e6:4.0f} uC of the branch's"
                  f" {c*dv*1e6:.0f} uC: +{q/22e-6:.0f} V on 22 uF, +{q/47e-6:.1f} V on 47 uF, +{q/100e-6:.1f} V on 100 uF;"
                  f" the supply's TVS at that current {vcl(idm):.1f} V; in each {R_A} ohm at most"
                  f" {idm*q*R_A*1e3:.1f} mJ")
    print(f"In use, in each {R_A} ohm: {R_A*lvl[1.0, 'fourth alone']**2:.2f} W at the fourth's level into 1 ohm;"
          f" a wire-wound resistor's microhenry is {2*math.pi*111025*1e-6:.2f} ohm in the fourth band")
    print("\nThe flyback: LM51571 from the cell, ~1:2.5, 5-23 V, a fixed frequency; 2 W out, 80 %")
    n = 2.5
    for vin in (3.0, 4.2):
        for vo in (5.0, 23.0):
            vr = (vo + 0.4) / n
            d = vr / (vin + vr)
            print(f"  {vin:3.1f} V in, {vo:4.1f} V out: duty {d:4.2f}, the switch {vin+vr:4.1f} V + the spike,"
                  f" primary current at 2 W {2/0.8/vin/d:4.2f} A while on")
    print("Its setting on the head: a TLV431 (1.24 V) with a divider from the supply drives the")
    print("optocoupler; the H723's second DAC into its reference node through Rinj; the DAC off gives 5 V")
    vref, r2 = 1.24, 10e3
    r1 = r2 * (5.0 / vref - 1)
    rinj = r1 * vref / (23.0 - 5.0)
    for vdac in (None, 1.24, 0.93, 0.62, 0.31, 0.0):
        vout = vref * (1 + r1 / r2) if vdac is None else vref + r1 * (vref / r2 + (vref - vdac) / rinj)
        lab = "off" if vdac is None else f"{vdac:4.2f} V"
        print(f"    DAC {lab:7s}: the supply {vout:5.1f} V")
    print(f"  (R1 {r1/1e3:.1f} kohm, R2 {r2/1e3:.0f} kohm, Rinj {rinj/1e3:.2f} kohm; 12 bits over 0-1.24 V:"
          f" {18/(4096*1.24/3.3)*1e3:.0f} mV a step on the supply)")
    print("\nThe measuring: the voltmeter's string of 10 Mohm into AMC3330 (+-1 V): its foot for 849 V peak"
          f" {10e6/849:.0f} ohm; the shunt 0.1 ohm into AMC3301 (+-250 mV): 0.6 A peak = 60 mV,"
          f" a 35 A surge = 3.5 V (clamped)")
