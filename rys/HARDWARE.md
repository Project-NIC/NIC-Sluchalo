<div align="center">

# Rys: hardware

**Rys on the CNN647B, as a netlist.**

↑ [Rys](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

**This page waits.** It is drawn for Rys with a base of its own on Alientek's CNN647B. Rys is a head
on the Báze, with an STM32H723 of its own, no Iljič and no speaker ([`WHY.md`](WHY.md),
[`PARTS.md`](PARTS.md)); the netlist follows once the head's port is drawn. What stays is the
receivers' part: their buses, their one reset, their loading, Kuranty.

*A first draft: Gensek on the STM32N647 of Alientek's CNN647B core board instead of the
NUCLEO-H7A3; Iskra, the sender, unchanged. The antennas sit on their cables, so the ring and the
line are the same schematic. Written as nets, to be drawn in KiCad.* Pins checked against the
CNN647B schematic's connector page and ST's pin data for the package; parts
marked **(m)** from memory, their sheets still to read.

**One board (Tyl)** behind Front's disc carries the CNN647B on its J5/J6, the receivers' (up to
eleven) modules, the base and the units round Gensek; the antennas' cables come through the disc.

## The base

**The same as the Báze's ([`baze/HARDWARE.md`](../baze/HARDWARE.md)), "The base" and "Power"**:
BQ25628 (I2C2 PD4/PD14, INT PE15, QON), U22 TPS63020 → 3.9 V → the core board, U23 TPS63020 → **the
receivers' 3.3 V**, the C_P scheme (47 µF aluminium polymer + 1 µF 50 V at each regulator and each
branch's end), USB-C with data on OTG1, four buttons PG4–PG7, SWD on the core board, the display on
the core board's RGB connector without touch, the microSD on SDMMC1, the communication module on
UART9 (off while Rys measures — it sends in the bands Rys measures). **What differs:**

- **The cells: a 1S sodium-ion pack on the base's battery connector**, not chosen now — ~0.8 h per
  18650 of today's sodium at Rys's ~5–6 W; the charge current set to ~1.5–2 A.
- **The head makes its own 3.3 V from the cell's rail:** the receivers take ~1.4 A at a peak for
  ten (`body.py`), ~1.5 A for eleven, more than the Báze's U23 has beside its own loads
  (`../baze/calc/power.py`). The rail comes through the Báze's U48; on the head a **TPS63020**,
  the Báze's own converter (SLVS916I: 2 A at 3.3 V from VIN > 2.5 V), in forced PWM.
  The receivers' branch: **C_P at the converter, C_P at the branch's end** (one per half of the
  ring if the board's track is long), and at each module the **10 µF + 0.1 µF** Espressif asks for
  at its 3V3.
- **No analog LDOs for petals, no camera.** Iljič's supply below.

## The receivers (×11 at most: M1…M9 the Mužíci, Serp and Molot Předseda's)

**Předseda on two UARTs of its own, the Mužíci on three full SPI buses,
three to a bus — eleven receivers at most** (five and four in the line, or the ring's eight with
one place spare). A one-way bus was no option: the Mužíci are set as well as read. Each an
**ESP32-C5-WROOM-1U** with its FlexPIFA on U.FL (datasheet v1.3, table 3-2; which GPIOs carry the
C5's SPI slave, its ready line and the Kuranty capture **(m)**):

| module pin | a Mužík | Serp, Molot |
|---|---|---|
| 3V3 | +3V3-RX (U23), 10 µF + 0.1 µF | the same |
| EN (the chip's enable — low holds it in reset, rising starts it) | **EN-RX, one net for all eleven, pulled down by a transistor** (below) | the same |
| the boot strap **GPIO28** (Espressif, *Boot Mode Selection* for the C5: GPIO28 low = the serial loader, with **GPIO27 high**; GPIO27 and GPIO28 both low is invalid; ~45 kΩ inside, so a 10 kΩ outside sets it) **= the SPI slave's CS** | **CS-Mn, its own** — one wire, two jobs: read as the strap while EN rises, the SPI's chip select afterwards | **BOOT-P**, one line for both (each has its own UART, so both may load at once) |
| GPIO27 | **10 kΩ to 3V3** — high, as the loader wants | the same |
| SPI slave: SCK, MOSI, MISO; its ready line | its bus (below); **RDY-Mn** its own, **on pins that are no straps** (the C5's straps: GPIO7, 25, 26, 27, 28, MTMS, MTDI — Espressif's devkit guide) | — |
| UART0 TXD / RXD | **the programming bus**: USART2, one for the nine, 1 kΩ in each TXD; one Mužík at a time out of reset | **its own UART**, reports and programming alike |
| a free GPIO (ETM capture) | **SYNC-n**, from the Kuranty buffers | the same |

| bus | who | SCK | MISO | MOSI | CS |
|---|---|---|---|---|---|
| **SPI2** | M1–M3 | PF2 | PD11 | PD7 | PE3, PA4, PE5 |
| **SPI4** | M4–M6 (+ Iljič's PGA) | PE2 | PB6 | PB7 | PB9, PE0, PB14 (PGA: PE14) |
| **SPI5** | M7–M9 | PH5 | PF12 | PH7 | PC1, PC6, PD15 |
| **USART3** | Serp | TX PE8 | RX PD9 | — | — |
| **UART4** | Molot | TX PD1 | RX PD0 | — | — |
| **USART2** | the Mužíci's programming bus | TX PD5 | RX PF6 | — | — |

A Mužík's report (~0.5 Mbit/s at 100 frames/s) on a bus clocked at 10–20 MHz is a few per cent of
it; CS on plain GPIOs (an SPI's own NSS serves one device), **each pulled up by 10 kΩ** — so every
slave is silent while the N6 starts, and every Mužík boots its own firmware when EN rises. **Two
wires per Mužík** (full duplex, with its handshake): **CS-Mn** and
**RDY-Mn** — the C5's ordinary **full-duplex SPI slave** (ESP-IDF `spi_slave`), a command going in
and a report coming out in the same transfer; the slave must have its transfer queued before the
master clocks, so it raises RDY when it has, and Gensek reads on that edge. RDY on EXTI lines of
their own, clear of the buttons' (4–7): **M1 PE1 · M2 PD3 · M3 PB8 · M4 PH9 · M5 PE10 · M6 PE11 ·
M7 PD12 · M8 PD13 · M9 PF14**; **no EN each** — one EN-RX for all eleven (**PQ3**), a unit restarted
by a command (its own firmware's restart), its watchdog restarting it if it hangs; **BOOT-P PQ4**
for Serp and Molot. **To load a Mužík by its ROM** (the first time, or one whose firmware is
broken): its CS held low, EN-RX pulsed — **all eleven restart, which costs nothing**: the dead one
wakes in the ROM's loader on USART2 (the loader is in mask ROM, nothing can corrupt it), the rest
boot their firmware within a second and keep their UART0 TXD silent (1 kΩ in each); afterwards CS
is a CS again. **No reset wire each, no hot air:** a dead firmware does not have to answer, the
strap is read by the chip, not by its program. And a bad update seldom kills one: the firmware
keeps two slots and falls back to the old one if the new does not start (ESP-IDF's OTA rollback).

**EN-RX, the one reset for all eleven** (eleven modules each with Espressif's
10 kΩ and 1 µF in parallel make ~0.9 kΩ and 11 µF — a pin through 1 kΩ would only halve the voltage
and never reset them): **the RC once, not per module — 10 kΩ to 3V3 and 1 µF at the driver**
(~10 ms, Espressif's delay at power-up), **100 nF at each module's EN** against noise on the long
net (~2 µF in all, ~20 ms), and **Q1, AO3400A (LCSC C20917, basic — the part of Datel's knocker)**
from EN-RX to GND through **22 Ω** (the capacitors' discharge held to ~0.15 A), its gate from
**PQ3** through 100 Ω with 100 kΩ to GND — off while the N6 starts, so the modules run. A high on
PQ3 holds all eleven in reset; its release starts them, each reading its strap.

**Three paths, each on its own wires, all at once** (Předseda kept apart, so
sending and receiving never wait on each other):
- **Předseda on its two UARTs**, independent of the Mužíci's buses — Serp and Molot told to send
  while the Mužíci are read.
- **The Mužíci's reports on SPI2/4/5**, one bus at a time per device, the three buses in parallel.
- **A broadcast to all nine on USART2's TX** — the programming line reaches every Mužík's UART0 RX,
  so with all of them running one command (a channel, a gain, a mode) lands in all nine at once,
  a few bytes at 2 Mbaud; their TXD stay silent outside programming. **The moment to start is not
  a message but Kuranty's edge**: the shared line through the two LMK1C1108, caught by each C5's
  timer — all eleven within nanoseconds.
- **SPI6 stays free** as the spare bus.
- **USART2's two directions are not alike.** Gensek's TX → nine RX is **one talker, many listeners:
  push-pull, no resistor**; nine inputs (~5 pF each) and the track, ~100 pF, against a 500 ns bit
  at 2 Mbaud — nothing. The nine TXD → Gensek's RX is **many talkers on one wire**: each TXD
  through **1 kΩ**, the line **pulled up by 4.7 kΩ** at Gensek; only one Mužík ever talks on it
  (the one out of reset while it is programmed), the others' pins are off in reset, and the
  resistors take any slip. Its ~100 ns of RC is fine at the ROM loader's 921 600 baud.
- **Programming:** the **first** load (or a rescue) by the C5's ROM over USART2, one Mužík at a
  time — its CS low as its strap, EN-RX pulsed (above). **Every later update goes to all nine at
  once:** the same image broadcast on USART2's TX, each Mužík's own firmware writing it to its
  flash (OTA), each answering its CRC on SPI. A command carries **the unit's number** where it is
  for one of them.

## Kuranty — the time base

**TIM1_CH1 on PE9** gives the edge; **two TI LMK1C1108** (LCSC C2868241; 1 in, 8 out, low skew) fan
it out to the eleven SYNC-n lines, each with ~33 Ω at the output. Supplied from +3V3-RX with 0.1 µF
each.

## The units round Gensek

| unit | part | nets |
|---|---|---|
| **Kádrovák** — microSD | in the base — SDMMC1, not SPI | PC8–PC12, PH2, PC13 |
| **Razvedčik** — the angle | ams AS5600 (on its board or on ours), magnet in Kuří nožka | I2C2 (PD4/PD14, address 0x36, with the BQ25628); DIR to GND; VDD 3.3 V (its 3.3 V mode: VDD5V tied to VDD3V3 — **to confirm** in its table) |
| **Iljič** — the plate | TLV9062: a charge amplifier with feedback 100 / 10 / 1 pF switched, then ×1 / ×10 | the switches **PF5, PF7** (feedback), **PF10** (×1/×10) through a low-leakage analog switch **(m)**; the output into **ADC1_INP18 on PF4** |
| **Pravda** — the display | the core board's RGB connector; backlight dimmed, dark while the head turns | the core board's LTDC; **its backlight on the base's U30** (TPS61169, PWM PD13) |

**Iljič against the N6 (differs from the H7A3):**
- **A PGA kept for the fine gain**: the H7A3's own op-amp gave ×1…×16 to fill its ADC, the N6 has
  none, so an external one takes its place after the ×1/×10 stage: **Microchip MCP6S21** — one
  channel, gains 1, 2, 4, 5, 8, 10, 16, 32 over SPI, 2.5–5.5 V, offset ±275 µV max; **LCSC C144352
  (MSOP-8) or C144187 (SOIC-8)**, the sheet DS21117 at LCSC. The other: **TI
  PGA113** (two inputs, gains 1–200, VSSOP-10, LCSC C2057506) — its ×100/×200 could stand for the
  ×1/×10 stage. On **SPI4, CS PE14** (a device on the Mužíci's bus), supplied with the TLV9062.
  **The TLV9062 stays before it:** a plate gives picocoulombs on a high-impedance node; only a
  charge amplifier with ~pA input current reads it.
- **The N6's ADC** (DS14791 Rev 2, §3 and 5.3.22): two 12-bit SAR ADCs, up to 5 Msps; ENOB
  **9.9 single-ended, 10.5 differential**; a hardware oversampler 2–1024 into 32 bits — ×256 gives
  ~+4 bits (~14 effective) at ~20 kS/s, ×1024 ~+5 at ~5 kS/s, plenty for Iljič's band. Inputs
  0…VREF+ (≤ VDDA18ADC, 1.8 V); differential mode worth using.
- **The N6's ADC works from its 1.8 V analog supply:** the TLV9062 runs on 3.3 V (an LC from U23),
  its output centred at **0.9 V** and kept within 0–1.8 V (a divider, 1 kΩ in series, clamps to
  the ADC's supply) **(m)**: the levels from DS14791 to be read.

## Pins on the connectors, all of them

The base (both tools): I2C2 **PD4/PD14** · BQ25628 INT **PE15** · buttons **PG4–PG7** · microSD
**PC8–PC12, PH2, PC13** · the communication module on **UART9 PF0/PF1, EN PQ0, BOOT PQ1** · status
LED **PQ2** · USB on OTG1 · SWD on the core board. Rys: the receivers' table above · Kuranty **PE9**
· Iljič **PF4** (ADC), **PF5, PF7, PF10** (gains), PGA CS **PE14** · EN-RX **PQ3**, BOOT-P **PQ4**.
RDY **PE1, PD3, PB8, PH9, PE10, PE11, PD12, PD13, PF14**. **Spare, twenty-two — every one brought to
a row of pads (a 2.54 mm header's footprint, unfitted) beside the core board, so a later wire is a
jumper and not a new board: PB0, PB2, PC2, PC7, PD6, PE6, PE7, PE12, PE13, PF3, PF11, PF13, PF15,
PG3, PG8, PG11, PH3, PH6, PH8, PQ5, PQ6, PQ7** — and SPI6 whole (below). Kept off: the LTDC's pins,
**PG10** (the core board's LED), **PA6** (its BOOT1 strap), **PA3, PB3, PD8, PD10** (wired on the
core board to its LCD connector too: TIM16_CH1 for a module's backlight, the touch panel's PEN, MISO
and CS), **PA13/PA14** (SWD), the XSPI ports; SPI1 (no MOSI on the connectors), SPI3 (its SCK is the
card's), and **SPI6 kept as the spare bus** (SCK PB13, MOSI PG14, MISO **PA6**): PA6 is the core
board's BOOT1 strap, but the N6 reads it only at reset (DS14791 §3.6) — with **10 kΩ pull-ups on
every CS** a slave's MISO stays off while the N6 starts, and the strap reads its own resistor. The
core board is programmed apart — on its own base board or by SWD — and later by our own loader from
the card or USB, so nothing on our board needs the BOOT pins.

## Open before drawing

- The connector pins' numbers on J5/J6 for each N6 pin, and the mating connector.
- The C5 module's GPIO for the ETM capture; the C5's UART at 2–4 Mbaud.
- Iljič: the ADC's input levels and the clamp.
- The C5 GPIOs for its SPI slave, the ready line and the ETM capture; the SPI slave's clock.
- The AS5600's 3.3 V mode; the microSD socket; the analog switch.
- `body.py` again for this board: the N6 at its load, the receivers' 1.4 A peak, two cells.
