<div align="center">

# Báze

**The main board every tool plugs into.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

The common part of NIC-Sluchalo's tools: the board with the processor module, the power, the
display, the cameras, the card, the communication module, the buttons — and the port the heads
plug into. A tool is the Báze and its head behind its front mask.

| file | what |
|---|---|
| `HARDWARE.md` | the netlist by chapters: power, camera, display, **the heads' port**, lights, the communication module, buttons, sensors, switching, the FET3576-C's pins, the module's system |
| `SETTINGS.md` | the menu, the presets, the buttons' short and long presses, the power management and the sounds — one settings table |
| `pins.svg` | the module's four connectors, P1–P4: the Báze's pins, the free ones marked; drawn by `calc/pins.py` |
| `KURANTY.md` | every clock: each head's own oscillator and the clock its packets go on; the strobe |
| `konstrukce/valenki.md` | what touches the surface; the box and the masks to come |
| `calc/` | `supply.py` and `surge.py` (the 3.3 V branch, the petals' filter); `power.py` (the power budget, head by head); `speaker.py` (why no speaker: its field at the heads' coils, and the beeper's); `pins.py` (draws `pins.svg`, stops if its pins differ from the schematic's table) |
| `baze.jpg` | its picture |

## Decided

- **Forlinx's FET3576-C (the Rockchip RK3576)** on four 100-pin board-to-board sockets, 0.4 mm
  ([`WHY.md`](WHY.md); `HARDWARE.md`, *The module*).
- **The system:** a small Linux built by Buildroot on Rockchip's kernel, lying twice on the eMMC,
  read-only (`HARDWARE.md`, *The module's system*).
- **The power:** one Li-pol cell, ~30 Wh, charged to 4.0–4.1 V from a USB-C cable by the **TI
  BQ25895** (its battery switch the tool's main switch, its registers kept through the off); the
  cell measured by a **MAX17055**; **TPS61022** 5 V for the module and the thermal camera;
  **TPS63020** 3.3 V for the rest; both converters in forced PWM.
- **The display:** Riverdi RVT70HSMNWN00, without touch — 7", 1024 × 600, MIPI DSI;
  its backlight on our TPS61169, dimmed by a DC current.
- **The box, small:** the display's outline (164.90 × 100.00 mm, Riverdi's sheet Rev 1.0) with ~1 cm
  above and below and a **4 cm strip on each side for the buttons** — about **245 × 120 mm**; a
  plastic back with two grips. A head may be larger; its own cover takes the difference. **Four
  buttons on each side, alike, their labels on the box**, moulded in — a translucent plastic pressed
  into the moulding, so that they may be lit from behind; labels drawn on the display only as an
  option, off by default, for they take room from the picture and glow at night. The arrows on one
  side — the firmware turns their meaning with the screen, so each still goes the way its print
  points; the menu and the functions on the other, as symbols that read either way up. The layout
  the same for either hand, with no setting to swap the sides and one set of labels. **Every head
  centred on the box's centre** — Rys's Nožka, Netopýr's propeller, Ariadné's rod. **Two designs of
  the screen, upright and level,** each drawn for its shape, not cut from the other, chosen by the
  Báze's motion sensor as the tool is held, and lockable in the settings; the RK3576's 2D engine,
  RGA, turns a picture by 0, 90, 180 or 270° (its datasheet Rev 1.6, 1.2.6).
- **The cameras:** the OV5647 Pi camera on CSI (J7); the InfiRay Tiny1-C thermal camera on SPI,
  their pictures laid over each other.
- **The heads' port:** eight lines and the head's clock into the RK3576's FlexBUS1 at 1.8 V, the
  packets in bursts of 64 under RTS and CTS, each with its header and CRC; the UART, the reset,
  the strobe and BOOT at 3.3 V. **Four small ports, A–D,** for heads that need only a UART.
- **The communication module** ESP32-S31-WROOM-1U, an external antenna on the box, on SPI
  alone (ESP-Hosted), its loader's UART and BOOT on test pads beside it; an ESP32-MINI-1 the
  fallback.
- **A port for an optional sub-GHz radio,** 869.4–869.65 MHz (500 mW e.r.p., duty ≤ 10 %;
  CEPT ERC/REC 70-03, its current edition to check): a RAK3172-T on UART4, two lines
  beside it, 3.3 V and ground (`HARDWARE.md`, *The radio's port*), the module's antenna
  on the box. The firmware finds the module at the start and uses it if fitted — Ariadné's link
  to Popov through a building, where 2.4 GHz fails. The module: to choose.
- **Eight buttons** — snap domes on the board under the front foil, on the module's pins — and
  **a power key**, the one main button (on, wake, off, restart): a dome like the others, on the
  charger's QON and, through diodes, on a module's pin and its PWRON_L.
- **Its own sensors:** the SHT45 in a probe, the Meskernel LDL-S laser rangefinder, the LSM6DSV16X
  IMU; one audio microphone, the IM69D130 on PDM.
- **The microSD** on the module's SDMMC0.
- **Sleep, self-off, off:** each part off after its own time (`SETTINGS.md`); load switches for the
  heads, the rangefinder and the thermal camera; off is the BQ25895's shipping mode; the tool's
  empty at the gauge's 0 % (~3.0 V under load).
- **Matjugalnik, the tool's one sound:** a piezo beeper and the Bluetooth headphones, one unit
  — no head has a speaker or a beeper: each event its own pattern, and a tone whose pitch and
  rhythm follow the head's signal.

## Open

- Boardcon's answers: the DVP taking the stream unchanged, the CLKOUT's range, the RK801's start
  and sleep, the camera sensors its software tunes.
- The cable to the heads (a flex or 2 × 20); the head's oscillator part.
- The power budget's open figures (`calc/power.py`): the display's logic, Ucho's RP2354B,
  Jezevec's sender, Datel's knock.
- The box; the LCSC numbers; the sheets still missing (Tiny1-C, LDL-S, the ESP32-S31
  chip).
