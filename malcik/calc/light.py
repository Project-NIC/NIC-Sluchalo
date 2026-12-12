"""Malčik: the light at the tip — how far it lights a picture. An estimate: neither the LED
nor the camera's module is chosen, and the LEDs' figures here are from no sheet.

An LED that shines to all sides of a half-space gives flux / pi on its axis; the light on
the place falls with the square of the distance. The sensor sees the place through its
lens: the light on it is the place's, times what the place gives back, times what the lens
lets through, over four times the square of the lens's number.

Each line is marked: [sheet] from a datasheet, [est] estimated, [set] chosen here.

Sources:
  OV5640, OmniVision datasheet v2.03, the key specifications: 600 mV/(lux·s).
"""
import math

SENS_V = 0.600           # [sheet] the sensor, V per lux-second
F_NUMBER = 2.8           # [est] the module's lens
LENS_T = 0.9             # [est] what the lens lets through
SCENE = 0.5              # [est] what the place gives back: a light wall
EXPOSURE_S = 1 / 30      # [set] a picture held in the hand
SUMMED = 4               # [est] four points into one of the kept picture
ENOUGH_LUX = 100         # [set] taken as enough for a clean picture held in the hand
VIEW_DEG = 65            # [est] the camera's view, across
V_F = 3.0                # [est] a white LED
LM_PER_W = 120           # [est] a wide mid-power white LED
LEDS = 2                 # the page: one each side of the lens
LOW_MA, HIGH_MA = 10, 100          # [set] each LED: the torch, the picture; for power.py
NARROW_LM, NARROW_DEG = 4.0, 25    # [est] an ordinary 5 mm white LED at 20 mA
DISTANCES_M = (0.1, 0.2, 0.3, 0.5, 1.0, 2.0)
ROOM_M = 2.0


def cone_sr(deg):
    return 2 * math.pi * (1 - math.cos(math.radians(deg / 2)))


def wide_cd(ma, count=1):
    return count * V_F * ma / 1000 * LM_PER_W / math.pi


LIGHTS = (
    (f"a 5 mm LED at 20 mA, inside its {NARROW_DEG}° spot", NARROW_LM / cone_sr(NARROW_DEG)),
    ("the same light spread over the camera's view", NARROW_LM / cone_sr(VIEW_DEG)),
    (f"the two wide LEDs at {LOW_MA} mA each, the torch", wide_cd(LOW_MA, LEDS)),
    (f"the two at {HIGH_MA} mA each, the picture", wide_cd(HIGH_MA, LEDS)),
    ("the two at 150 mA each", wide_cd(150, LEDS)),
)

if __name__ == "__main__":
    print("Malčik, the light on the place, lux; an estimate")
    print(f"  {'':46s} {'cd':>5s} " + " ".join(f"{d:5.1f} m" for d in DISTANCES_M)
          + f"   {ENOUGH_LUX} lux to")
    for name, cd in LIGHTS:
        print(f"  {name:46s} {cd:5.1f} " + " ".join(f"{cd / d ** 2:7.0f}" for d in DISTANCES_M)
              + f"   {math.sqrt(cd / ENOUGH_LUX):8.2f} m")
    spot = math.tan(math.radians(NARROW_DEG / 2)) / math.tan(math.radians(VIEW_DEG / 2))
    print(f"  the 5 mm LED's spot is {100 * spot:.0f} % of the picture's width")
    at_sensor = ENOUGH_LUX * SCENE * LENS_T / (4 * F_NUMBER ** 2)
    mv = at_sensor * EXPOSURE_S * SENS_V * 1000
    print(f"\nat {ENOUGH_LUX} lux on the place the sensor gives {mv:.0f} mV in "
          f"1/{1 / EXPOSURE_S:.0f} s, {mv * SUMMED:.0f} mV with {SUMMED} points summed,\n"
          "before its gain")
    cd = ENOUGH_LUX * ROOM_M ** 2
    print(f"\na flash for {ENOUGH_LUX} lux at {ROOM_M:.0f} m: {cd:.0f} cd; "
          f"{cd * cone_sr(VIEW_DEG):.0f} lm with a lens that puts all of it into the view")
