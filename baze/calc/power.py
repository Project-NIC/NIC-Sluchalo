"""The Báze's power budget, tool by tool — what each rail carries at a peak, against its part.

Every load is marked: [sheet] from a datasheet, [page] from this project's pages, [est] estimated,
[open] not known yet. Peaks are added as if they met; the converters' efficiencies are rough.
Sources:
  FET3576-C   Forlinx's manual V1.6, 2.3 and chapter 6: 5.87 W under stress, 3.66 W at the start
  S31         ESP32-S31-WROOM-1U datasheet pre-release v0.5, Table 6-4: 375 mA (802.11b, 20 dBm);
              Table 6-6: 255 mA (Bluetooth Classic, 11 dBm)
  OV5647      ~300 mA at a peak (Arducam's figure, ../HARDWARE.md, The camera)
  Tiny1-C     240 mW typical, 600 mW while the shutter moves (InfiRay's product page); VDD50 at
              most 23 mA (../HARDWARE.md, U49), the rest taken on VDD33 [est]
  RP2354B     RP2350 datasheet, Table 1693: 11 mA with one core at work at 150 MHz, 14.7 mA in a
              small program, without the PIO, the DMA and the lines [sheet]; 50 mA taken [est]. Its
              buck gives at most 200 mA at 1.1 V, 59 % there (Table 1689); of its 3.3 V inputs the
              narrowest take 3.135-3.63 V (Table 1688), VREG_AVDD behind 33 Ohm at ~220 uA
  STM32H723   DS13313 Rev 5, Table 20: 550 MHz, all peripherals on, 250 mA max at TJ 25 °C
  ESP32-C5    87 mA receiving (its datasheet v1.5, Table 5-7), 100 mA taken (../../rys/calc/body.py)
  TPS63020    SLVS916I: 2 A at 3.3 V from VIN > 2.5 V; its reference +-1 %, the line and the load
              0.5 % each; its divider 910 and 160 kOhm, 0.1 %, 25 ppm/K over 60 K; its coil 1.5 uH
              less 20 % at 2.4 MHz (XFL4020-152ME, saturates above 5.1 A)
  TPS22918    SLVSD76C: U47, 71 mOhm at most at 3.3 V to 85 C
  the display RVT70HSMNWN00's datasheet Rev 1.0: VDD 45 mA at the most; its backlight 272 mA by U30,
              9.0-10.2 V
  TPS2553-1   SLVS841G: the ports' fuses, 85 mOhm, 135 at most; the limit by R_ILIM (kOhm),
              least 25230/R^1.016 mA, most 22980/R^0.94 mA
  TPS2557     SLVS931B: U48, 22 mOhm, 35 at most; least 127981/R^1.0708 mA, most 99038/R^0.947 mA
  the flat cable of a small port: 24 wires, 0.5 mm apart, 0.5 A a contact (JUSHUO AFC01); a wire
              0.3 x 0.05 mm, 20 cm long [est]; J6's the same, 30 wires: 16 of the rail, 14 of ground;
              J12's, 22 wires: 4 of VDD33, 9 of ground, a contact worn to 60 mOhm (its sheet)
  TPS61022    SLVSDX7D: 94.7 % at 3.6 -> 5 V, 3 A; its reference 0.6 V +-2.5 % in PWM, 20 nA at FB,
              its voltage flat to 1.2 A (Figure 6-6); its divider 300 and 39 kOhm, 0.1 %; its coil
              1 uH less 20 % at 1 MHz (FXL0530-1R0-M, saturates above 8 A)
  the module's sockets  Hirose DF40C-100DS: 0.3 A and at most 90 mOhm a contact; 7 of VCC_DCIN,
              100 of ground; 4 mOhm of track [est]
  TPS61169    SNVSA40B: 1.2 MHz, the switch's limit 1.2 A at the least; 85 % taken [est]; its coil
              10 uH less 20 % (SWPA4030S100MT)
  BQ25895     SLUSC88C 7.3: the battery's discharge 6 A continuous, 9 A for up to 1 s; its battery
              switch opens at 9 A (IBAT(FET_OCP), 8.2.15.3); the input ceiling at RILIM 130 Ohm
              2.46-3.0 A (320-390 A*Ohm); its input held 0.6 V under the adapter's (8.2.3.4); its
              coil 2.2 uH less 20 % at 1.5 MHz (FXL0530-2R2-M, saturates above 5.6 A)
  the charging cable  ATTEND US-AP4P-10001: 1.04 m, a wire 43 x 0.08 mm; its two contacts at most
              50 mOhm each, half of it taken as usual, the USB-A plug's 60 mOhm [est]; a phone's
              adapter, 5 V 2.4 A
  F1          Littelfuse 0451010.MRL: 10 A, on end 25 % less
"""
import math

V_CELL_EMPTY, V_CELL_FULL = 3.0, 4.1
EFF_U22, EFF_U23, EFF_LED, EFF_HEAD = 0.947, 0.90, 0.85, 0.85
U23_MAX = 2.0                                         # A
BAT_CONT, BAT_PEAK = 6.0, 9.0                         # A
ILIM = 320 / 130                                      # A, the input's ceiling at the least
R_WIRES = 0.0175 * 2 * 1.04 / (43 * math.pi * 0.04 ** 2)                       # Ohm
R_CABLE = R_WIRES + 2 * 0.05 + 0.06, R_WIRES + 0.05    # Ohm, at the most, as usual
I_CABLE = tuple(min(2.4, ILIM, 0.6 / r) for r in R_CABLE)                      # A
P_CABLE = tuple((5 - i * r) * i for i, r in zip(I_CABLE, R_CABLE))             # W at the tool
CELL_AH, FILL = 10, 0.88                              # Ah; full at 4.05 V [est]
P_IDLE = 0.82 / EFF_U22 + 0.1                         # W, the module idling (../HARDWARE.md) + [est]
FUSE = 10 * 0.75                                      # A on end

R_RAIL, R_3V3, R_U48 = 19.1, 47.5, 28.7               # kOhm, the fuses' limits
PORT_RAIL = 25230 / R_RAIL ** 1.016 / 1000, 22980 / R_RAIL ** 0.94 / 1000        # A, least, most
PORT_3V3 = 25230 / R_3V3 ** 1.016 / 1000, 22980 / R_3V3 ** 0.94 / 1000
U48_LIM = 127981 / R_U48 ** 1.0708 / 1000, 99038 / R_U48 ** 0.947 / 1000
WIRE = 17.2e-9 * 0.20 / (0.3e-3 * 0.05e-3) + 2 * 0.020   # Ohm, a wire and its two contacts
R_PORT = 0.135 + WIRE / 4 + WIRE / 8                  # the fuse, 4 wires of the rail, 8 of ground
R_J6 = 0.035 + WIRE / 16 + WIRE / 14                  # U48 at its most, 16 and 14 wires
V_HEAD_MIN = 2.5                                      # V, a head's TPS63020: 2 A at 3.3 V above it
R3, R4 = 300, 39                                      # kOhm, U22's divider, 0.1 %
U22_V = 0.6 * (1 + R3 / R4)
U22_ERR = 0.025 + R3 / (R3 + R4) * 2 * (0.001 + 25e-6 * 60)
U22_FB = 20e-9 * R3 * 1000                            # V, by the current at its FB
R_DCIN = 0.090 / 7 + 0.090 / 100 + 0.004              # Ohm, from U22 to the module and back
R1, R2 = 910, 160                                     # kOhm, U23's divider, 0.1 %
U23_V = 0.5 * (1 + R1 / R2)
U23_ERR = 0.01 + 0.005 + 0.005 + R1 / (R1 + R2) * 2 * (0.001 + 25e-6 * 60)
WORN = WIRE + 2 * 0.040                               # Ohm, a wire with its two contacts worn
TINY_I, TINY_V = 0.350, (3.15, 3.45)                  # A, V: the thermal camera's VDD33
HEAD_RUN, HEAD_2 = 2 * 0.050, 0.055                   # A: Ucho's two RP2354B; its petals
HEAD_MAX = 2 * 0.200 * 1.1 / (3.15 * 0.59) + 0.055    # A: both bucks at their limit, the rest [est]
HEAD_V, HEAD_AVDD = (3.135, 3.63), 33 * 220e-6        # V: their 3.3 V; lost in the 33 Ohm

THERMAL = "the thermal camera"
S31 = "the communication module"
# The Báze's own 3.3 V from U23, A at a peak
BAZE_3V3 = [
    (S31 + ", Wi-Fi sending [sheet]", 0.375),
    ("the camera OV5647 [page]", 0.300),
    (THERMAL + "'s VDD33, the shutter moving [est]", (0.600 - 4.7 * 0.023) / 3.3),
    ("the display's logic [sheet]", 0.045),
    ("the radio on port D, sending at 20 dBm [page]", 0.087),
    ("the IMU, SHT45, RTC, buttons, audio microphone [est]", 0.010),
    ("the labels' nine LEDs and the status LED, 1 kOhm each", 10 * (3.3 - 2.0) / 1000),
]
# U22's 5.2 V, W at a peak
BAZE_5V2 = [
    ("the module FET3576-C under stress [sheet]", 5.87),
    ("the rangefinder through U46, < 80 mA [page]", 5.2 * 0.080),
    (THERMAL + "'s VDD50 through U49, <= 23 mA [page]", 5.2 * 0.023),
    ("the beeper, half the time over its 1 kOhm", 5.2 ** 2 / 1000 / 2),
]
# SYS straight, W at a peak (at the load)
BAZE_SYS = [
    ("the backlight U30, 272 mA x 9.6 V [sheet]", 0.272 * 9.6),
    ("the scene's LEDs U31, 162 mA x 13.0 V [sheet]", 0.162 * 13.0),
]
H723 = 0.250
# Each tool: j5, the 3.3 V of the heads' port on its two branches, A; cam2, the second camera's, A;
# j6, the cell's rail through U48, W at the load; ports, what hangs on a small port: (3.3 V in A,
# the rail in W); off, the Báze's own parts not running or not fitted
TOOLS = {
    "none": {},
    "Rys": dict(j6=3.3 * (11 * 0.100 + 0.320 + H723 + 0.030 + 0.010), off=(S31,), notes=[
        "11 ESP32-C5, one of them sending (+0.32 A, body.py) [sheet + est]",
        "its 3.3 V made on the head from the cell's rail on J6, 1.71 A; its data on port B",
        "its motor not chosen, not counted [open]",
        "the communication module is off while Rys measures"]),
    "Netopýr": dict(j5=(HEAD_RUN, HEAD_2), cam2=0.300,
                    ports={"Iljič on port A": (H723 + 0.100, 0.0)}, notes=[
                           "Ucho: the petals ~55 mA [page]; two RP2354B, 50 mA each [est]",
                           "its own camera in the propeller's middle; Iljič as Ariadné [est]",
                           "Datel's knock through U48 [open]"]),
    "Ariadné": dict(ports={"its head on port A": (H723 + 0.100, 0.0)}, notes=[
        "the converter and fronts through the TPS61022, 0.1 A [est]",
        "the STM32H723 at its sheet's maximum; at work ~0.21 A in all (ariadne.out)"]),
    "Jezevec": dict(ports={"its head on port A": (H723, 0.0)}, notes=[
        "the sender's stage, its rail and size [open]"]),
    "Iskra": dict(ports={"Popov on port A": (H723 + 0.050, 2.0),
                         "Předseda's head on port C": (0.0, 3.3 * (2 * 0.100 + 0.320 + H723))},
                  off=(THERMAL,), notes=[
        "Popov: the amplifier's supply at its flyback's size, 2 W, ~1 W by default [page]; the"
        " logic through the SN6505B, 50 mA [est]",
        "Předseda's head: two ESP32-C5, one sending, and its STM32H723, on 3.3 V of its own",
        "no thermal camera"]),
}


def mark(x, lim):
    return "ok" if x <= lim else "OVER"


def budget(tool):
    t = TOOLS[tool]
    ports, off = t.get("ports", {}), t.get("off", ())
    fitted = [(n, x) for n, x in BAZE_3V3 if not n.startswith(off)]
    i_u23 = (sum(i for _, i in fitted) + sum(t.get("j5", ())) + t.get("cam2", 0)
             + sum(i for i, _ in ports.values()))
    p_u22 = sum(p for n, p in BAZE_5V2 if not n.startswith(off))
    p_rail = t.get("j6", 0) + sum(p for _, p in ports.values())
    p_sys = (p_u22 / EFF_U22 + 3.3 * i_u23 / EFF_U23 + sum(p for _, p in BAZE_SYS) / EFF_LED
             + p_rail / EFF_HEAD)
    i_bat = p_sys / V_CELL_EMPTY
    print(f"\n== {tool}")
    for n in t.get("notes", []):
        print(f"  {n}")
    print(f"  U23, 3.3 V: {i_u23:4.2f} A against {U23_MAX} A: {mark(i_u23, U23_MAX)}")
    for u, i in zip(("U44", "U45"), t.get("j5", ())):
        print(f"  J5's 3.3 V through {u}: {i:4.2f} A against {PORT_3V3[0]:4.2f} A:"
              f" {mark(i, PORT_3V3[0])}")
    for name, (i33, p) in ports.items():
        line = f"  {name}:"
        if i33:
            line += f" 3.3 V {i33:4.2f} A against {PORT_3V3[0]:4.2f} A: {mark(i33, PORT_3V3[0])}"
        if p:
            i = p / EFF_HEAD / V_CELL_EMPTY
            line += (f"{';' if i33 else ''} the rail {i:4.2f} A at {V_CELL_EMPTY} V against"
                     f" {PORT_RAIL[0]:4.2f} A: {mark(i, PORT_RAIL[0])}, {i * R_PORT:4.2f} V lost")
        print(line)
    if "j6" in t:
        i6 = t["j6"] / EFF_HEAD / V_CELL_EMPTY
        i_short = i_bat - i6 + U48_LIM[1]
        print(f"  J6, the cell's rail: {i6:4.2f} A at {V_CELL_EMPTY} V against {U48_LIM[0]:4.2f} A:"
              f" {mark(i6, U48_LIM[0])}, {i6 * R_J6:4.2f} V lost; shorted, {i_short:4.2f} A from"
              f" the cell with every other peak: {mark(i_short, BAT_PEAK)}")
        v = V_CELL_EMPTY - U48_LIM[0] * R_J6
        print(f"  at {U48_LIM[0]:4.2f} A the head still gets {v:4.2f} V against its converter's"
              f" {V_HEAD_MIN} V: {mark(V_HEAD_MIN, v)}; a contact {U48_LIM[1] / 14:4.2f} A at"
              f" {U48_LIM[1]:4.2f} A")
    print(f"  from SYS, every peak at once, {p_sys:5.1f} W: {i_bat:4.2f} A from an"
          f" empty cell, {p_sys / V_CELL_FULL:4.2f} A from a full one"
          f" (the BQ25895: {BAT_CONT} A on end, {BAT_PEAK} A for 1 s)")
    print(f"  from the charging cable alone: {P_CABLE[0]:4.1f}-{P_CABLE[1]:4.1f} W"
          f" -> the cell adds {max(0, p_sys - P_CABLE[0] * 0.9):4.1f} W at most")


def switch_peak(v_in, v_out, i_out, coil=8e-6, f=1.2e6, v_d=0.5):
    """The TPS61169's switch at its peak: the coil's mean current and half its ripple."""
    duty = 1 - v_in / (v_out + v_d)
    return v_out * i_out / EFF_LED / v_in + v_in * duty / (coil * f) / 2


if __name__ == "__main__":
    print("== the Báze's own loads")
    for n, i in BAZE_3V3:
        print(f"  3.3 V  {i * 1000:4.0f} mA  {n}")
    for n, p in BAZE_5V2:
        print(f"  5.2 V  {p:4.2f} W   {n}")
    for n, p in BAZE_SYS:
        print(f"  SYS    {p:4.2f} W   {n}")
    p_u22 = sum(p for _, p in BAZE_5V2)
    print(f"  U22: {p_u22 / 5.2:4.2f} A at 5.2 V, {p_u22 / EFF_U22 / V_CELL_EMPTY:4.2f} A from an"
          f" empty cell (its valley limit 8 A)")
    print("== the fuses' limits, least and most")
    for n, r, (lo, hi) in (("a small port's rail", R_RAIL, PORT_RAIL),
                           ("a port's 3.3 V", R_3V3, PORT_3V3),
                           ("U48, J6 and J8", R_U48, U48_LIM)):
        print(f"  {n:21s} {r:4.1f} kOhm: {lo:4.2f}-{hi:4.2f} A")
    print(f"  the way to a small port's unit and back: {R_PORT * 1000:3.0f} mOhm;"
          f" to J6's head: {R_J6 * 1000:2.0f} mOhm")
    lo, hi = U22_V * (1 - U22_ERR) - U22_FB, U22_V * (1 + U22_ERR) + U22_FB
    at_module = lo - BAZE_5V2[0][1] / lo * R_DCIN
    print(f"== U22's 5.2 V: {U22_V:4.2f} V set, {lo:4.2f}-{hi:4.2f} V;"
          f" at the module's pins {at_module:4.2f} V at the least against 5 V:"
          f" {mark(5.0, at_module)}")
    lo, hi = U23_V * (1 - U23_ERR), U23_V * (1 + U23_ERR)
    tiny = lo - TINY_I * 0.071 - WORN * (TINY_I / 4 + (TINY_I + 0.023) / 9)
    print(f"== U23's 3.3 V: {U23_V:4.2f} V set, {lo:4.2f}-{hi:4.2f} V")
    print(f"  the thermal camera's VDD33 behind U47 and J12's cable: {tiny:4.2f} V at the least,"
          f" {hi:4.2f} V at the most, against {TINY_V[0]}-{TINY_V[1]} V:"
          f" {mark(TINY_V[0], tiny)}, {mark(hi, TINY_V[1])}")
    print(f"  the rangefinder's 4.0 V on J13's cable: {0.080 * WORN * (1 + 1 / 5) * 1000:2.0f} mV"
          " lost of it")

    def at_head(i, length):
        wire = WORN + 17.2e-9 * (length - 0.20) / (0.3e-3 * 0.05e-3)
        return lo - 0.135 * i - wire * (i / 2 + (i + HEAD_2) / 8)
    worst = at_head(HEAD_MAX, 0.20) - HEAD_AVDD
    longest = 0.20 + (worst - HEAD_V[0]) / (at_head(HEAD_MAX, 0) - at_head(HEAD_MAX, 1))
    print("  Ucho's RP2354B behind U44 and 20 cm of J5's cable:"
          f" {at_head(HEAD_RUN, 0.20):4.2f} V as they run;"
          f" with both bucks at their limit, {HEAD_MAX:4.2f} A, {worst:5.3f} V at VREG_AVDD"
          f" against {HEAD_V[0]}-{HEAD_V[1]} V: {mark(HEAD_V[0], worst)}, {mark(hi, HEAD_V[1])};"
          f" so a cable of {longest * 100:2.0f} cm at the most")
    print("== the cell and its charging")
    print(f"  F1, the cell's fuse: {FUSE} A on end against the charger's {BAT_CONT} A:"
          f" {mark(BAT_CONT, FUSE)}")
    hours = [CELL_AH * FILL * 3.85 / (p * 0.9 - P_IDLE) for p in P_CABLE]
    print(f"  the charging cable: {R_CABLE[1]:4.2f}-{R_CABLE[0]:4.2f} Ohm, {I_CABLE[0]:3.1f}-"
          f"{I_CABLE[1]:3.1f} A, {P_CABLE[0]:3.1f}-{P_CABLE[1]:4.1f} W at the tool;"
          f" {P_CABLE[0] * 0.9:3.1f}-{P_CABLE[1] * 0.9:3.1f} W behind the charger,"
          f" {P_IDLE:3.1f} W of it for the idling module")
    print(f"  a cell of {CELL_AH} Ah to 4.05 V, the tool off but idling: {hours[1]:3.1f}-{hours[0]:3.1f} h and"
          f" its slow end")
    print("== the converters' coils at their peak")
    buck = 3.0 * 5.5 * 0.92 / 3.15 + 5.5 * 0.573 * 0.427 / (2 * 1.5e6 * 2.2e-6 * 0.8)
    print(f"  U20 at its input's ceiling, 3 A, and SYS at 3.15 V: {buck:3.1f} A against 5.6 A:"
          f" {mark(buck, 5.6)}")
    for name, v_out, i_out, coil, f, sat in (
            ("U22", 5.2, p_u22 / 5.2, 0.8e-6, 1.0e6, 8.0),
            ("U23 at 2 A", 3.34, U23_MAX, 1.2e-6, 2.4e6, 5.1)):
        duty = 1 - V_CELL_EMPTY / v_out
        peak = i_out / (0.9 * (1 - duty)) + V_CELL_EMPTY * duty / (2 * f * coil)
        print(f"  {name} from an empty cell: {peak:3.1f} A against {sat} A: {mark(peak, sat)}")
    print("== the lights' switches at their peak, against 1.2 A at the least")
    for name, v_out, i_out, sys_v in (
            ("the backlight", 9.6, 0.272, (3.5, 3.3)),
            ("the backlight, its string at the most", 10.2, 0.272, (3.0,)),
            ("the same at half", 10.2, 0.136, (3.0,)),
            ("the scene's LEDs", 13.0, 0.162, (3.5, 3.0))):
        print(f"  {name:38s}" + "; ".join(f"SYS {v} V: {switch_peak(v, v_out, i_out):4.2f} A"
                                          for v in sys_v))
    for t in TOOLS:
        budget(t)
