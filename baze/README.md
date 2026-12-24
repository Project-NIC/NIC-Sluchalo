<div align="center">

# Báze

**The main board every tool plugs into.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

The common part of NIC-Sluchalo's tools: the board with the processor module, the power, the
display, the cameras, the communication module, the buttons — and the port the heads plug into. A
tool is the Báze and its head behind its front mask.

| file | what |
|---|---|
| `HARDWARE.md` | the netlist by chapters: power, cameras, display, **the heads' port and the small ports**, lights, the communication module, buttons, sensors, switching, the FET3576-C's pins, the module's system, the board's shape and layers |
| `DRIVER.md` | the heads' driver, described: how a head's data get from the cable to our program |
| `SETTINGS.md` | the menu, the presets, the buttons' short and long presses, the power management and the sounds — one settings table |
| `pins.svg` | the module's four connectors, P1–P4: the Báze's pins, the free ones marked; drawn by `calc/pins.py` |
| `board.svg` | the main board's plan in the box, with its large parts; drawn by `calc/board.py` |
| `KURANTY.md` | every clock: each head's own oscillator and the clock its packets go on; the strobe |
| `konstrukce/valenki.md` | what touches the surface; the box and the masks to come |
| `calc/` | `supply.py` and `surge.py` (the 3.3 V branch, the petals' filter); `power.py` (the power budget, tool by tool, against every fuse); `face.py` (the cameras' strip beside each head); `speaker.py` (why no speaker: its field at the heads' coils, and the beeper's); `pins.py` (draws `pins.svg`, stops if its pins differ from the schematic's table); `board.py` (draws `board.svg`, says what collides); `heat.py` (how warm the closed box gets); `traces.py` (the widths of the fast traces) |
| `baze.jpg` | its picture |

## Decided

- **Forlinx's FET3576J-C (the Rockchip RK3576J), −40 to +85 °C,** on four 100-pin board-to-board
  sockets, 0.4 mm ([`WHY.md`](WHY.md); `HARDWARE.md`, *The module*).
- **The system:** a small Linux built by Buildroot on Rockchip's kernel, lying twice on the eMMC,
  read-only (`HARDWARE.md`, *The module's system*).
- **The main board** behind the display, the cell upright beside it; every part on the head's side,
  four layers, an aluminium sheet over the module ([`board.svg`](board.svg); `HARDWARE.md`, *The
  board*).
- **The power:** one Li-pol cell of 10 Ah, 37 Wh, on a connector and behind a fuse, charged to
  4.0–4.1 V by the **TI BQ25895** (its battery switch the tool's main switch, its registers kept
  through the off) over **a magnetic connector in the side wall,** watertight, with a ready-made
  cable to an ordinary USB adapter; the same cable carries the data of a computer; the cell measured
  by a **MAX17055**; **TPS61022** 5.2 V for the module and, through an LDO each, the rangefinder and
  the thermal camera; **TPS63020** 3.3 V for the rest; both converters in forced PWM.
- **The display:** Riverdi RVT70HSMNWN00, without touch — 7", 1024 × 600, MIPI DSI;
  its backlight on our TPS61169, dimmed by a DC current.
- **The box, small:** the display's outline (164.90 × 100.00 mm, Riverdi's sheet Rev 1.0) with ~1 cm
  above and below and a **4 cm strip on each side for the buttons** — about **245 × 122 mm**; a
  plastic back with two grips. A head may be larger; its own cover takes the difference. **Four
  buttons on each side, alike, their labels on the box** and lit from behind — clear places in the
  foil's print, or a translucent plastic pressed into the moulding; labels drawn on the display only
  as an option, off by default, for they take room from the picture and glow at night. The arrows on
  one side — the firmware turns their meaning with the screen, so each still goes the way its print
  points; the menu and the functions on the other, as symbols that read either way up. The layout
  the same for either hand, with no setting to swap the sides and one set of labels. **Every head
  centred on the box's centre** — Rys's Nožka, Netopýr's propeller, Ariadné's rod — **and beside it
  the cameras' strip,** the same on every tool
  ([`konstrukce/valenki.md`](konstrukce/valenki.md#the-cameras-strip)). **Two designs of the screen,
  upright and level,** each drawn for its shape, not cut from the other, chosen by the Báze's motion
  sensor as the tool is held, and lockable in the settings; the RK3576's 2D engine, RGA, turns a
  picture by 0, 90, 180 or 270° (its datasheet Rev 1.6, 1.2.6).
- **The cameras, in one strip** of 2.5 × 6 cm at the side of the front, open in every head's cover:
  the OV5647 Pi camera on CSI with the scene's LEDs around it, the InfiRay Tiny1-C thermal camera on
  SPI and the rangefinder; the two pictures laid over each other. All but the Pi camera, which has
  its own flex, on one small board, joined to the Báze by two flat cables. **Netopýr has a camera of
  its own** besides, in the propeller's middle; Iskra goes without the thermal one.
- **The heads' port:** sixteen lines and the head's clock into the RK3576's FlexBUS1, the packets in
  bursts under RTS and CTS, each with its header and CRC; two UARTs, the reset, the strobe and SWD;
  every signal at 1.8 V, the power 3.3 V, on one flat cable of 40 wires. Beside it a connector of
  two contacts with the cell's rail, for a head that takes much. **Four small ports, A–D,** at
  3.3 V, each on a flat cable of 24 wires: a UART, the reset, BOOT and the strobe, on B an SPI too;
  on each the cell's rail and 3.3 V, each through its own fuse.
- **The communication module** ESP32-S31-WROOM-1U, for Wi-Fi to a phone and for the Bluetooth
  headphones, on the RK3576's second USB (ESP-Hosted) and loaded over it; its antenna flat, inside
  on the plastic wall. The same pads take the -1, which has an antenna of its own.
- **An optional sub-GHz radio on port D,** 869.4–869.65 MHz (500 mW e.r.p., duty ≤ 10 %;
  CEPT ERC/REC 70-03, its current edition to check): a RAK3172-T on a small board of its own
  (`HARDWARE.md`, *The radio*), its antenna inside as well. The firmware finds the module at
  the start and uses it if fitted — Ariadné's link to Popov through a building, where 2.4 GHz
  fails.
- **Eight buttons** — snap domes on two small boards right under the front foil, one on each side
  of the display, on the module's pins — and
  **a power key**, the one main button (on, wake, off, restart): a dome like the others, on the
  charger's QON and, through diodes, on a module's pin and its PWRON_L.
- **Its own sensors:** the SHT45 in a probe, the Meskernel LDL-S laser rangefinder, the LSM6DSV16X
  IMU; one audio microphone, the IM72D128 on PDM, proof against water by itself, in the cameras'
  strip, so it hears what the tool is aimed at. The cameras, the thermal camera and the probe hang
  each on a branch of its own of one I2C switch: a part switched off, or a broken cable, holds down
  nobody else.
- **The records** in the module's eMMC; no microSD, the box has no slot. On a computer the tool
  shows its folders, as a phone does: the records to copy out, and a place for a new firmware, one
  file for every part (`SETTINGS.md`, *On a computer*).
- **Sleep, self-off, off:** each part off after its own time (`SETTINGS.md`); a switch or a fuse for
  every port, for the rangefinder and the thermal camera; off is the BQ25895's shipping mode; the
  tool's empty at the gauge's 0 % (~3.0 V under load).
- **Matjugalnik, the tool's one sound:** a piezo beeper, sounding through a hole of its own under a
  waterproof membrane, and the Bluetooth headphones, one unit
  — no head has a speaker or a beeper: each event its own pattern, and a tone whose pitch and
  rhythm follow the head's signal.

## Open

- The length of the cables to the heads; the head's oscillator part; the thermal camera's flex.
- The power budget's open figures (`calc/power.py`): Jezevec's sender, Datel's knock.
- The box; the LCSC numbers; the sheets still missing (Tiny1-C, LDL-S).
