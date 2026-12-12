<div align="center">

# Iljič

**The voltage and the current, a unit for any head.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

Iljič finds a cable by the mains or a tracer on it, near the surface, for any head that carries
it. **Two halves, each fitted alone or both:**

| half | senses | how |
|---|---|---|
| **the plate** | the cable's **voltage** — a live cable with no load too | a copper comb on the head's face, a grounded guard round it and a ground behind, so it hears forward only and makes no shorted turn; a **TI LMP7721** as a charge amplifier — a plate of gigaohms wants an input of femtoamperes: 3 fA bias (±20 fA at the most at 25 °C, ±900 fA at 85 °C), 10 fA/√Hz and 7 nV/√Hz at 1 kHz (SNOSAW6E) — with **one fixed 47 pF**, no switch — a switch's own capacitance would sit across a smaller step; the DC path **one real resistor of a few GΩ**, its value by the script; no T network, which multiplies its small resistor's noise with its value |
| **the coil** | the cable's **current** | a small Mn-Zn ferrite, **~6 × 40 mm** — or Ariadné's rod, Ø10 × 80–100 mm, where the head takes it — ~200 turns, its axis square to the surface, into a **TI THS4551** as a **differential** transimpedance input — both ends of the floating coil held in a virtual short, so what both leads catch alike is rejected — and into the converter: a null over the cable and the phase turning over on either side — against the plate's phase, the side the cable lies on |

**One converter, a TI ADS127L14** (SBASAM0B rev. B: four channels, 24 bit, sampled at one instant),
**clocked by its own 32.768 MHz oscillator** in max-speed mode ([`../WHY.md`](../WHY.md) 78), as on
every head that hears a field: the plate on two channels, the coil on two, each pair averaged, which
takes the converter's own noise down by ~3 dB (that TI describes this use: unverified). **Its own
processor, an STM32H723** (LQFP-100, as every head's; ST DS13313 Rev 5), reads it and does the
narrow filters, the phases and the side. **It talks to the Báze itself, on a small port of the
Báze's own at 3.3 V** — UART, the strobe, reset and power on its own cable — so the head's processor
and its voltage do not matter to it. The output is flat in frequency on both halves from 50 Hz — the
charge amplifier by its capacitors' ratio, the coil above its R / 2πL — to ~130 kHz for the cables;
**the discharges,** a joint or a cable sparking, are heard higher, up to the converter's own band:
at 1024 kS/s, its sinc4 filter at OSR 16 in max-speed mode, 25.1 µV r.m.s. and −3 dB at 232.7 kHz
(SBASAM0B, Tables 6-2, 7-3; at OSR 12, 1066.6 kS/s, the noise grows to 66.1 µV). It runs slow to
draw little.

**The sums** ([`calc/iljic.py`](calc/iljic.py), [`calc/iljic.out`](calc/iljic.out); the plate's
coupling from NIC-Sluchalo's `calc/iljic_amp.py`, the plate, its trace and the input there taken as
20 pF), in 0.1 s. **The plate** at 47 pF takes a bone-dry wall at a tenth of full swing; the mains
through a damp one stand **24–42 dB** over the noise with the LMP7721 and 10 GΩ, 24–37 dB with 3 GΩ,
23–31 dB with 0.7 GΩ — against 17–30 dB of a TLV9062 with 0.7 GΩ on the processor's own converter.
The low end is the amplifier's current noise if its 1 kHz figure (10 fA/√Hz) held flat down to 50
Hz; the high end the DC path's own noise, the current noise then the bias's shot. Neither sheet
gives it below 1 kHz: the first board measures it. A tracer at 33 kHz through a damp wall: 84 dB.
The discharges' wide band is the converter's: 25.1 µV r.m.s. at 1024 kS/s, 17.7 µV two averaged,
against the front's 4.3 µV. **The coil** on the THS4551, 6 × 40 mm, hears a tracer's 5 mA at 1 m 70
dB over its amplifier's noise and the mains' 1 A at 30 cm 34 dB, at 3 cm 100 and 74 dB; Ariadné's
rod, 10 × 80 mm, 81 and 45 dB, at 3 cm 111 and 85 dB. No gain beyond these: a cable near is orders
stronger than a far one.

**Where it is fitted** ([`../WHY.md`](../WHY.md) 74): both halves on Netopýr and on Malčik; none
on Rys, Ariadné or Jezevec — over the ground the soil screens a buried cable's charge, and
Ariadné's rods and Jezevec's ring do the current.

**The LMP7721** (TI SNOSAW6E): one channel, SOIC-8, two unconnected pins between the inputs and
the supplies to be tied to the guard; 1.8–5.5 V, GBW 17 MHz, 1.3 mA. **Not the THS4551 on the
plate:** a bipolar input, its bias up to 1.73 µA and its current noise 0.5 pA/√Hz (SBOS778D), a
hundred times the DC path's own 4.9 fA/√Hz.

**A PSRAM for the discharges' snippets: AP Memory APS25608N-OBR-BD** — 256 Mb, octal SPI on both
clock edges, 200 MHz, 1.62–1.98 V, mini-BGA 24, 6 × 8 × 1.2 mm, pitch 1.0 mm (AP Memory's sheet:
to keep) — on one of the H723's Octo-SPI ports, in the unit's 1.8 V domain. The H723 drives
it at 100 MHz on both edges with the strobe, 200 MB/s, from 1.71 V (DS13313 Rev 5, Table 78; PC2
or PC3 on its data lines bring it down to 47 MHz, note 4): a faster part, as AP Memory's
APS256XXN-OB9 at 250 MHz (rev. 1.2), gives nothing more on this bus. Two averaged signals at
1024 kS/s and 24 bit are 6.1 MB/s: the processor's 564 KB hold under 0.1 s of them, the PSRAM
about 5 s.
**The THS4551**: the rods' front amplifier of Ariadné, a fully differential amplifier; its sheet to
keep, its supply from ~2.7 V (to confirm) to 5.4 V.

## Open

- The LMP7721's LCSC number; the plate's connector; the converter's input levels and clamp.
- **The DC path's value:** 3 GΩ settles in 0.14 s, 10 GΩ gains up to 5 dB more and takes 0.47 s;
  what a board's surface leaks on a damp site, in the gigaohms (rough), weighs on the larger.
  How much stronger the plate's coupling is laid on a cable, and so its margin.
- **The LMP7721's current noise below 1 kHz:** measured on the first board, the input open.
- **The PSRAM:** AP Memory's sheet for the APS25608N to keep; its stock; its eleven pins on the
  LQFP-100's ports A–E — the pin table has candidates for each, set at the detail.
- **The converter's supplies** from the head's 3.3 V: AVDD1 5 V, IOVDD 1.65–1.95 V (SBASAM0B,
  recommended conditions) — the unit's processor at 1.8 V with it, as Ariadné's head's, its UART
  translated to the port's 3.3 V; on Malčik the pins stand on 2.0 V, over IOVDD's top.
- The ferrite, searched wide with Ariadné's rods.
