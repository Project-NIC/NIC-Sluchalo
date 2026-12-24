"""Malčik: the power from the cell — what each part takes, the sums against the nPM1300's
1 A from the cell, the worst cases by what the firmware lets on together, and the hours a
cell lasts.

Each line is marked: [sheet] from a datasheet, [est] estimated — to replace when the part is
chosen or measured.

Sources:
  STM32H723: ST DS13313 Rev 5, Table 21 (run from flash, the core regulator on, peripherals
    off): 29 mA at 144 MHz, 42.5 mA at 200 MHz — taken by the core's regulator, here from the
    pins' 1.8 V inside the chip. At 550 MHz, its highest: 145 mA, and 220 mA with every
    peripheral on (typical; 270 and 360 mA at the most at 85 °C). The 100-pin package
    brings out no pin for the regulator's input (Table 7).
  STM32H7A3: ST DS13195 Rev 8, Table 34 (run from its fast memory, the core regulator on):
    34 mA at 160 MHz with the peripherals off; at 280 MHz, its highest, 69.5 mA, and
    133.5 mA with every peripheral on (typical) — taken by the core's regulator, here from
    the pins' 2.0 V inside the chip: the 144-pin package without the converter brings out
    no pin for the regulator's input (Table 7). Its clocks are not settled.
  The SD NAND, CS CSNP1GCR01-BOW, datasheet V1.1, 4: 15 mA typical, 25 mA at the most.
  The display, Focus LCDs E35RM-I-XS800-N, specification rev. 1.0: the logic 13 mA typical,
    26 mA at the most at 3.3 V (5.2); the backlight 160 mA at 3.2 V (5.3).
  The radio, RAK3172-T, the maker's datasheet page (3 Dec 2026): 87 mA sending at 20 dBm,
    5.22 mA listening. At 22 dBm the page gives nothing; 111 mA is the Seeed Wio-E5's figure,
    the same chip (datasheet V1.0).
  ESP32-S31-WROOM-1, datasheet pre-release v0.5 (2026-09-18), peaks. Table 6-4: sending
    802.11b at 20 dBm 375 mA, 802.11n HT20 at 16 dBm 295 mA; receiving 119.5 mA at the most.
    Table 6-6: classic Bluetooth sending at 0 dBm 170 mA (at 7 dBm 187.4 mA, at 11 dBm
    255 mA), receiving 99.1 mA.
  ESP32-MINI-1, the other module the pads take: at or under these but for 802.11b, 379 mA
    (datasheet v1.8, Table 16; the chip's datasheet v5.3, Table 5-4: Bluetooth sending at
    0 dBm 130 mA, receiving 95-100 mA).
  The band's duty: ERC/REC 70-03, Annex 1, h1.7 — a tenth of the time at the most.
  The rangefinder: not chosen; under 100 mA at 3.3 V is the Meskernel LDL-T's table.
  The camera: not chosen; the candidate, the OV5640, takes 140 mA at the most on its lines'
    supply, its core fed from there by its own regulator, and 40 mA on its analog side
    (datasheet v2.03, table 8-3): here the first from the H7A3's buck, the second from
    3.3 V. Its focusing coil: the sensor's driver sinks 100 mA at the most (3.3); the
    module's own coil is not known, so the most is counted, from 3.3 V.
  nPM1300, PS v1.1: 1 A from the cell into the system rail, the most advised (6.2.11,
    Table 16); its limiter at 1460 mA typical (6.2.12). Each of its two bucks gives
    200 mA and holds its voltage within 5 % (6.3): one for each processor. The H7A3's at
    2.0 V, the lowest of its start-up voltages that keeps its highest clock (Table 19;
    DS13195 Rev 8, Table 24: 1.71 V); the H723's at 1.8 V, with the converter's IOVDD,
    1.65-1.95 V (Table 18; TI ADS127L14, SBASAM0B, 5.3; DS13313 Rev 5, Table 13: 1.7 V).
  The white LEDs: their number and two currents are set in light.py; no part is chosen.
  The backlight's driver, ADI ADP8866: backlight.py — the rail straight through while it
    stands above the LEDs' voltage, pumped to one and a half times below it.
  The light's driver, TI LM3645: lightdriver.py — the rail straight through while it
    stands above the LEDs' voltage, lifted below it.
"""

import backlight
import light
import lightdriver

LIMIT_A = 1.0            # [sheet] the cell into the system rail
EFF_3V3 = 0.90           # [est] the TPS63020, the system rail to 3.3 V
V_H7A3 = 2.0             # [set] the H7A3's pins, and its core's regulator with them
V_H723 = 1.8             # [set] the H723's, and the converter's IOVDD
EFF_PINS = 0.88          # [est] the nPM1300's buck, the system rail to the pins' voltage
BUCK_MA = 200            # [sheet] each of the nPM1300's two bucks
ON_PINS_MA = 10          # [est] what else hangs on the H7A3's pins: lines, sensors
ON_H723_MA = 10          # [est] the converter's IOVDD, its oscillator, the lines between
CELL_V = (4.2, 3.7, 3.3, 3.0)
CELL_NOMINAL_V = 3.7
CELLS_MAH = (1000, 2000, 3000)


def at_3v3(ma):
    """W from the system rail for a load of ma at 3.3 V."""
    return 3.3 * ma / 1000 / EFF_3V3


def core(ma, volts):
    """W from the system rail for ma taken from a processor's buck at volts."""
    return volts * ma / 1000 / EFF_PINS


# name, W from the system rail, mA straight from the system rail; a part on a driver of
# LEDs: name, 0, the LEDs' mA, the driver
BACKLIGHT, TIP = "the backlight's driver", "the light's driver"
H723_MA = {144: 29.0, 200: 42.5, 550: 220.0}   # [sheet] at 550 MHz every peripheral on
H723_550_BARE_MA = 145.0                       # [sheet] at 550 MHz, its peripherals off
H7A3_MA = {160: 34.0, 280: 133.5}              # [sheet] at 280 MHz every peripheral on
AT7, AT2 = f"at {V_H7A3:.1f} V", f"at {V_H723:.1f} V"
H723_144 = (f"the H723 at 144 MHz [sheet {H723_MA[144]:g} mA, {AT2}]", core(H723_MA[144], V_H723), 0)
H723_200 = (f"the H723 at 200 MHz [sheet {H723_MA[200]:g} mA, {AT2}]", core(H723_MA[200], V_H723), 0)
H723_550 = (f"the H723 at 550 MHz, every peripheral on [sheet {H723_MA[550]:g} mA, {AT2}]",
            core(H723_MA[550], V_H723), 0)
H7A3_160 = (f"the H7A3 at 160 MHz [sheet {H7A3_MA[160]:g} mA, {AT7}]", core(H7A3_MA[160], V_H7A3), 0)
H7A3_280 = (f"the H7A3 at 280 MHz, every peripheral on [sheet {H7A3_MA[280]:g} mA, {AT7}]",
            core(H7A3_MA[280], V_H7A3), 0)
ANALOG = ("the plate's and the coil's amplifiers, the converter [est 6 mA]", at_3v3(6), 0)
LCD_TYP = ("the display's logic [sheet 13 mA typical]", at_3v3(13), 0)
LCD_MAX = ("the display's logic [sheet 26 mA at the most]", at_3v3(26), 0)
BL_MA = backlight.I_TOP * 1000   # the most its range gives
BL_FULL = (f"the backlight at its most [{BL_MA:.0f} mA, backlight.py]", 0.0, BL_MA, BACKLIGHT)
BL_QUARTER = ("the backlight at a quarter of it", 0.0, BL_MA / 4, BACKLIGHT)
RADIO_RX = ("the radio listening [sheet 5.22 mA]", at_3v3(5.22), 0)
RADIO_TX20 = ("the radio sending at 20 dBm [sheet 87 mA]", at_3v3(87), 0)
RADIO_TX22 = ("the radio sending at 22 dBm [111 mA, the Wio-E5's sheet]", at_3v3(111), 0)
LED_LOW = (f"the two white LEDs as a torch [set {light.LOW_MA} mA each; not chosen]",
           0.0, light.LEDS * light.LOW_MA, TIP)
LED_HIGH = (f"the two raised for a picture [set {light.HIGH_MA} mA each; not chosen]",
            0.0, light.LEDS * light.HIGH_MA, TIP)
BEEPER = ("the beeper [est 10 mA]", at_3v3(10), 0)
FLASH = ("the SD NAND writing [sheet 25 mA at the most]", at_3v3(25), 0)
RANGE = ("the rangefinder [under 100 mA, the LDL-T's table; not chosen]", at_3v3(100), 0)
CAMERA_PINS_MA, CAMERA_ANALOG_MA = 140, 40
CAMERA = (f"the camera, the OV5640 as the candidate [sheet {CAMERA_PINS_MA} mA on the H7A3's buck, "
          f"{CAMERA_ANALOG_MA} mA analog]",
          core(CAMERA_PINS_MA, V_H7A3) + at_3v3(CAMERA_ANALOG_MA), 0)
COIL_MA = 100
COIL = (f"the camera's focusing coil [sheet {COIL_MA} mA, the most its driver sinks]",
        at_3v3(COIL_MA), 0)
ESP_RX = ("the ESP32-S31 module receiving [sheet 119.5 mA]", at_3v3(119.5), 0)
ESP_TX_N = ("the ESP32-S31 module sending 802.11n [sheet 295 mA peak]", at_3v3(295), 0)
ESP_TX_B = ("the ESP32-S31 module sending 802.11b [sheet 375 mA peak]", at_3v3(375), 0)
ESP_BT_RX = ("the ESP32-S31 module receiving Bluetooth [sheet 99.1 mA]", at_3v3(99.1), 0)
ESP_BT_TX = ("the ESP32-S31 module sending Bluetooth at 0 dBm [sheet 170 mA]", at_3v3(170), 0)
RADIO_DUTY = 0.10        # [rule] the band's limit on one transmitter

def cell_ma(parts, v):
    plain = [p for p in parts if len(p) == 3]
    lit = sum(p[2] for p in parts if len(p) == 4 and p[3] == BACKLIGHT)
    tip = [(p[2], lightdriver.V_TIP) for p in parts if len(p) == 4 and p[3] == TIP]
    return (sum(w for _, w, _ in plain) / v * 1000 + sum(ma for _, _, ma in plain)
            + backlight.rail_ma(lit, v) + lightdriver.rail_ma(tip, v))


STATES = (
    ("finding a cable, outdoors: the backlight full, the LED on",
     (H723_144, H7A3_160, ANALOG, LCD_TYP, BL_FULL, RADIO_RX, LED_LOW, BEEPER)),
    ("finding a cable, indoors: the backlight at a quarter, the LED off",
     (H723_144, H7A3_160, ANALOG, LCD_TYP, BL_QUARTER, RADIO_RX, BEEPER)),
    ("the same outdoors, the radio sending at 22 dBm",
     (H723_144, H7A3_160, ANALOG, LCD_TYP, BL_FULL, RADIO_TX22, LED_LOW, BEEPER)),
    ("the headphones on: outdoors, the ESP32 sending Bluetooth all the time",
     (H723_144, H7A3_160, ANALOG, LCD_TYP, BL_FULL, RADIO_RX, LED_LOW, BEEPER, ESP_BT_TX)),
    ("a phone on Wi-Fi: outdoors, the ESP32 sending 802.11n",
     (H723_144, H7A3_160, ANALOG, LCD_TYP, BL_FULL, RADIO_RX, LED_LOW, BEEPER, ESP_TX_N)),
    ("the distance mode: outdoors, the rangefinder on",
     (H723_144, H7A3_160, ANALOG, LCD_TYP, BL_FULL, RADIO_RX, LED_LOW, BEEPER, RANGE)),
    ("finding a cable, outdoors, both processors at their highest all the time",
     (H723_550, H7A3_280, ANALOG, LCD_TYP, BL_FULL, RADIO_RX, LED_LOW, BEEPER)),
)
HOURS = (STATES[0], STATES[1], STATES[3], STATES[6])

# The worst cases. What the tool does by itself, each part at its worst and all at once; on
# top of it the three loads the firmware can hold apart: the radio sending, the ESP32 by the
# way it is used, the rangefinder.
WORST_REST = (ANALOG, LCD_MAX, BL_FULL, LED_LOW, BEEPER, FLASH)
# The magnifier or a picture: the camera on, the light raised; the radio listens and the
# rangefinder waits.
PICTURE_REST = (ANALOG, LCD_MAX, BL_FULL, LED_HIGH, BEEPER, FLASH, CAMERA, COIL, RADIO_RX)
CLOCKS = (("the H723 at 200 MHz, the H7A3 at 160 MHz", (H723_200, H7A3_160)),
          ("both at their highest, every peripheral on", (H723_550, H7A3_280)))
ESP_WAYS = (
    ("the ESP32 held off", None, None),
    ("the ESP32 on Bluetooth", ESP_BT_TX, ESP_BT_RX),
    ("the ESP32 on Wi-Fi, 802.11n", ESP_TX_N, ESP_RX),
    ("the ESP32 on Wi-Fi, 802.11b", ESP_TX_B, ESP_RX),
)


def worst(processors, esp_tx, esp_rx, together, rangefinder, v):
    """The largest current from the cell: both radios sending at once, or in turn."""
    base = processors + WORST_REST + ((RANGE,) if rangefinder else ())
    if esp_tx is None:
        return cell_ma(base + (RADIO_TX22,), v)
    if together:
        return cell_ma(base + (RADIO_TX22, esp_tx), v)
    return max(cell_ma(base + (RADIO_TX22, esp_rx), v),
               cell_ma(base + (RADIO_RX, esp_tx), v))


if __name__ == "__main__":
    print("Malčik, the power from the cell")
    print(f"the chains, estimated: to 3.3 V {EFF_3V3:.2f}, the two bucks {EFF_PINS:.2f}, "
          f"the light's driver lifting {lightdriver.EFF_BOOST:.2f} [sheet];\nthe backlight's "
          f"pump takes {backlight.GAIN} times its LEDs' current when it pumps [sheet]\n")
    print("each part, from the system rail:")
    for part in (H723_144, H723_200, H7A3_160, ANALOG, LCD_TYP, LCD_MAX, BL_FULL, BL_QUARTER,
                        RADIO_RX, RADIO_TX20, RADIO_TX22, LED_LOW, LED_HIGH, BEEPER, FLASH,
                        RANGE, ESP_RX,
                        ESP_TX_N, ESP_TX_B, ESP_BT_RX, ESP_BT_TX, H723_550, H7A3_280,
                        CAMERA, COIL):
        name, w = part[:2]
        what = f"{w:5.3f} W" if len(part) == 3 else f"{part[2]:5.0f} mA on its driver"
        print(f"  {name:70s} {what}")
    print(f"\nfrom the cell, mA, against the {LIMIT_A * 1000:.0f} mA; * is over it:")
    print(f"  {'':70s} " + " ".join(f"{v:5.1f} V" for v in CELL_V))
    for title, parts in STATES:
        cells = []
        for v in CELL_V:
            ma = cell_ma(parts, v)
            cells.append(f"{ma:6.0f}{'*' if ma > LIMIT_A * 1000 else ' '}")
        print(f"  {title:70s} " + " ".join(cells))
    low = CELL_V[-1]
    print(f"\nthe worst cases, mA from the cell at {low} V: the display's logic at its most, "
          "the backlight\nfull, the LEDs as a torch, the beeper, the SD NAND writing, the "
          "radio at 22 dBm; "
          "* is over the limit:")
    heads = ("at once", "at once, +range", "in turn", "in turn, +range")
    for clock, processors in CLOCKS:
        print(f"  {clock:46s}" + " ".join(f"{h:>16s}" for h in heads))
        for name, tx, rx in ESP_WAYS:
            cells = []
            for together, rangefinder in ((True, False), (True, True), (False, False),
                                          (False, True)):
                ma = worst(processors, tx, rx, together, rangefinder, low)
                cells.append(f"{ma:15.0f}{'*' if ma > LIMIT_A * 1000 else ' '}")
            print(f"    {name:44s}" + " ".join(cells))
    print("  at once: the radio and the ESP32 sending together; in turn: one sends, the other "
          "listens")
    held = backlight.rail_ma(BL_MA, low) - (BL_MA + backlight.I_Q_PASS * 1000)
    print(f"  the backlight's pump is counted on; held still, each case takes {held:.0f} mA "
          "less and the\n  backlight fades")
    print(f"\nthe magnifier or a picture, mA from the cell at {low} V: the same, the camera "
          "on, the light\nraised, the radio listening, the rangefinder waiting:")
    for clock, processors in CLOCKS:
        print(f"  {clock}")
        for name, tx, _ in ESP_WAYS:
            ma = cell_ma(processors + PICTURE_REST + ((tx,) if tx else ()), low)
            print(f"    {name:44s}{ma:15.0f}{'*' if ma > LIMIT_A * 1000 else ' '}")
    print(f"\nthe two bucks, mA against the {BUCK_MA} mA of each; * is over it:")
    print(f"  the H723's, {AT2}, with {ON_H723_MA} mA for the converter's logic and its oscillator [est]:")
    for name, ma in (("at 144 MHz", H723_MA[144]), ("at 200 MHz", H723_MA[200]),
                     ("at 550 MHz, its peripherals off", H723_550_BARE_MA),
                     ("at 550 MHz, every peripheral on", H723_MA[550])):
        ma += ON_H723_MA
        print(f"    {name:62s}{ma:6.0f}{'*' if ma > BUCK_MA else ' '}")
    print(f"  the H7A3's, {AT7}, with {ON_PINS_MA} mA for what else hangs on its pins [est]:")
    for name, cpu, cam in (
            ("at 160 MHz", H7A3_MA[160], 0),
            ("at 160 MHz, the camera on", H7A3_MA[160], CAMERA_PINS_MA),
            ("at 280 MHz, every peripheral on", H7A3_MA[280], 0),
            ("at 280 MHz, every peripheral on, the camera on", H7A3_MA[280], CAMERA_PINS_MA)):
        ma = cpu + cam + ON_PINS_MA
        print(f"    {name:62s}{ma:6.0f}{'*' if ma > BUCK_MA else ' '}")
    tx_more = (cell_ma((RADIO_TX22,), CELL_NOMINAL_V) - cell_ma((RADIO_RX,), CELL_NOMINAL_V))
    print(f"\nthe radio sending a tenth of the time, the band's limit: "
          f"{tx_more * RADIO_DUTY:.0f} mA more on the average at {CELL_NOMINAL_V} V")
    print(f"\nthe hours on a cell, at {CELL_NOMINAL_V} V:")
    print(f"  {'':70s} " + " ".join(f"{c:5d} mAh" for c in CELLS_MAH))
    for title, parts in HOURS:
        ma = cell_ma(parts, CELL_NOMINAL_V)
        print(f"  {title:70s} " + " ".join(f"{c / ma:9.1f}" for c in CELLS_MAH))
