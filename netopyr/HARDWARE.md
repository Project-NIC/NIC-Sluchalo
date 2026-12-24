<div align="center">

# Netopýr: hardware

**The acoustic camera's head, its microphones on Ucho, as a netlist.**

↑ [Netopýr](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

Datel — the knock — is this tool's tap mode, its chapter at the end. The head plugs into the
Báze's heads' port (`../baze/HARDWARE.md`, *The heads' port*); its clocks in
`../baze/KURANTY.md`.

## The head — two RP2354B, 32 microphones each, sixteen lines out

**One board for all 64 microphones, two RP2354B on it** (Raspberry Pi: the RP2350 with 2 MB of flash
inside, QFN-80, 48 GPIO; RP2350 datasheet, Table 1, 14.3). Each reads the 32 microphones of its half
of the disc on sixteen lines, two a line, no converter ([`WHY.md`](WHY.md)). The raw bits go to the
Báze, which turns and filters them in software (`calc/pdm64.c`); nothing is turned on the head.

| ref | part | job |
|---|---|---|
| U10, U13 | **RP2354B**, QFN-80, LCSC C39843328; U10 for petals 1–4, U13 for 5–8 | its PIO reads its sixteen lines; its DMA fills the packets and sends them on its eight lines of J1; its UART to the Báze. U10 makes the microphones' clock and the bus's too |
| Y1 | **SiTime SiT8008BI-22-18E-12.288000**, the board's one oscillator, LCSC C17240335: 12.288 MHz at 1.8 V, ±25 ppm, 3.2 × 2.5 mm | XIN of both, 33 Ω in each branch; its pin 1 (OE) to its supply, 0.1 µF at it |
| L9, L10 | **Abracon AOTA-B201610S3R3-101-T**, 3.3 µH, 2.0 × 1.6 mm, LCSC C42411119 | the choke of U10's and U13's own buck (*The supplies*) |
| U11, U12 | **TI SN74LVC126APWR, a quad buffer** each (SCAS339U), LCSC C7815, at 1.8 V | the microphones' clock as a star: one gate a petal, 33 Ω at each output, the branches of one length |
| U39 | **TI TPS7A2018PDBVR**, as the petals' (*The petals' power*) | 1.8 V for the pins of U10 and U13, for U11, U12 and Y1 |
| J1 | the cable's connector, the same as the Báze's J5 | pin for pin with it (`../baze/HARDWARE.md`, *The heads' port*) |
| J2, J3 | Tag-Connect TC2030 pads, one for each chip | SWD at the bench: SWCLK, SWDIO, RUN |

- **The reading by the PIO:** on each chip one state machine waits for each edge of the microphones'
  clock on the wire and latches its sixteen lines a set number of cycles later (RP2350 datasheet,
  11.1, 11.4.3, 11.4.4): in steps of 6.8 ns, inside the microphones' valid data, 40 to 165 ns after
  their edge (tDD 18–40 ns, tDZ 3–16 ns; SPH0641LU4H-1 Rev B). An 8-entry FIFO (SHIFTCTRL_FJOIN)
  waits for the DMA, which does a read and a write each clock (12.6), into the SRAM's ten banks
  (2.2.3).
- **The two in step:** both run one firmware and read the microphones' clock and the bus's from the
  same two wires; the Báze tells U10 on its UART to make them. Both are set waiting before the first
  edge of the microphones' clock and count from it, so one packet number is one time in both. A wire
  from U13 tells U10 that its burst is full; U10 gives RTS and runs the bus's clock when both are;
  CTS goes to both.
- **The microphones' start:** they may not be powered up nor woken straight into their ultrasonic
  mode (SPH0641LU4H-1 Rev B, the note to its modes). So at every start and after every sleep their
  clock goes at 2.048 MHz, within the 1.024–2.475 MHz of the standard mode, and at 3.072 MHz only
  once they are up: 50 ms from the power-up, 15 ms from a sleep, at the most. The change itself
  takes them up to 10 ms.
- **To the Báze:** eight lines from each chip on U10's clock of 18.432 MHz, the system clock divided
  by eight, half high and half low: 36.9 MB/s against the microphones' 24.6 MB/s. Each chip sees the
  clock's rising edge on its own pin and changes its byte three to five cycles later, 20–34 ns; the
  next rising edge takes it, so a word stands at least ~20 ns on either side of its edge, and
  FlexBUS1's delay line trims it. The packets (`../baze/HARDWARE.md`, *The heads' port*) go in
  bursts of 64 from each chip under RTS and CTS, the clock standing between them, the bursts waiting
  in a ring of four in each chip, 258 kB of its 520 kB (ibid., *The module*); the packet filled and
  the packet sent run side by side on two DMA channels.
- **The clocks:** Y1 into both XIN, XOUT open. XIN takes a square wave up to 50 MHz (8.2), for the
  chip's own loaders 7.5–16 MHz (5.8.1), its low under 0.63 V and its high over 1.17 V at an IOVDD
  of 1.8 V (35 and 65 % of it, Table 1686); Y1 gives 0.18 V and 1.62 V (SiT8008B Rev 1.08,
  Table 1). The PLL ×72 ÷6 to 147.456 MHz, the VCO at 884.736 MHz within its 750–1600 MHz (8.6);
  the microphones' 3.072 MHz and the bus's 18.432 MHz divided from it, half high and half low
  (`../baze/KURANTY.md`). The microphones ask for 48–52 % above 2.4 MHz.
- **The supplies:** IOVDD at 1.8 V, the heads' port's voltage (it takes 1.8 to 3.3 V, 14.9.4), from
  U39, the firmware setting the inputs' thresholds for it at its start (VOLTAGE_SELECT, 6.1.1);
  ADC_AVDD, its converter unused, on the same 1.8 V (6.1.5); the microphones at 1.8 V; so no
  translator on the head. 3.3 V from the cable's first branch for the buck (VREG_VIN), for its quiet
  supply (VREG_AVDD, behind 33 Ω and 4.7 µF), for the USB's, used or not (USB_OTP_VDD), and for the
  flash inside (QSPI_IOVDD). They may come up in any order (6.1.8).
- **The 3.3 V at its lowest:** VREG_AVDD and USB_OTP_VDD take 3.135–3.63 V (Table 1688). They get
  3.22 V as the head runs, and 3.15 V with both chips at the 200 mA their bucks give at the most,
  over a cable of 20 cm; at 27 cm the margin is gone (`../baze/calc/power.py`).
- **The core,** 1.1 V, from each chip's own buck: L9 or L10, 4.7 µF at its input and 4.7 µF at its
  output, placed and routed as the datasheet's Figure 26 has them (6.3.8), copied, not drawn anew.
  The choke's field reaches the output's capacitor, so it stands only one way round, its dot as in
  Figures 25 and 26. Of the three DVDD pins the farthest from the buck has 4.7 µF, the other two
  100 nF (6.1.3); 100 nF at every other supply pin.
- **The flash inside,** 2 MB in each: two versions of the firmware, the older kept until the new one
  has started (5.1.7, 5.1.17), and the calibration in a part of its own.

**The pins,** the same on both chips, each side of the chip with one job (QFN-80; RP2350 datasheet,
Figure 3, Table 3, 14.8.2.2):

| side | GPIO | pins | line |
|---|---|---|---|
| left | 4–7, 8–11, 12–15, 16–19 | 1–4, 6–9, 11–14, 16–19 | the chip's four petals, four lines each: line *n* of `calc/ucho18.csv` on GPIO *n* + 4 |
| left | 20 | 20 | the microphones' clock: U10 makes it, both read it |
| right | 33–40 | 42–49 | the chip's byte to the Báze: D0–D7 from U10, D8–D15 from U13 |
| right | 41 | 52 | the bus's clock: U10 makes it, both read it |
| right | 42, 43, 44 | 53, 54, 55 | RTS (from U10 alone), CTS, the strobe |
| right | 45 | 56 | the wire from U13 to U10 |
| right | 46, 47 | 57, 58 | the UART to the Báze: TX, RX (UART0, function F11) |
| bottom | — | 30, 33, 34, 35 | XIN, SWCLK, SWDIO, RUN |
| top | — | 61–65, 68, 69 | the buck, the USB's supply, the flash's |

- **In a row for the PIO:** it reads sixteen neighbouring lines at once and writes eight. The
  microphones' block sees GPIO0–31, the bus's GPIO16–47 (GPIOBASE, 11.7).
- **32 of 48 taken on U10, 31 on U13;** free GPIO0–3 and 21–32.
- **On the board:** both chips turn their right side to J1's soldered contacts, U10 at its contacts
  2–10, U13 beside it at 14–22; J1's contacts and the chips' pins count the same way there, so the
  lines of the two bytes do not cross. The bus's clock on its way to U13, RTS, CTS, the strobe and
  the first UART pass under the second byte, on another layer.

**The microphones on the propeller, Ø 18 cm** (`calc/ucho18.csv`, made by `calc/spiral8.py`, its
command and result in `calc/spiral8.out`: at 10 m, 25–45 kHz, spot 64 cm, ghost −15.0 dB, the
nearest two 8.4 mm apart): 64 on 8 staggered Archimedean arms, 8 an arm, **every place fitted — no
empty footprints, no stubs**; the middle (~3 cm) free for the window of Netopýr's own camera, on the
Báze's J14 (`../baze/HARDWARE.md`, *The cameras*). **Each arm is a petal:** its eight microphones on
four lines, in pairs from the root out, the first of a pair with SELECT to GND, the second to VDD
(the CSV's columns); its clock from its own gate of U11 or U12. Petals 1–4 go to U10, 5–8 to U13,
the two halves of the disc.

## Control

The Báze talks to each RP2354B on a UART of its own: the commands, the head's kind at the start, the
answers, a new firmware. **A blank chip** the Báze loads itself, over SWD in the same cable
(`../baze/HARDWARE.md`, *The heads' port*); its inputs' thresholds at 1.8 V are to specification
only once the firmware has set them (RP2350 datasheet, 6.1.1), so this is to try on the first head.
**Sleep:** told on their UARTs, the two stop the microphones' clock and the sending and wait for a
byte.

## The petals' power

The petals' 3.3 V is the cable's second branch, from the Báze's U23 through its fuse U45 (0.5 A;
`../baze/HARDWARE.md`, *Switching the power*), apart from the chips' on the first, U44. **Each petal
its own LDO and its own choke:** the 3.3 V runs to the petals and is made 1.8 V on each, so no
analog rail crosses the board, and a petal's fault stays on its own LDO.

| ref | part | job |
|---|---|---|
| U31–U38 | **TI TPS7A2018PDBVR**, SOT-23-5, LCSC C963430 (SBVS338H), one per petal, 1 µF ceramic in and out | +1V8A-P1…P8 from the head's +3V3: 1.5 V across each, past the 1.0 V its PSRR is stated at (VIN = VOUT + 1.0 V) |
| L1–L8, C | 33 µH SWPA3015S330MT (C68342) + **C_P** (47 µF aluminium polymer + 1 µF 50 V, as on the Báze), one per petal, behind its LDO | +1V8-P1…P8; the filter −31 / −40 / −48 dB at 25 / 45 / 80 kHz (`../baze/calc/supply.py`) |
| C | one C_P at the eight LDOs' common input; each LDO keeps its own 1 µF | the branch's end |

- **The load:** ~7 mA a petal (8 × ~0.85 mA the microphones), ~55 mA in all, a few mV in each
  choke. The LDOs cost ~(3.3 − 1.8) V × 55 mA ≈ 0.08 W.
- **47 µF, not more:** it stays under the TPS7A20's 200 µF effective output maximum (SBVS338H,
  Recommended Operating Conditions, note 3); a second C_P at a petal's far end only if its track
  is long (2 × 48 + 1 ≈ 97 µF < 200), settled at the layout.

| rail | the part's window | what it gets | margin |
|---|---|---|---|
| microphones' VDD | 1.62–3.6 V (SPH0641 Rev B) | 1.80 V ± 1.5 % (its LDO), less a few mV in its choke | ~150 mV low |
| each LDO's headroom | dropout ≤ 205 mV (1.5–2.5 V out) | **1.5 V** (3.3 → 1.8) | the PSRR as the sheet gives it |

## A petal (×8: microphones MK1…MK64)

**The microphones** (SPH0641LU4H-1: 1 DATA, 2 SELECT, 3 GROUND, 4 CLOCK, 5 VDD): a pair shares a
line to its half's RP2354B and its petal's clock, one SELECT to GND and one to VDD; VDD = +1V8-Pn
with **one 0.1 µF at each, C0G** — the sheet (SPH0641 Rev B §6): bypass near each VDD pin, and
*"capacitors near the microphone should not contain Class 2 dielectrics"* (X7R/X5R are
piezoelectric: they sing and pick up): **Murata GRM31C5C1H104JA01L**, 50 V, 1206 (3.2 × 1.6 mm),
LCSC C97946. The petal's 47 µF and the X7R parts kept away from the microphones, by the petal's
root. Bottom port, on the board's back, the sound through a hole (the coupons decide the hole and
the thickness).

## The coupons

One petal (its eight microphones) with its clock buffer, its own LDO and choke on its own small
board — its clock from and its four lines into an RP2354B's PIO through a short cable — in
**0.6 mm** and **1.6 mm**, straight, countersunk and counterbored holes, two microphones on each
shape; a real leak (a nozzle) as the source.

## Datel — the knock

*Datel is Netopýr's tap mode: the same tool, the knock heard and the hollows seen. Its output,
J8, stands on the Báze (P2_13, PWM0 CH0 M0).*

### The knocker's output

Four rubber feet press the tool to the surface; beside the camera a pin on a spring stands out,
and the knocker, Důlčík, strikes it, so every knock meets the surface with the spring's force. Which
actuator — a push solenoid or a voice-coil exciter — is settled on the coupon. **One output drives
either:**

| ref | part | net |
|---|---|---|
| J8 | **Molex Micro-Fit 3.0, 43650-0200,** 2 contacts, LCSC C192562, 9.7 × 9.9 × 5.6 mm, 8.5 A a contact; the actuator's lead ends in its housing 43645-0200, LCSC C114089, on contacts 43030-0001, LCSC C259786 | pin 1 **the cell's rail from U48**, up to 3.5 A (`../baze/HARDWARE.md`, *Switching the power*), pin 2 **KNOCK** |
| Q50 | **AO3400A**, N-MOSFET 30 V 5.7 A, 48 mΩ at 2.5 V gate, SOT-23 — **LCSC C20917, basic** | drain KNOCK, source GND |
| D50 | **SS34**, Schottky 40 V 3 A, SMA — **LCSC C8678, basic** | across the coil: anode KNOCK, cathode the rail |
| R50, R51 | 100 Ω in the gate, 100 kΩ gate to GND | Q50 held off while the processor boots |
| C50, D51 | **a capacitor in series between the PWM pin and R50** (0.47 µF **(m)** — with R51 about 50 ms), **a small diode from GND to the gate** (1N4148's kind) | **the pulse's longest length is the hardware's**: a pin stuck high lets the gate fall back by itself, so a hung processor cannot leave the coil on; the diode empties the capacitor between pulses. The values with the actuator |
| C | a C_P (47 µF aluminium polymer + 1 µF 50 V) at J8 | the rail's branch end |

**The gate from P2_13, PWM0 CH0 M0:** the pulse's length and repeat set in firmware —
one pulse of ~10–20 ms for a solenoid, short pulses for an exciter — and limited there; C50 and R51
limit it besides, whatever the firmware does, so a coil is never left on. **The person's own hammer
needs nothing:** the first loud arrival triggers.
