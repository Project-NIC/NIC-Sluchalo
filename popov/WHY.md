<div align="center">

# Popov: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Popov](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## The supply

- **The amplifier on the 3.3 V converter, an enable line across the port:** set aside; the
  amplifier's supply comes from the cell's rail through an electronic fuse on the Báze, which is
  also its switch; its logic from +3V3. The amplifier's power does not pass the 3.3 V converter; a
  failed converter is cut off; no enable line crosses the port.
- **An isolator of two channels, the UART alone (TI ISO7721):** set aside for the ISO7741 and its
  four. With the reset and BOOT across the barrier the Báze restarts the head and loads its
  firmware like any other unit's.

## Onto a live line

- **A guard that leaves the leads to care:** set aside. The output is guarded in two stages —
  resistors before the capacitors, a TVS behind them, resistors again, then the diodes to the supply
  — and the leads moved from line to line with Popov running are an ordinary use: a tool left
  running and clipped from line to line is how such a tool is used, and a measurement can fail, so
  the parts take the pulses by themselves. With the TVS and the diodes on one node the diodes open
  first and the whole pulse goes into the supply, whose ceiling is the amplifier's 40 V (SGM8434-2Q
  REV. A). Weighed and left: all the resistance behind the amplifier (the branch on the return lead
  and the fuse would meet a touch with none); a choke at the input (it cuts the bands); a 5 kW TVS
  (1.5 kW takes ~3 kW over 10 µs, with less capacitance — Bourns SMCJ, REV. 09/20, the pulse curve);
  relay 1 opening by itself when the line goes, as the guard (it may come as a help, no more). In
  [`README.md`](README.md), *Onto a live line*; the sums in [`calc/popov.out`](calc/popov.out).
- **Other values for the guard:** set aside for 2 × 10 Ω before the capacitors, 4.7 Ω to each
  output, Schottky diodes and at least 47 µF with a one-way TVS (SMCJ24A) on the amplifier's supply.
  The fuse's sheet (SIBA 7017240, G17240 Rev. 3) sets the resistors before the capacitors against a
  maker's rule of 22 % of the pre-arcing I²t for 100 000 pulses and 38 % for 1 000 (Littelfuse's
  Fuseology, by a search's excerpt). To the outputs: 4.7 Ω let ~3–4.3 A into the diodes beside the
  amplifier's own 1.6–2.0 A limit and cost ~1.5 dB of the level at 1 W; 10 Ω each would cost ~2.8
  dB, 2.2 Ω would ask the diodes for ~9 A. They are ordinary pulse-proof SMD resistors of 1 W, not
  wire-wound: ~0.1–0.2 W each in use, ~7 mJ at most in the worst move. On the supply the worst move
  adds at most ~5–8 V on 47 µF and the TVS holds ~31 V, under the amplifier's 40 V. In
  [`README.md`](README.md), *Onto a live line*; the sums in [`calc/popov.out`](calc/popov.out).
- **The 0.63 A fuse of the family, or 40 Ω before the capacitors:** set aside for the 1 A (SIBA
  7017240.1). On the sheet's figures (G17240 Rev. 3) its pre-arcing I²t is 0.32 A²s for 0.15 A²s, so
  the worst move at 500 V is 19 % of it for 40 %, under the 22 % a fuse bears 100 000 times, and the
  continuous 0.4 A is 40 % of it for 63 %. With the 0.63 A the worst move with the capacitors
  charged was 9 %, 26 % and 40 % at 230, 400 and 500 V; under 22 % at 500 V the resistors would have
  been 40 Ω, ~0.6 W more at 180 mA. Both fuses are gone within 6 ms at ten times their current, and
  a fault behind the 2 × 10 Ω draws 11–25 A. The resistors before the capacitors so stay 2 × 10 Ω.
  In [`README.md`](README.md), *Onto a live line*; the sums in [`calc/popov.out`](calc/popov.out).
- **The 3 W resistors, the 3 A, 40 V diodes, diodes of 10 A, 100 V:** set aside for parts by type,
  each a pattern, another maker's part of the same figures doing: TT Electronics W22, 10 Ω, 7 W
  before the capacitors; TT Electronics PWC2512, 4.7 Ω to the outputs; Taiwan Semiconductor SS56ALH
  diodes, 5 A, 60 V. Read from the sheets. The 10 Ω grow from the 3 W class to 7 W: the 3 W W21's
  1.2/50 µs figure at 10 Ω, ~600 V, is under the worst move's 707 V on each, the W22's ~900 V over
  it, and it runs ~28 °C warm for ~56 °C (44 and 88 °C/W). The diodes grow from 3 A, 40 V to 5 A, 60
  V, the worst move being 4.3 A, and no further: two on an output are ~0.5 nF, where the amplifier
  keeps ~50° of phase margin at a gain of 1 and has ~45° at 1 nF. Of 10 A, 100 V the current would
  do, but a 100 V part of the same series drops 0.76 V at 5 A for 0.59 V, and a larger junction
  costs the margin.
- **The TE Axicom IM as the relays:** set aside. Two changeover contacts in 10 × 6 mm, but 250 V AC
  switching, 750 V rms across open contacts and 1800 V rms contact to coil (TE 108-98001), short of
  live lines up to 500 V rms.
- **A gas discharge tube alone, a varistor in the TVS's places, a smaller disc, a varistor without
  its fuse:** set aside for a varistor carrying its thermal fuse, in one part, of the three-lead
  kind. A varistor that has worn heats on the line, and the fuse on it parts it; the third lead
  tells that it has parted, or Popov would go on unguarded and unaware. A gas discharge tube alone
  gives the fuse up when it fires, which it would do on a switching transient too, each time at the
  cost of the 1000 V fuse; a varistor for 31 V DC stands at 77 V with 10 A (Bourns MOV-14D390K, REV.
  07/25), over the amplifier's 40 V; the series' 14 mm disc, ~170 pF for ~275 pF and 17 × 22 mm for
  23 × 28 mm, has half the surge current and energy, where the capacitance does not count and the
  chokes and capacitors set the size.

## The output

- **No choke across the amplifier:** set aside for a place for one in the high modes, from the high
  branch's amplifier end to the return lead, the low branch's Murata 22 mH again, fitted or not by
  the bench. Relay 2 switches it by itself, with no contact more: across the amplifier in the high
  modes, shorted in the low one. It keeps the high branch's end by the return lead while relay 2
  travels (a ring of ~10–23 V, where the end let go falls ~100–220 V behind the line and meets the
  amplifier with 5–11 A), and takes about half of that branch's 50 Hz past the amplifier, only
  ~0.03–0.15 W of the supply. It does nothing against a touch's pulse, which lies inside the bands.
  In [`README.md`](README.md), *The output*; the sums in [`calc/popov.out`](calc/popov.out).
- **Two coupling capacitors a branch, and the others weighed:** set aside for one part a branch:
  0.47 µF above for the pair of 0.82 µF, 1 µF below for the pair of 2 µF, class X1 of 600 V AC (the
  pattern KEMET R58). Two halves come larger than one whole, for their cases: two parts of ~31 cm³
  for four, and each bears 500 V at +10 % by itself. With 0.47 µF for 0.41 µF the output is almost
  as it was: the middle and high bands 77 mA for 74 mA, the worst move 19 % of the fuse's I²t for 18
  %, its ~150 V/µs on the one part within the sheet's 225 V/µs. Weighed and left: parts of 530 V AC
  (TDK B32914) and 480 V AC (Faratronic MKP65), under 500 V at +10 %; KEMET's F873 of 760 V AC, ~43
  cm³ for 1 µF; one 1 µF above, where the low band would lose 43 % on a line of 50 Ω; pairs of 330 V
  parts, whose lists read have neither 0.82 µF nor 2 µF.
- **A flat box, two flat 10 mH chokes:** set aside; the box is as thick as its parts ask, and the 22
  mH choke stays one part, 22 mm high. At a transmitter a thicker box troubles nothing. Two flat 10
  mH chokes of the same series in series (Murata 1410604C, 14 mm high) would give ~5 % less of the
  low band, 8.7 Ω for 7 Ω and two places on the board.
