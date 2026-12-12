"""The Báze's power budget, head by head — what each rail carries at a peak, against its part.

Every load is marked: [sheet] from a datasheet, [page] from this project's pages, [est] estimated,
[open] not known yet. Peaks are added as if they met; the converters' efficiencies are rough.
Sources:
  FET3576-C   Forlinx's manual V1.6, 2.3 and chapter 6: 5.87 W under stress, 3.66 W at the start
  S31         ESP32-S31-WROOM-1U datasheet pre-release v0.5, Table 6-4: 375 mA (802.11b, 20 dBm);
              Table 6-6: 255 mA (Bluetooth Classic, 11 dBm)
  OV5647      ~300 mA at a peak (Arducam's figure, ../HARDWARE.md, The camera)
  Tiny1-C     240 mW typical, 600 mW while the shutter moves (InfiRay's product page); VDD50 at
              most 23 mA (../HARDWARE.md, U49), the rest taken on VDD33 [est]
  STM32H723   DS13313 Rev 5, Table 20: 550 MHz, all peripherals on, 250 mA max at TJ 25 °C
  ESP32-C5    87 mA receiving (its datasheet v1.5, Table 5-7), 100 mA taken (../../rys/calc/body.py)
  TPS63020    SLVS916I: 2 A at 3.3 V from VIN > 2.5 V
  TPS22918    SLVSD76C: 2 A continuous
  TPS61022    SLVSDX7D: 94.7 % at 3.6 -> 5 V, 3 A
  TPS61169    SNVSA40B: the backlight 272 mA in a 9.6 V string; 85 % taken [est]
  BQ25895     SLUSC88C 7.3: the battery's discharge 6 A continuous, 9 A for up to 1 s; the input
              ceiling at RILIM 130 Ohm 2.46-3.0 A (320-390 A*Ohm)
"""
V_CELL_EMPTY, V_CELL_FULL = 3.0, 4.1
EFF_U22, EFF_U23, EFF_LED, EFF_HEAD = 0.947, 0.90, 0.85, 0.85
U23_MAX, U44_MAX, U48_MAX = 2.0, 2.0, 3.5           # A, U48 for the largest head
BAT_CONT, BAT_PEAK = 6.0, 9.0                         # A
USB_MIN, USB_MAX = 320 / 130, 390 / 130               # A at 5 V

# The Báze's own 3.3 V from U23, A at a peak
BAZE_3V3 = [
    ("the communication module, Wi-Fi sending [sheet]", 0.375),
    ("the camera OV5647 [page]", 0.300),
    ("the thermal camera's VDD33, the shutter moving [est]", (0.600 - 4.7 * 0.023) / 3.3),
    ("the display's logic [open: Riverdi's sheet; 50 mA taken]", 0.050),
    ("the radio's module, sending at 20 dBm [page]", 0.087),
    ("the IMU, SHT45, RTC, buttons, audio microphone, U51 [est]", 0.010),
]
# U22's 5.2 V, W at a peak
BAZE_5V2 = [
    ("the module FET3576-C under stress [sheet]", 5.87),
    ("the rangefinder through U46, < 80 mA [page]", 5.2 * 0.080),
    ("the thermal camera's VDD50 through U49, <= 23 mA [page]", 5.2 * 0.023),
]
# SYS straight, W at a peak (at the load)
BAZE_SYS = [
    ("the backlight U30, 272 mA x 9.6 V [sheet]", 0.272 * 9.6),
    ("the scene's LEDs U31 at full [page]", 1.8),
]
H723 = 0.250
# A small head lives on U44's 3.3 V; a head that takes much takes the cell's rail through U48
HEADS = {   # name: (3.3 V through U44 in A, the cell's rail through U48 in W at the load, notes)
    "none": (0.0, 0.0, []),
    "Rys": (0.0, 3.3 * (11 * 0.100 + 0.320 + H723 + 0.030 + 0.010 + 0.003),
            ["11 ESP32-C5 receiving, one more sending (+0.32 A, body.py) [sheet + est]",
             "its 3.3 V made on the head from the cell's rail, 1.71 A",
             "the communication module is off while Rys measures"]),
    "Ucho (Netopýr)": (0.055 + 0.050, 0.0,
                       ["the petals ~55 mA [page]; the RP2354B 50 mA [open: RP2350's sheet]",
                        "Datel's knock from SYS [open]"]),
    "Ariadné": (H723 + 0.100, 0.0, ["the converter and fronts through the TPS61022, 0.1 A [est]"]),
    "Jezevec": (H723, 0.0, ["the sender's stage, its rail and size [open]"]),
    "Popov, 1 W": (H723 + 0.050, 1.0, ["the logic through the SN6505B, 50 mA [est]"]),
    "Popov, 4 W": (H723 + 0.050, 4.0, []),
    "Popov, 8 W": (H723 + 0.050, 8.0, []),
}


def mark(x, lim):
    return "ok" if x <= lim else "OVER"


def budget(head):
    i_head, p_rail, notes = HEADS[head]
    own = BAZE_3V3[1:] if head == "Rys" else BAZE_3V3
    i_u23 = sum(i for _, i in own) + i_head
    p_u22 = sum(p for _, p in BAZE_5V2)
    p_sys = (p_u22 / EFF_U22 + 3.3 * i_u23 / EFF_U23 + sum(p for _, p in BAZE_SYS) / EFF_LED
             + p_rail / EFF_HEAD)
    i_rail = p_rail / EFF_HEAD / V_CELL_EMPTY
    print(f"\n== {head}")
    for n in notes:
        print(f"  {n}")
    print(f"  U23, 3.3 V: {i_u23:4.2f} A (the head {i_head:4.2f} A through U44)"
          f"  against {U23_MAX} A: {mark(i_u23, U23_MAX)}; U44 {mark(i_head, U44_MAX)}")
    if p_rail:
        print(f"  U48, the cell's rail: {i_rail:4.2f} A at {V_CELL_EMPTY} V"
              f"  against ~{U48_MAX} A: {mark(i_rail, U48_MAX)}")
    print(f"  from SYS, every peak at once, {p_sys:5.1f} W: {p_sys / V_CELL_EMPTY:4.2f} A from an"
          f" empty cell, {p_sys / V_CELL_FULL:4.2f} A from a full one"
          f" (the BQ25895: {BAT_CONT} A on end, {BAT_PEAK} A for 1 s)")
    print(f"  from the adapter alone: {5 * USB_MIN:4.1f}-{5 * USB_MAX:4.1f} W"
          f" -> the cell adds {max(0, p_sys - 5 * USB_MIN * 0.9):4.1f} W at most")
    return p_sys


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
    for h in HEADS:
        budget(h)
