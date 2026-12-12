"""Malčik: the backlight's driver — an ADI ADP8866 holds each of the display's eight LEDs on
a current sink of its own.

    the system rail --[ straight through, or pumped ]-- VOUT -- the panel's anode
    each of the eight cathodes -- a sink of its own -- ground        the ninth sink: spare

While the rail stands above the LEDs' voltage, what a sink needs and what the pump's
switches drop, the pump does not switch: the rail passes to the anode, and each sink drops
what its LED does not need, as heat. Below that the firmware chooses. The pump allowed: it
makes one and a half times the rail, at 1 MHz, and takes one and a half times the LEDs'
current. The pump held still: nothing switches, and the backlight fades with the cell.

A current is a level: the range's top times the square of code / 127.

Each line is marked: [sheet] from a datasheet, [set] chosen here.

Sources:
  ADP8866, Analog Devices, data sheet Rev. B. The level by the square of a 7-bit code
    (Output Current Settings, equation 2); the ranges (Table 23): LEVEL_SET 000101 is
    19.2 mA a sink. From Table 1: a sink's top 22.5-27.5 mA of 25 mA over the temperature;
    the nine sinks within 1.4 % of each other; the gain goes up when a sink is left with
    200 mV (145-240 mV); the pump's switches 0.5 Ohm passing, 3.0 Ohm at one and a half
    times; it takes 1.2 mA passing, 3.7 mA at one and a half times; 1 MHz; the input
    2.5-5.5 V. 6 V at the most, 125 C at the junction (Table 2). 38.6 C/W to the air
    (Table 3). The gain held or limited by a register (Tables 20, 21).
  The display, Focus LCDs E35RM-I-XS800-N, specification rev. 1.0: eight LEDs, 160 mA
    together (5.3), 3.2 V +-0.3 V (the drawing's note 8); its life falls above 160 mA, and
    no limit is given (5.3).
  nPM1300, PS v1.1: USB's voltage passes to the system rail unregulated and is cut off
    above 5.5 V (6.1.1, 6.1.2).
"""
import math

I_RANGE = 19.2e-3        # [sheet] a sink's top in the range taken, LEVEL_SET 000101
I_DEFAULT = 25.0e-3      # [sheet] a sink's top in the range the chip wakes in
TOL = 0.10               # [sheet] a sink's top, over the temperature
MATCH = 0.014            # [sheet] between the sinks, at the most
CODES = 128              # [sheet]
V_SINK = 0.200           # [sheet] left on a sink when the gain goes up; 0.240 at the most
R_PASS = 0.5             # [sheet] the pump's switches, passing
R_PUMP = 3.0             # [sheet] the same at one and a half times
GAIN = 1.5               # [set] the highest the firmware lets the pump take
I_Q_PASS = 1.2e-3        # [sheet] while it passes
I_Q_PUMP = 3.7e-3        # [sheet] while it pumps
RAIL_USB_MAX = 5.5       # [sheet] the nPM1300 cuts USB off above it; the chip's input ends there
V_IN_MOST = 6.0          # [sheet] the input, at the most
THETA_JA = 38.6          # [sheet] C/W, on the maker's test board
T_J_MAX = 125            # [sheet] working
I_PANEL = 0.160          # [sheet] the eight LEDs together
LEDS = 8
V_LED = (2.9, 3.2, 3.5)  # [sheet] at the full current
CELL_V = (4.2, 3.7, 3.3, 3.0)
USB_V = (5.0, 5.25, 5.5)
T_AIR = 40               # [set] a warm day


def level(code):
    """A, the eight LEDs together."""
    return LEDS * I_RANGE * (code / (CODES - 1)) ** 2


I_TOP = level(CODES - 1)                  # the most the range gives


def still(i, v_led):
    """The lowest rail on which the pump does not switch."""
    return v_led + V_SINK + i * R_PASS


def rail_ma(ma, v, v_led=V_LED[1]):
    """mA from the rail at v for the LEDs' ma together, the pump allowed."""
    if not ma:
        return 0.0
    if v >= still(ma / 1000, v_led):
        return ma + I_Q_PASS * 1000
    return GAIN * ma + I_Q_PUMP * 1000


def heat(ma, v, v_led=V_LED[1]):
    """W left in the chip: what the rail gives less what the LEDs take."""
    return rail_ma(ma, v, v_led) / 1000 * v - ma / 1000 * v_led


if __name__ == "__main__":
    top = I_TOP * 1e3
    print("Malčik, the backlight's driver")
    print(f"a sink's range: {I_RANGE * 1e3:.1f} mA, of the {I_DEFAULT * 1e3:.0f} mA the chip "
          "wakes in\n")
    print("the backlight, the eight LEDs together:")
    print(f"  the range's top: code {CODES - 1}, {top:.1f} mA, "
          f"{100 * I_TOP / I_PANEL:.0f} % of the panel's {I_PANEL * 1e3:.0f} mA;\n"
          f"    {top * (1 + TOL):.0f} mA with the chip's tolerance against it")
    print(f"  in the range the chip wakes in: {LEDS * I_DEFAULT * 1e3:.0f} mA, "
          f"{100 * LEDS * I_DEFAULT / I_PANEL:.0f} % of the panel's figure")
    print(f"  the lowest: code 1, {level(1) * 1e6:.1f} uA, "
          f"{100 * level(1) / I_TOP:.3f} % of the top")
    print(f"  the sinks within {100 * MATCH:.1f} % of each other")
    print("  the light asked for, the code, the current:")
    for share in (1.0, 0.5, 0.25, 0.10, 0.02):
        code = round((CODES - 1) * math.sqrt(share))
        print(f"    {100 * share:3.0f} %   code {code:3d}   {level(code) * 1e3:6.1f} mA")

    print("\nat the top, the rail above which the pump stands still, and the lowest rail on")
    print(f"which {GAIN} times is enough:")
    for v_led in V_LED:
        enough = (v_led + V_SINK + I_TOP * R_PUMP) / GAIN
        print(f"  the LEDs at {v_led} V: {still(I_TOP, v_led):.2f} V; {enough:.2f} V")

    print("\nfrom the rail, mA, the pump allowed, the LEDs at 3.2 V:  "
          + " ".join(f"{v:5.1f} V" for v in CELL_V))
    for name, ma in (("the backlight at the top", top), ("at a quarter of it", top / 4)):
        print(f"  {name:52s} " + " ".join(f"{rail_ma(ma, v):7.0f}" for v in CELL_V))
    print(f"  the pump held still: {top + I_Q_PASS * 1e3:.0f} mA at the most, and the "
          "backlight fades below the\n  rail above")

    print(f"\nthe heat in the chip at the top, and its rise at {THETA_JA} C/W:")
    low = still(I_TOP, V_LED[1]) - 0.01
    for where, v in (("the cell full", CELL_V[0]),) + tuple(("USB", v) for v in USB_V) + (
            ("pumping", round(low, 2)), ("pumping", CELL_V[-1])):
        w = heat(top, v)
        print(f"  {where:13s} {v:4.2f} V: {w:4.2f} W, +{w * THETA_JA:2.0f} C")
    worst = heat(top * (1 + TOL), USB_V[-1], V_LED[0])
    print(f"  the junction at the worst — USB at {USB_V[-1]} V, the LEDs at {V_LED[0]} V, "
          f"the chip's\n  tolerance against it — the air at {T_AIR} C: "
          f"{worst * THETA_JA + T_AIR:.0f} C of {T_J_MAX} C")
    print(f"\nunder USB the rail ends at {RAIL_USB_MAX} V, the top of the chip's working "
          f"input; it bears\n{V_IN_MOST:.0f} V")
