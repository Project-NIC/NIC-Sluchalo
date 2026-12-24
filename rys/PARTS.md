<div align="center">

# Rys: the parts

**The parts, each with the requirement it meets.**

↑ [Rys](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

The types, packages and processors, each with the requirement it meets. Bought, ready-made and
certified wherever there is a choice. Where a figure is marked **to confirm**, it is named from
what is known and is checked against its maker's datasheet before the part is bought.

## Rys — the receivers and their antennas

| part | type | how many | meets |
|---|---|---|---|
| receiver (a Mužík; two in Předseda) | **Espressif ESP32-C5-WROOM-1U** — the module with a U.FL connector and its own 48 MHz crystal; N4 (4 MB flash) or N8R8 (8 MB flash, 8 MB PSRAM, unused), whichever is to be had; about $4–8 (LCSC, Mouser). 18.0 × 21.2 × 3.3 mm, castellated pins; EN, GPIO28, GPIO27, UART0 and an SPI slave brought out (datasheet v1.3, Table 3-2) — **the Mužíci report on three SPI buses, three to a bus, each with its chip select (which is also its boot strap) and a ready line; Serp and Molot on a UART each**; one reset for all | 11 | CSI on 2.4 and 5 GHz (esp-csi lists the C5); a certified radio, nothing opened — Espressif's EU technical conformity document for the WROOM-1U (RED: safety, health, EMC, radio — EN 300 328, EN 301 893, EN 300 440, all passed; tested with a PCB antenna as its accessory), with FCC (5 GHz), ISED, KCC and MIC beside it; every line of a receiver's interface |
| antenna (a Kosa; Serp and Molot) | **Ezurio dual-band FlexPIFA 001-0016** — 2400–2480 and 4900–5900 MHz, linear, 38.5 × 12.7 × 2.5 mm, U.FL, 100 mm cable (160–250 mm variants) | 11 | dual-band; made to sit over metal (Front's plate); linear, so the picture's directions hold |

## Rys — the head's processor and the units round it

| part | type | meets |
|---|---|---|
| the head's processor | **ST STM32H723**, as on the other heads (DS13313 Rev 5) | the eleven receivers' reports on three SPI buses and two UARTs, their broadcast line, their common edge, the angle; the link to the Báze, an SPI on its small port B |
| Kuranty | one timer edge from the head's processor fanned out by **two TI LMK1C1108** clock buffers to every receiver, caught by each C5's timer through ETM (ESP-IDF, *ETM*, *GPTimer*) | one time base, all receivers within nanoseconds |
| the receivers' reset | one EN for all eleven, pulled down by an **AO3400A** | one line restarts them all, each reading its boot strap as it starts |
| Razvedčik | **ams AS5600** on a ready-made board, a diametric magnet in Nožka: 12 bits, ±1° from the best line over a turn, 0.015° rms noise (datasheet v1-06); a 3.3 V supply mode by its own LDO, the range **to confirm** in its electrical table | the head's angle to about a degree — ±1° is the bound, and a fixed curve can be measured once and taken out |
| the head's 3.3 V | the cell's rail from the Báze's J6, by a flat cable of 30 wires (JUSHUO AFC01-S30FCA-00 at both ends), into a **TI TPS63020** on the head (SLVS916I: 2 A at 3.3 V from VIN > 2.5 V), in forced PWM | up to ~1.7 A, ten receivers listening and one sending ([`../baze/calc/power.out`](../baze/calc/power.out)) |
| the motor | ideally brushless, with a planetary gearbox and its driver, its pinion on the spur gear fixed on Nožka — **to choose** | an even turn in 2–8 s; turned by hand when it is off |
| Karanténa | **no part**: Felčar is firmware | — |

**The Báze's, the same for every head** ([`../baze/HARDWARE.md`](../baze/HARDWARE.md)): **Gensek**,
the FET3576J-C (Rockchip RK3576J), which draws and keeps the picture; **Pravda**, the display and
the buttons; **Matjugalnik**, the piezo beeper and the Bluetooth headphones; **Kádrovák**, the
module's eMMC, ~5 MB of raw reports a turn; **Pajok**, the Li-pol cell and its charger; the
communication module, off while Rys measures, since it sends in the bands Rys measures.

## Iskra — the sender

| part | type | how many | meets |
|---|---|---|---|
| sender | **ESP32-C5-WROOM-1U**, as in Rys — one upright, one level, taking turns; one leads the hops (channels 1, 36, 165); both on Předseda's head, driven by an **STM32H723** of its own | 2 | two polarizations; frames Rys can name; licence-free bands |
| antenna | **Ezurio dual-band FlexPIFA 001-0016** on a small aluminium plate, one upright, one level | 2 | the same antenna as Rys's; EIRP capped in software below 20 dBm with its gain counted |
| the rest | **a Báze of its own** ([`../baze/`](../baze/README.md)), which carries Popov too | 1 | the same base as every tool's: the supply, the display, the settings |

## Levša — the construction

| part | type | meets |
|---|---|---|
| Front's plate | **aluminium, at least 3 mm** (threads for the screws), under the antennas' block of 152 × 89 mm, drilled for the cables (3–4 mm, beside each antenna) and for Nožka | the antennas' ground and the shield; the frame everything is screwed to |
| Front's face | **polycarbonate 2 mm** (the maker recommends 1.5 mm over metal; 2 mm sheet is easier to get) | the antennas' spacer over metal |
| Nožka | a **rod with a rubber foot**, its **bearing** in the plate, the **spur gear** fixed on it for the motor's pinion, the **magnet** for Razvedčik | the axis; stands firm on the wall; nothing electrical on it |
| felt | **hard, smooth, synthetic felt** ~5 mm where the head may brush the wall | slides on paint, marks nothing; synthetic, since damp wool is lossy at 2.4 GHz — the microwave test first |
| housing | to be drawn | — |

## For the trials, before the head

| part | type | for |
|---|---|---|
| receiver and sender | **Seeed XIAO ESP32-C5** (bare chip, own crystal, U.FL) | the wall trials |
| antennas | the same FlexPIFA, on an aluminium plate | the trials as the head will see them |

## Open

- The AS5600's supply range at 3.3 V, in its electrical table.
- The motor, its gearbox and its driver, the gear on Nožka, and the motor's current in the Báze's
  budget.
- The module's pins for the SPI slave, its ready line and the common edge (the ESP32-C5-WROOM-1U's
  datasheet v1.3, Table 3-2).
