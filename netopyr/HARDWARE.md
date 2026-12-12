<div align="center">

# Netopýr: hardware

**The acoustic camera's head, its microphones on Ucho, as a netlist.**

↑ [Netopýr](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

Datel — the knock — is this tool's tap mode, its chapter at the end. The head plugs into the
Báze's heads' port (`../baze/HARDWARE.md`, *The heads' port*); its clocks in
`../baze/KURANTY.md`.

## The head — one RP2354B, the microphones' bits out on eight lines

**One board for all 64 microphones, one RP2354B on it** (Raspberry Pi: the RP2350 with 2 MB of
flash inside, QFN-80, 48 GPIO; RP2350 datasheet, Table 1, 14.3), the 64 on 32 lines, two a line,
no converter ([`WHY.md`](WHY.md)). The raw bits go to the Báze, which turns and
filters them in software (`calc/pdm64.c`); nothing is turned on the head.

| ref | part | job |
|---|---|---|
| U10 | **RP2354B**, QFN-80 | its PIO reads the 32 lines and makes the microphones' clock; its DMA fills the packets and sends them on J1; its UART to the Báze |
| Y1 | **the board's oscillator, 24.576 MHz**, its part to choose | XIN |
| U11, U12 | **TI SN74LVC126A, a quad buffer** each (SCAS339U), at 1.8 V | the microphones' 3.072 MHz as a star: one gate a petal, 33 Ω at each output, the branches of one length |
| J1 | the cable's connector, its kind with the cable (a flex or 2 × 20) | pin for pin with the Báze's J5 (`../baze/HARDWARE.md`, *The heads' port*) |
| J2 | Tag-Connect TC2030 pads | SWD: SWCLK, SWDIO, RUN |

- **The reading by the PIO:** two state machines of sixteen lines each, one in each of two PIO
  blocks' 32-pin windows (GPIOBASE), started on the same clock (CTRL.NEXTPREV_SM_ENABLE), latch
  the lines on both edges of the microphones' 3.072 MHz, which a third state machine makes
  (RP2350 datasheet, 11.1, 11.4.4). The moment is a chosen cycle of the system clock, in steps of
  6.8 ns, inside the microphones' valid data, 40 to 165 ns after their edge (tDD 18–40 ns, tDZ
  3–16 ns; SPH0641LU4H-1 Rev B). An 8-entry FIFO (SHIFTCTRL_FJOIN) waits for the DMA, which does
  a read and a write each clock (12.6), into the SRAM's ten banks (2.2.3).
- **To the Báze:** eight lines and their clock at 36.864 MHz, the system clock divided by four,
  half high and half low: 36.9 MB/s against the microphones' 24.6 MB/s. The packets
  (`../baze/HARDWARE.md`, *The heads' port*) go in bursts of 64 under RTS and CTS, the clock
  standing between them, the bursts waiting in a ring of four, 264 kB of the SRAM (ibid., *The
  module*); the packet filled and the packet sent run side by side on two DMA channels.
- **The clocks:** Y1 into XIN, which takes up to 50 MHz (8.2); the PLL ×36 ÷6 to 147.456 MHz, the
  VCO at 884.736 MHz within its 750–1600 MHz (8.6); the microphones' 3.072 MHz and the bus's
  36.864 MHz divided from it (`../baze/KURANTY.md`).
- **The supplies:** IOVDD at 1.8 V, the head port's parallel lines' voltage (it takes 1.8 to
  3.3 V, 14.9.4), and the microphones at 1.8 V; the UART, the reset and the strobe meet the
  Báze's 3.3 V through a translator on the head, its part to choose; 3.3 V for the regulator's
  input (2.7–5.5 V, 6.1.6), the USB and the flash inside (QSPI_IOVDD, 14.3); the core from the
  chip's own buck through a 3.3 µH choke and two 4.7 µF (6.3.8.2). The 1.8 V of IOVDD, U11 and
  U12: its source to choose.
- **The pins:** 32 from the microphones, 8 to the Báze, the microphones' clock, the bus clock and
  the UART: 44 of 48; with the strobe, RTS and CTS, 47. Which GPIO each, with the drawing.

**The microphones on the propeller, Ø 18 cm** (`calc/ucho18.csv`, made by `calc/spiral8.py`, its
command and result in `calc/spiral8.out`: at 10 m, 25–45 kHz, spot 64 cm, ghost −15.0 dB, the
nearest two 8.4 mm apart): 64 on 8 staggered Archimedean arms, 8 an arm, **every place fitted —
no empty footprints, no stubs**; the middle (~3 cm) free for the camera's window. **Each arm is a
petal:** its eight microphones on four lines, in pairs from the root out, the first of a pair with
SELECT to GND, the second to VDD (the CSV's columns); its clock from its own gate of U11 or U12.

## Control

The Báze talks to the RP2354B alone, on its UART: the commands, the head's kind at the start, its
answers. **Sleep:** told on its UART, the head stops the microphones' clock and its sending and
waits for a byte on its UART.

## The petals' power

The head's +3V3 comes on the cable from the Báze's U23 through its load switch U44 (2 A
continuous, TPS22918, SLVSD76C). **Each petal its own LDO and its own choke:** the 3.3 V runs to
the petals and is made 1.8 V on each, so no analog rail crosses the board, and a petal's fault
stays on its own LDO.

| ref | part | job |
|---|---|---|
| U31–U38 | **TI TPS7A2018PDBVR**, SOT-23-5, LCSC C963430 (SBVS338H), one per petal, 1 µF ceramic in and out | +1V8A-P1…P8 from the head's +3V3: 1.5 V across each, past the 1.0 V its PSRR is stated at (VIN = VOUT + 1.0 V) |
| L1–L8, C | 33 µH SWPA3015S330MT (C68342) + **C_P** (47 µF aluminium polymer + 1 µF 50 V, as on the Báze), one per petal, behind its LDO | +1V8-P1…P8; the filter −31 / −41 / −49 dB at 25 / 45 / 80 kHz (`../baze/calc/supply.py`) |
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
line to the RP2354B and its petal's clock, one SELECT to GND and one to VDD; VDD = +1V8-Pn with
**one 0.1 µF at each, C0G** — the sheet (SPH0641 Rev B §6): bypass near each VDD pin, and
*"capacitors near the microphone should not contain Class 2 dielectrics"* (X7R/X5R are
piezoelectric: they sing and pick up). The petal's 47 µF and the X7R parts kept away from the
microphones, by the petal's root. A C0G 0.1 µF at JLCPCB (0603/0805) — **(m)**, to be found.
Bottom port, on the board's back, the sound through a hole (the coupons decide the hole and the
thickness).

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
and the knocker strikes it, so every knock meets the surface with the spring's force. Which
actuator — a push solenoid or a voice-coil exciter — is settled on the coupon. **One output drives
either:**

| ref | part | net |
|---|---|---|
| J8 | 2-pin connector to the actuator in the rod's housing | pin 1 **SYS**, pin 2 **KNOCK** |
| Q50 | **AO3400A**, N-MOSFET 30 V 5.7 A, 48 mΩ at 2.5 V gate, SOT-23 — **LCSC C20917, basic** | drain KNOCK, source GND |
| D50 | **SS34**, Schottky 40 V 3 A, SMA — **LCSC C8678, basic** | across the coil: anode KNOCK, cathode SYS |
| R50, R51 | 100 Ω in the gate, 100 kΩ gate to GND | Q50 held off while the processor boots |
| C50, D51 | **a capacitor in series between the PWM pin and R50** (0.47 µF **(m)** — with R51 about 50 ms), **a small diode from GND to the gate** (1N4148's kind) | **the pulse's longest length is the hardware's**: a pin stuck high lets the gate fall back by itself, so a hung processor cannot leave the coil on; the diode empties the capacitor between pulses. The values with the actuator |
| C | a C_P (47 µF aluminium polymer + 1 µF 50 V) at J8 | SYS's branch end |

**The gate from P2_13, PWM0 CH0 M0:** the pulse's length and repeat set in firmware —
one pulse of ~10–20 ms for a solenoid, short pulses for an exciter — and limited there; C50 and R51
limit it besides, whatever the firmware does, so a coil is never left on. **The person's own hammer
needs nothing:** the first loud arrival triggers.
