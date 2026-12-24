<div align="center">

# Ariadné: the parts

**The parts chosen, each with the requirement it meets.**

↑ [Ariadné](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

*The types, packages and processors, each with the requirement it meets. No pins and no values
beyond what the choice needs; those are the detail's. A part marked **(search)** is still to be
found wide — several makers and distributors, the Chinese among them — before it is named.*
The blocks are [`PRINCIPLE.md`](PRINCIPLE.md)'s, the figures
[`PRINCIPLE.md`](PRINCIPLE.md)'s.

## The rods and their fronts — four channels alike

| block | part | what it meets |
|---|---|---|
| rod | **Mn-Zn ferrite rod Ø 10 mm, 80–100 mm long**, any Mn-Zn grade: the shape sets the rod's own permeability, 45.6–48.9 for an initial 500–2000 (`calc/ariadne.out`), and the calibration windings take the rest. Found: generic 10 × 100 mm Mn-Zn rods from China, no grade given (RVFM A2-AR-10X100 at Rapid, ~£1; eBay sellers from Nanjing and Putian, ~$9); **Amidon R33-037-400**, 33 mix, 9.5 × 101.6 mm (~$17, its sheet to read); **Ferroxcube ROD10/200-3B1**, Mn-Zn, initial 900, 10 × 200 mm, at Farnell (order code 2103384, ~€9–14), cut in two; its Ni-Zn sister -4B1 there too (2103385); Fair-Rite's 77 rods (initial 2000) not in this size; TME lists no 10 × 100 mm rod. **Ferroxcube's 3B1 from Farnell, two rods cut into four 100 mm pieces, the documented choice; the generic ones for cheap trials** — the losses at 130 kHz checked on the bench by the coil's Q | the sensitivity the principle counts on: 5 mA at 1 m 59 dB over the noise |
| winding | ~200 turns of enamelled wire **on the rod's middle third**, where the flux peaks; a few turns of the calibration winding over it | flat in field above ~240 Hz in a virtual short; the four matched to ~1 % |
| shield | a Faraday shield, gapped so as not to be a shorted turn, to the analog ground, **stood off the winding** | the winding deaf to the mains' voltage; a shield laid on the winding would add most of its capacitance |
| cable | a shielded twisted pair from each rod to the board, the shield grounded at the board alone | the rods 12.5 cm from the board's copper |
| S1, the front | **TI THS4551**, a fully differential amplifier, as a transimpedance stage: the winding into its virtual short, a small resistor in series with each leg, two low-leakage diodes anti-parallel across the pair as the surge clamp, the feedback by a script | the rod's current flat in field; its resonance damped; the cable's capacitance unloaded |
| S2, the driver | **TI THS4551** again, the converter's driver and the anti-alias pole, with the RC the converter's sheet asks at its input | the THS4551 is the driver TI's sheet of the converter names (SBASAM0B, application) |

## The converter

| part | what it meets |
|---|---|
| **TI ADS127L14IRSHT**, four channels, 24 bit, simultaneous, VQFN-56 7 × 7 mm (SBASAM0B rev. B) | the four rods at one instant; up to 512 kS/s wideband; 112 dB dynamic range at 200 kS/s |
| **TI REF6041**, 4.096 V on REFP, REFN on the analog ground — the converter has no reference of its own; its precharge buffers on, so the reference needs no amplifier beside it | the full scale ±4.096 V differential |
| supplies: AVDD1 **5 V** (the input's common mode is 2.5 V), AVDD2 1.8–5 V, **IOVDD 1.8 V** (1.65–1.95 V, SBASAM0B, recommended conditions) | the converter's own windows |
| its data on the **frame-sync port**, one to four lanes, into the processor's serial audio blocks; its setup on SPI | the samples in, the processor free |

## The head's processor and power

| part | what it meets |
|---|---|
| **ST STM32H723VGT6**, LQFP-100, as every head's (DS13313 Rev 5): two SAIs for the converter's lanes, SPI for its setup, a 12-bit DAC for the calibration windings, a USART to the Báze; CORDIC and FMAC for the phases and the narrow filters | the field, the place, the heading, the depth computed in the head |
| **an octal PSRAM at 1.8 V (search)** on the STM32H723's Octo-SPI | the sparking mode's snippet: ~614 kB for 50 ms at 1024 kS/s, over the chip's 564 KB of RAM ([`WHY.md`](WHY.md)) |
| **the head's processor at 1.8 V**, in one domain with the converter's IOVDD and AVDD2 — no translators between them | the converter's interface is 1.8 V CMOS only (SBASAM0B, recommended conditions: IOVDD 1.65–1.95 V) |
| **the link to the Báze at the port's 3.3 V:** **TI SN74AXC4T245** (SCES877B: four bits in two pairs, each pair's direction set by its own pin, each side 0.65–3.6 V) — the head's UART out on one pair, the Báze's UART and the reset in on the other; direction set, no auto-direction parts | the port at 3.3 V for every head |
| **5.0 V analog:** **TI TPS61022** (SLVSDX7D: 2 × 2 mm VQFN, 0.5–5.5 V in, 2.2–5.5 V out, 1 MHz, forced PWM by a pin) boosting the port's 3.3 V to **5.4 V**, outside the band and never skipping; behind it, each through a π filter, **three LP2985-5.0** — one for the converter's AVDD1 and the REF6041, two for the fronts, two channels each. **1.8 V:** **TI TPS7A2018** (SBVS338H, 300 mA; LCSC C963430) from the port's 3.3 V for the processor, the converter's IOVDD and AVDD2 behind a bead and a choke | ~58 mA at 5 V and ~96 mA at 1.8 V: ~0.21 A from the port, 0.69 W (`calc/ariadne.out`); nothing switching in the band |
| the board: **four layers**, a whole ground plane, the four inputs short and symmetric, the converter's clock and the digital lines kept from the analog | the noise the principle counts on |

## Open

- The PSRAM's part, and its Octo-SPI pins on the LQFP-100 beside the two SAIs.
- The front's resistors and capacitors, the T network's values, the calibration winding's turns
  and current — by a script, at the detail.
