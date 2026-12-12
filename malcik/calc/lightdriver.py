"""Malčik: the light's driver — a TI LM3645 feeds each of the tip's two LEDs from a current
source of its own; two of its four sources are spare.

    the system rail -- L --[ straight through, or lifted ]-- OUT --+-- source 1 -- an LED
                                                                   +-- source 2 -- an LED
                                                                   +-- two sources, spare

While the rail stands above the LEDs' voltage and a source's headroom, the converter does
not switch: the rail passes to OUT, and each source drops what its LED does not need, as
heat. Below that the converter lifts OUT to it. A current is a level: 1.41 mA times the
code, and 0.525 mA.

Each line is marked: [sheet] from a datasheet, [est] estimated, [set] chosen here.

Sources:
  LM3645, TI SNVSCV4 (September 2024). The torch mode: 256 levels a source, 0.525 mA to
    360 mA (6.4.2); the current 1.41 mA x the code + 0.525 mA (6.6, Dx_Torch); +-10 % at the
    top (5.5). A source's headroom 150 mV up to 1 A; the pass switch 35 mOhm (5.5). The
    output's limit comes on at 5.55/5.7/5.85 V (5.5, 6.3.3.3). The input 2.5-5.5 V (5.3).
    0.32 mA while it passes (5.5). 71.9 C/W to the air (5.4); 125 C at the junction (5.3).
    Over 85 % in the torch mode at 100 mA (1).
  nPM1300, PS v1.1: USB's voltage passes to the system rail unregulated and is cut off
    above 5.5 V (6.1.1, 6.1.2).
  The tip's LEDs, their number and currents: light.py.
"""
import light

STEP = 1.41e-3           # [sheet] A a code
ZERO = 0.525e-3          # [sheet] the level of code 0
CODES = 256              # [sheet]
V_HEAD = 0.150           # [sheet] across a source
R_PASS = 0.035           # [sheet] the pass switch
I_Q = 0.32e-3            # [sheet] while it passes
OVP_MIN = 5.55           # [sheet] the output's limit, at the least
RAIL_USB_MAX = 5.5       # [sheet] the nPM1300 cuts USB off above it
THETA_JA = 71.9          # [sheet] C/W, on the maker's test board
T_J_MAX = 125            # [sheet] working
EFF_BOOST = 0.85         # [sheet] "over 85 %" in the torch mode at 100 mA
V_TIP = 3.1              # [est] a tip's LED at its raised current
CELL_V = (4.2, 3.7, 3.3, 3.0)
USB_V = (5.0, 5.25, 5.5)
T_AIR = 40               # [set] a warm day


def level(code):
    return ZERO + STEP * code


def code_for(ma):
    return round((ma / 1000 - ZERO) / STEP)


def rail_ma(loads, v):
    """mA from the rail at v for loads of (mA, the load's voltage), each on a source."""
    if not loads:
        return 0.0
    total = sum(ma for ma, _ in loads)
    need = max(v_load for _, v_load in loads) + V_HEAD
    if v - total / 1000 * R_PASS >= need:
        return total + I_Q * 1000
    return total * need / (EFF_BOOST * v)


def heat(loads, v):
    """W left in the chip while it passes: what the rail gives less what the loads take."""
    return sum(ma / 1000 * (v - v_load) for ma, v_load in loads)


if __name__ == "__main__":
    ways = (("as a torch", light.LOW_MA), ("raised", light.HIGH_MA))
    print("Malčik, the light's driver")
    print(f"a source's levels: {STEP * 1e3:.2f} mA apart, from {ZERO * 1e3:.3f} mA to "
          f"{level(CODES - 1) * 1e3:.0f} mA\n")
    print("each of the two LEDs:")
    for name, ma in ways:
        code = code_for(ma)
        print(f"  {name:10s} asked {ma:3d} mA: code {code:2d}, {level(code) * 1e3:5.1f} mA")

    print(f"\nthe rail above which nothing switches, the LEDs at {V_TIP} V [est]:")
    for name, ma in ways:
        total = light.LEDS * ma / 1000
        print(f"  {name:10s} {V_TIP + V_HEAD + total * R_PASS:.2f} V")

    print("\nfrom the rail, mA, the two together:  " + " ".join(f"{v:5.1f} V" for v in CELL_V))
    for name, ma in ways:
        loads = [(ma, V_TIP)] * light.LEDS
        print(f"  {name:33s} " + " ".join(f"{rail_ma(loads, v):7.0f}" for v in CELL_V))

    raised = [(light.HIGH_MA, V_TIP)] * light.LEDS
    print(f"\nthe heat in the chip, the two raised, and its rise at {THETA_JA} C/W:")
    for v in (CELL_V[0],) + USB_V:
        w = heat(raised, v)
        where = "the cell full" if v == CELL_V[0] else "USB"
        print(f"  {where:13s} {v:4.2f} V: {w:4.2f} W, +{w * THETA_JA:2.0f} C")
    worst = heat(raised, USB_V[-1]) * THETA_JA + T_AIR
    print(f"  the junction at the worst of these, the air at {T_AIR} C: {worst:.0f} C "
          f"of {T_J_MAX} C")
    print(f"\nunder USB the rail ends at {RAIL_USB_MAX} V; the output's limit comes on at "
          f"{OVP_MIN} V at the least")
