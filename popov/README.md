<div align="center">

# Popov

**Iskra's sender into a wire.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

Decided, to be built; what is still open is at the end. *Its sums in
[`calc/popov.py`](calc/popov.py), the output in [`calc/popov.out`](calc/popov.out).*

- **Straight onto the wire,** as the UT25CL and the other stations: one lead on the conductor, the
  other to earth (one current, found deep and far) or on a second conductor (a pair, picked out
  of a bundle, its neighbours quiet). **No induction** into a cable. **Live wires too, up to about
  500 V AC:** the coupling and the protection rated for the mains, by IEC 61010's measurement
  category.
- **Small and plain, a compromise on purpose:** one board, one amplifier chip, one mode at a time;
  the professional stations' cases of relays and hand-tuned filters are not followed. The UT25CL
  draws at most ~1.5 W from its cells (its manual, §10.1) and is enough in a building; Popov's
  budget is ~1 W from its amplifier's supply.
- **A head on small port A** of Iskra's Báze, **floating:** the whole head — its H723, the
  amplifier, the measuring, the relays — sits on the line's side; only its power (two isolated
  supplies), its UART, reset and BOOT (a digital isolator) and the flyback's optocoupler cross the
  barrier. The Báze commands it, switches its amplifier's supply on and off and computes nothing for
  it in real time.

## The tones

- **Four bands, four slots in each** (four Popovs at once on a site), the bands put where the
  professional stations are not; the low band's slots 25 Hz from the 50 Hz harmonics:

  | band | slots | step | filter | for | clear of |
  |---|---|---|---|---|---|
  | low | 1025, 1075, 1125, 1175 Hz | 50 Hz | ~0.1 s | long runs, steel, a live loaded circuit full of electronics, crowded routes; needs a return through the line | Radiodetection's 982 and 1090 Hz and Ridgid's 1 kHz unless set on the same site |
  | middle | 6625–7225 Hz | 200 Hz | 25 ms | general; **carries the data** | 4096 and 8192/8440 Hz |
  | high | 27 425–28 025 Hz | 200 Hz | 25 ms | the same, shorter runs, data cables | the VLF stations to ~25 kHz, SubSite's 29 kHz, the electricity meters' 36–91 kHz |
  | fourth | 110 425–111 625 Hz | 400 Hz | 12.5 ms | high resistance, open ends, thin pairs; mostly dead lines; off unless asked | 100 kHz (RD8200), 125 kHz (Fluke 2042, to verify), 131 kHz; EN 50065's band B |

  - **The professionals' frequencies:** Radiodetection's transmitters 163–1450 Hz in many steps,
    4096, 8192, 8440, 9820 Hz, 32 768 and 65 536 Hz, 82, 83, 131 and 200 kHz (their Tx data
    sheet); RD8200 100 kHz; Leica the same with 98 and 128 Hz; 3M Dynatel 577 Hz, 8, 33, 200 kHz;
    Ridgid 128 Hz, 1, 8, 33 kHz; SubSite 8 and 29 kHz; Amprobe and the UT25CL 33 kHz (makers'
    listings). The time stations (DCF77 77.5 kHz and others) and the long wave from 148.5 kHz kept
    clear; these from memory.
  - **Why the low band reaches far is mostly the line:** a higher frequency leaks out through the
    cable's capacitance to earth and onto other lines (×f), and steel's loss in dB grows as √f.
- **Two modes, one at a time:** **middle and high** together, the default (the fourth on request),
  or **low** alone. What passes a breaker, a board or the loads the receiver shows band by band
  within a mode.
- **Partial compatibility:** one plain carrier on a professional station's frequency, chosen from a
  list — 512, 577, 640, 982, 1000, 1090 Hz; 8192, 9820 Hz; 29, 32.768, 65.536, 83, 100, 131,
  200 kHz — so a Radiodetection, 3M or Ridgid receiver hears Popov; the UT25CL's receiver shows the
  strength, its code being unknown. A pair for the current's direction can be sent from the same
  DAC; whether their receivers take it is not known. Nothing is added to the hardware for it.
- **The signal:** every carrier at a constant amplitude, its phase stepped by a known pseudorandom
  sequence with smooth steps (~10 a second in the low band, faster above), so the amplifier's
  supply stands still and the strength read stays calm.
  - **The strength from the carrier,** in a window of its band's length sliding every few
    milliseconds: ~10–25 ms in the middle and high bands, ~0.1 s in the low.
  - **The current's direction from the sign of the correlation** with the known sequence: current
    coming back by another line arrives inverted. **A disturbance on a carrier** shows in what is
    left once the known signal is taken out.
  - **The data on the middle tone only:** a known preamble, never inverted (the time and the
    direction), then the bits coded by differences, so an inverted signal reads the same; a check
    on every frame. The slot says whose a carrier is.
- **Weighed and left:** all bands at once into one amplifier (the low band asks voltage, the others
  current, and a linear stage burns the difference); four tuned branches at once (a four-way
  crossover); alternating the bands in time; codes instead of slots (a Gold code of 1023 separates
  only ~24 dB, a near Popov drowns a far one, and ~30 dB takes seconds); an amplitude wobble (the
  strength jumps, the supply must follow it); eight slots a band (four keep the low band inside its
  choke's resonance).

## Who is who

- **A number on each Popov, set by hand, 1–4,** unique on the site; numbers 5–8, if ever needed,
  share slots 1–4 with a second code, separated only ~20 dB, and the receiver warns. A receiver (a
  Báze or a Malčik) shows every Popov on the wire and commands only the numbers set on it.
- **Two ways of working:** without the radio, each Popov set by hand (mode, number); with the
  radio, LoRa as a walkie-talkie channel — every receiver hears it, any of them may command, every
  Popov and receiver that hears a command follows it. One that missed it finds the Popov again on
  the wire by its slot, within a frame or two: **the wire is the truth,** the radio only quick. Two
  commands at once: the later number wins.
- **The scan:** a coarse FFT of 1024 points over the band ten times a second and a narrow filter on
  each carrier, well within a third of an H723's peak on Malčik's four channels.
- **A slot disturbed** shows by the noise in the empty bins beside a carrier, by what the code
  leaves and by frames failing their check. **A move is by hand and rare:** the receiver suggests a
  quiet place, the user confirms; otherwise the slots are fixed and every receiver knows them.

## The frames and the radio

| where | the bytes |
|---|---|
| the wire, on the middle tone | the number (3 bits, a check on the slot), the echo of the last command's number (4 bits), a spare bit · the current, on a logarithmic scale · the battery (4 bits) and the mode (4 bits) · CRC-8. With an error-correcting code of rate 1:2, 64 bits: 1.0 s at 64 bit/s, ~86 Hz wide |
| the radio, a command, 8 bytes | to whom (a mask, a bit a Popov) · the command's number (4 bits) and the command (4 bits) · the place of each of the four bands, a byte each (256 steps of the grid) · the level (4 bits) and the bands on (4 bits) |
| the radio, a Popov's answer, 8 bytes | the number and the echo · the current · the battery and the mode · where its four bands are |

The preamble marks the start on the wire; on the radio, LoRa's own CRC-16.

- **LoRa at 869.4–869.65 MHz** on the optional sub-GHz radio (ERC/REC 70-03, March 2024, Annex 1,
  h1.7: 500 mW e.r.p., duty ≤ 10 %, 360 s an hour, each transmitter). 8 bytes take 36 ms at SF7,
  124 ms at SF9, 0.99 s at SF12 (125 kHz): ~2 900 messages an hour at SF9, ~360 at SF12; only the
  one commanding sends. SF9 near, SF12 far, set for the job; the power set by each end from the
  level it receives.
- **The answer on the wire or by radio:** the echo of the command's number in the wire's frame;
  when none comes within k of the commander's periods, the next command asks for it by radio,
  answered in the slot of the Popov's number after the beacon (4 slots: 0.8 s at SF9, 4.8 s at
  SF12; a beacon a minute at SF12 is 1.7 % of the time). On the wire all send at once, with no
  clock.
- **No forced switch-off:** Popov stays on until told, or for a time the user sets.

## The output

- **One mode at a time through one amplifier, its supply following the level (class H).**
  - **The drive:** the H723's DAC with its buffer off (ST AN4566 Rev 6), 2.048 MS/s → a 3.3 V
    op-amp, the buffer and a 3rd-order filter at ~300 kHz, around 1.65 V → a coupling capacitor →
    the amplifier at a gain of ~10. The DAC brought from 0 to mid-scale slowly at start, so nothing
    jumps into the line.
  - **The amplifier: SG Micro SGM8434-2Q, both channels as a full bridge** (B inverting A), from
    one supply of 5–23 V, both outputs resting at half of it (a divider on the + inputs), so no DC
    lies across the load: ~21 V peak between them, ~15 V rms. Its sheet (REV. A): 5–36 V, a 1.8 A
    limit, 9 V/µs typical (one output's full swing to ~84 kHz; ~11 V peak an output at 131 kHz),
    3.2 MHz, ~2.75 mA a channel idle, thermal shutdown at 160 °C; SOIC-16 at 58.1 °C/W with no
    pad, the heat leaving through the four −VS pins into copper.
  - **The supply set just above the peak asked** (the peak measured + ~0.5 V); it moves only with
    the level or the line, slowly, every tone having a constant amplitude.
  - **~1 W from that supply** by default. Into a dead line of 1 Ω: the middle and high bands
    ~75 mA each, the fourth alone ~155 mA, the low alone ~140 mA; the amplifier ~0.3–0.7 W.
  - **Later, if ever:** four bipolar transistors in DPAK after the chip (class AB: two diodes
    between the bases on the same copper, ~1 Ω in the emitters); class D; TI THS6222 (SBOS974F: a
    differential powerline driver, 8–32 V, VQFN at 43.4 °C/W, its mid-supply buffer inside).
- **Two branches, relay 2 picks one** on the amplifier's side; the other branch's amplifier end goes
  to the return lead, so its 50 Hz passes by the amplifier:
  - **high:** one 0.47 µF X1 of 600 V AC — the middle, high and fourth bands and the
    compatibility tones from 8 kHz up;
  - **low:** one 1 µF X1 of 600 V AC and **one Murata 22 mH** in series (1400
    series, 1422604C, KMP_1400C_E01: ±10 %, at most 6.962 Ω, self-resonant at 0.2 MHz, a
    bobbin ~30 mm across and ~22 mm high, 30–65 g; its 0.4 A is where the inductance has
    fallen to 60 % or the part is 50 °C warmer, whichever comes first), resonant at ~1073 Hz:
    its slots see ~38–46 Ω into a line of 1 Ω; the compatibility tones of 982–1090 Hz go
    through it well, those of 512–640 Hz at ~165–245 Ω.
  - **One capacitor a branch,** each bearing the line by itself, 500 V at +10 %: the pattern
    KEMET R58, class X1, 600 V AC, 110 °C (F3134_R58, 5/26/2025): 0.47 µF in 14.0 × 28.0 ×
    32.0 mm and 1.0 µF in 18.0 × 33.0 × 32.0 mm, 27.5 mm between the leads, 225 V/µs. The
    worst move is ~150 V/µs on the 0.47 µF and ~52 V/µs on the 1 µF.
  - **The low mode on 400–500 V too,** the supply held at ~5–6 V, the low band needing only volts:
    the amplifier, the resistors and the choke together ~1.5–1.8 W at 400 V, ~2.2–2.4 W at
    500 V; the choke's peak 0.25–0.36 A of its 0.4 A, so its inductance may fall at the
    mains' peaks there and the resonance rise with it: to the bench.
  - **The other branch's share** of a band into 1 / 50 Ω: the low 7 / 22 %, the middle 2 / 8 %,
    the high and the fourth under 2 %.
  - **A place for a choke across the amplifier in the high modes,** from the high branch's
    amplifier end to the return lead: the low branch's Murata 22 mH again. Relay 2 switches it
    by itself: it lies across the amplifier in the high modes and is shorted by relay 2 in the
    low one. It keeps the high branch's end by the return lead while relay 2 travels, a ring
    of at most ~10–23 V; let go for 1 ms on a live line, the end falls ~100–220 V behind and
    meets the amplifier with 5–11 A. It takes about half of that branch's 50 Hz past the
    amplifier, ~0.03–0.15 W less from the supply. To the tones it is ~0.9 kΩ at 6.6 kHz and
    more above; its peak ~0.07–0.13 A of its 0.4 A. Against a touch's pulse it does nothing.
    Fitted or not by the bench.
  - **The return lead** goes straight to the bridge's other output; the series parts stand in the
    signal lead only.
- **The level in milliamps,** about 3 dB steps, the power shown beside it, low by default. **Two
  voltage modes:** data and telephone lines at most ~5 V peak, under where a line's surge
  protectors clamp (the voltmeter sees 5–60 V DC or ringing, or the impedance looks like ~100 Ω or
  ~600 Ω with no mains); otherwise up to ~15 V rms. The level rises from the lowest and stops at
  the current asked or at the power; a high impedance never sends it to the ceiling by itself.
- **On a short:** the series resistors hold a short on the line to ~0.7 A; the supply falls back
  to 5 V when the H723 sees the current far above the asked; the amplifier's own limit and
  shutdown remain.
- **Heat:** usually ~0.7–1 W in the box; at worst ~2–2.5 W (the low mode on 500 V). A closed box
  ~245 × 122 × 40 mm rises ~1.4–2.3 K a watt; two NTCs make the H723 lower the level.
- **The box is as thick as its parts ask:** the chokes stand 22 mm; the 1 µF
  capacitor, the 0.47 µF and the varistor lie, at 18, 14 and 12 mm. About 28 mm inside, an
  estimate with the board, within the 40 mm counted above.

## Onto a live line

- **From the leads in, the signal lead:**
  1. **one fuse:** ceramic 6.3 × 32 mm, 1 A, very fast (FF), 1000 V AC/DC, 30 kA — SIBA
     7017240.1 (G17240 Rev. 3: 750 mV and 0.8 W at its rated current; pre-arcing I²t 0.32 A²s at
     ten times it, a minimum, gone there within 6 ms). The continuous ~0.4 A at most with the
     50 Hz is ~40 % of it. A touch at the peak charges both branches through the resistors of
     step 5: ~0.015 A²s at 500 V, ~0.003 A²s at 230 V, 5 % and 1 % of the fuse's; the leads
     moved with Popov running, below;
  2. **a varistor across the leads, with its thermal fuse in the one part,** which parts it
     from the line when it has worn and heats; of the three-lead kind, the third lead telling
     that it has parted. The pattern Littelfuse iTMOV TMOV20RP575M, a 20 mm disc (TMOV and
     iTMOV series, revised 10/15/25): 575 V AC for the line's 550 V at +10 %; 1568 V at
     100 A; 10 kA once and 6.5 kA twice over 8/20 µs; 375 J; ~275 pF; parted, it holds off
     600 V; at most 23 × 28 × 12 mm. The series' 550 V part stands at 1500 V, its 625 V part
     at 1650 V. A gas discharge tube in series if wanted;
  3. **the voltmeter** (below), here, so it reads the line with the fuse gone or the relays open;
  4. **relay 1, the input:** both contacts in series, the line's voltage across two gaps; its
     opening contact discharges the coupling through 1 kΩ; a bleeder of 10 MΩ across each
     capacitor should a relay stick;
  5. **two wire-wound pulse resistors, 10 Ω each,** before the branches, so that both charge
     through them: touching at the peak, 16 A at 230 V and 34 A at 480 V for ~10 µs. They stay
     at 10 Ω, by the fuse's own figures (below). The pattern is TT Electronics W22-10RJI,
     vitreous enamelled, 7 W, at most 22 × 8 mm (W20 series, 09.26). By its graphs at 10 Ω: a
     1.2/50 µs surge of ~900 V and a pulse of ~10–20 J, for the worst move's 707 V and ~0.7 J
     on each and a surge's ~780 V; ~0.3–0.4 µH, under 0.3 Ω in the fourth band. At 44 °C/W it
     is ~28 °C warmer at the ~0.6 W of the low band on 500 V; its materials are inorganic,
     "inherently non-burning". The series' 3 W W21 stands at ~600 V and ~3–5 J, under the
     worst move's voltage. A fault leaves at least ~3 J in each before the fuse opens (10 Ω by
     its pre-arcing 0.32 A²s; the arc's share unknown);
  6. **the shunt, 0.1 Ω,** into AMC3301 (below);
  7. **the two branches and relay 2** (above);
  8. **between the branches and the amplifier, two stages:** a bidirectional TVS from relay 2's
     amplifier side to the return lead, 1.5 kW at 24–26 V — the pattern Bourns SMCJ24CA (REV.
     09/20: 38.9 V at 38.6 A over 10/1000 µs; ~10 kW over 10 µs by its pulse curve; ~2–3 nF, read
     off its graph); **then 4.7 Ω to each output:** the TVS's voltage pushes at most ~3 A through
     them in a touch at 230 V and ~4.3 A in the worst move at 500 V, and they cost ~1.5 dB of the
     level at 1 W (the fourth alone 155 mA into 1 Ω for 184 mA; 10 Ω each would
     leave 134 mA) — pulse-proof SMD resistors, not wire-wound: ~0.1–0.2 W each in use,
     ~90 W over ~0.1 ms (~7 mJ) in the worst move; the pattern TT Electronics PWC2512-4R7JI,
     thick film, 6.5 × 3.2 mm, 1.5 W at 70 °C with 100 mm² of copper at each end (PWC series,
     07.26: a single pulse of ~200 W up to 1 ms, by its graph); then Schottky diodes from each
     output to the supply and to 0 V, beside the amplifier's own limit of 1.6–2.0 A
     (SGM8434-2Q REV. A): the pattern Taiwan Semiconductor SS56ALH, 5 A, 60 V, thin SMA
     (SS54ALH series, B2103: typically 0.49 V at 2.5 A and 0.59 V at 5 A, at most 0.70 V;
     110 A for a half sine; 245 pF at 4 V). No larger a diode: two on an output are ~0.5 nF,
     where the amplifier keeps ~50° of phase margin at a gain of 1, for ~45° at 1 nF and ~30°
     at 2 nF (its graph, at ±18 V); and the series' 100 V part drops 0.76 V at 5 A for
     0.59 V. And on the supply at least 47 µF and a TVS, the
     one-way SMCJ24A of the same sheet: the worst move adds at most ~5–8 V on 47 µF, and the TVS
     holds ~31 V at those currents, under the amplifier's 40 V (its absolute maximum ratings). All
     for ~70 A over ~10 µs and ~78 A behind the varistor in a surge.
- **Why two stages:** with the TVS and the diodes on one node the diodes open
  first, at the supply + ~0.5 V, and the whole pulse goes into the supply. With resistors
  between them the TVS takes the pulse, and the diodes only what the resistors let on, a few
  amps. **The resistors before the capacitors stay:** without them a touch charges the
  capacitors from the line's own impedance, hundreds of amps through the fuse. The TVS's
  ~3 nF is ~265 Ω at 200 kHz beside a path of 10–20 Ω: under 1 % of the signal.
- **The leads moved from line to line with Popov running are an ordinary use:** the
  parts take it by themselves, and nothing leans on the measuring. The capacitors are then
  still charged — their bleeders take seconds — and may meet the opposite peak: twice the
  pulse, ~70 A at 500 V and ~3 kW in the TVS for ~10 µs, and four times the fuse's share:
  ~0.013 A²s at 230 V, ~0.039 A²s at 400 V and ~0.060 A²s at 500 V, which is 4 %, 12 % and
  19 % of the fuse's 0.32 A²s; a mean move is a quarter of it. A fuse bears a pulse of 22 %
  of its melting I²t 100 000 times, of 29 % 10 000 times and of 38 % 1 000 times
  (Littelfuse's Fuseology, chart II, by a search's excerpt; that maker's rule, not SIBA's).
  So the 2 × 10 Ω stay. The family's 0.63 A, 0.15 A²s, would stand at 40 % in the worst
  move at 500 V and carry the continuous 0.4 A at 63 %: hence the 1 A.
- **The relays: for now two TE PE014F03 in the place of each,** bistable, one changeover contact
  each: 4000 V rms coil to contact, 1000 V rms across open contacts, 240/400 V AC switching; the
  3 V coil, 41 Ω ± 10 %, set and reset from 2.25 V by a pulse of at least 20 ms (TE/Schrack PE
  bistable, issue 01/2005). The two coils stand in parallel on one TI DRV8210 (SLVSFY8B: 1.76 A
  peak), ~0.15–0.17 A from the logic's 3.3 V while a pulse lasts. Their insulation is basic and
  rated for a 400 V system at pollution degree 2 (IEC 60664-1), short of the 500 V lines: a better
  relay is to be found (*Open*). **The leads first, then relay 1,** closing near the zero crossing
  by learning its own operate time; opened before Popov sleeps and when the cell falls to a
  threshold still able to fire it; held closed by hand if asked.
- **The line watched all the time:** the voltmeter reads before the relays; a comparator in the
  H723 marks ~420 V peak (~300 V rms) within a microsecond. Above it the low band — the warmest
  on a live line (*Heat*, above) — is switched off, or runs on: the bench settles which. A line
  turning live during a measurement is ordinary work; the coupling is never bypassed.
- **The measuring:**
  - **the voltage: TI AMC3330** (SBASA34B: ±1 V, a reinforced barrier with its own isolated supply
    inside, 300–375 kHz, gain error ±0.2 %) at the foot (~11.8 kΩ) of a string of 10 MΩ from the
    signal lead, against the return lead: DC and AC to 600 V;
  - **the current: TI AMC3301** (SBAS917C: ±250 mV, its own isolated supply, 290–334 kHz) on the
    0.1 Ω shunt: ~0.6 A peak is 60 mV; a 35 A surge 3.5 V, within its −6 V…+3.8 V inputs, with
    10 Ω in each input and a Schottky pair besides;
  - both into the H723's two ADCs sampling at once, for the phase; the supply, the bridge's outputs
    and two NTCs on its own converter; the two AMCs ~$10 (LCSC).
  - From them: the line's impedance and phase in each band, the current in mA, the 50 Hz, a short,
    a fuse gone (a voltage there, relay 1 closed, no current).
- **The isolation, the barrier at the head's edge:** reinforced for 500 V rms working (the head
  floats at the line's potential, on a 500 V system up to the full 500 V to earth), CAT III; the
  Báze, its USB and a charger stay at a safe extra-low voltage; the case insulates the floating
  head from the hand. On the board, about 10 mm of creepage across FR4 (CTI 175) for 500 V
  reinforced (IEC 60664-1, not yet checked), with a slot under the parts that span the barrier.
  - **The UART, the reset and BOOT:** TI ISO7741DWR (SLLSEP4K; the wide SOIC-16; LCSC C571196):
    three channels to the head and one back, 2.25–5.5 V a side; reinforced, 1500 V rms working,
    creepage and clearance over 8 mm, overvoltage categories I–IV on mains up to 600 V rms (5.6),
    certified by VDE and to EN 61010-1 (5.7; its working voltage by EN 61010-1 this revision does
    not give: to read in the certificate). BOOT0 has 10 kΩ to ground on the head. The Báze restarts
    the head and loads it as any unit; with the Báze in reset the head is held in reset too. The
    port's strobe is not used.
  - **The logic's 3.3 V:** TI SN6505B (SLLSEP9I: 2.25–5.5 V in, 1 A at 5 V, 420 kHz with spread
    spectrum) from the port's 3.3 V; a 1:1.3 push-pull transformer tested at 5000 V rms
    (Würth 750313638 or Bourns HCT-SM-1.3-8-2, from TI's table, SN6501 SLLSEA0I, table 8-3; whether
    they are reinforced for 500 V rms is still to read); an LDO.
  - **The amplifier's 5–23 V: TI LM51571** (SNVSBK7A: 2.9–45 V in, an internal 50 V switch, its
    current limit 4.33–5.67 A, 100 kHz–2.2 MHz, spread spectrum) straight from the cell's rail,
    which the port brings through a fuse on the Báze (`../baze/HARDWARE.md`, *The small ports*), at
    a fixed ~400 kHz. **Its BIAS from the port's 3.3 V,** so that it runs from a rail down to 1.5 V
    (7.3): of the cell's last 3.0 V ~2.8 V reach it at 2 W (`../baze/calc/power.out`). Its
    transformer ~1:2.5, two windings, reinforced for 500 V rms, wound to a published recipe (the
    secondary in triple-insulated wire, its rating to read); the LT8302's Würth 750313445
    (1:2, 9 µH) the pattern: duty 0.76 for 23 V at 3.0 V.
  - **Regulated on the head's side, through an optocoupler** (TI SNVAA44, figure 4-2): the
    LM51571's FB to ground, the optocoupler's transistor pulling its COMP down; on the head a
    TI TLV431 (a 1.24 V reference) with a divider from the supply drives the optocoupler's LED, and
    a secondary soft start (SNVAA44, 4.4.2) keeps the start from overshooting. **The optocoupler:
    TI ISOM8110DFSR**, an opto-emulator: a diode in, a transistor out, the same circuit (SLLSFS9G,
    4, 6.4, 6.5; its application section shows this flyback feedback with a TL431). SO-4 DFS,
    10 × 3.6 mm; creepage and clearance > 8 mm, CTI > 400 (material group II); VIORM 1061 V peak,
    VIOWM 750 V rms; overvoltage categories I–IV on mains up to 500 V rms; reinforced per
    VDE 0884-17 (its certificate pending) and per IEC 61010-1 (CSA); CTR 100–155 % at 5 mA, flat
    with temperature, no ageing; −55 to +125 °C. Weighed: Vishay SFH610A-1X018T (83666: SMD-4 at
    400 mil, 8 mm, but CTI 175, so reinforced only to 400 V rms), TCLT1000 series (83515,
    Rev. 3.0: 8 mm, its sheet not saying reinforced) and VO617A (83430: DIP-4 only at 8 mm).
  - **Its setting by the H723:** its second DAC channel (the tones need one, the bridge's other
    half inverting) into the TLV431's reference node through ~2.1 kΩ. With the DAC off — at every
    start, in reset, after the watchdog — the divider alone gives 5 V; 1.24 V from the DAC gives
    5 V too and 0 V gives the ceiling, 23 V, set by the resistors; ~12 mV a step. The H723 measures
    the supply and the loop holds it; the Báze only switches the flyback on and off — by the rail's
    fuse, off while the Báze resets and latched off when the converter fails, the LM51571's
    UVLO/SYNC/EN by a divider from the rail, under its BIAS (7.1), so the 3.3 V goes on first and
    off last; a TVS on the supply the last guard.
  - **Their noise:** both at fixed frequencies above the bands, filtered on their rails; the flyback
    kept switching by a small standing load.
- **Radiodetection** keeps its direct leads for dead lines only and sells live-line connectors
  apart (the Live Cable Connector, CAT III/IV 500 V; the Live Plug Connector for a socket, 250 V);
  Popov's one coupling serves both.
- **Weighed and left for the output:** a signal transformer (the coupling's reactive power stays
  with the amplifier); a floating half bridge on ± supplies; the coupling bypassed on dead lines (a
  dead line often turns live); larger capacitors (the 50 Hz); TI's TBU (10.7–12.2 Ω, the same
  loss); an active limiter of SiC MOSFETs; a damped choke; a choke switched by photoMOS; a 38 mH
  choke (not sold at the current); UCC12050 (5 V in); NSI1300 (no supply of its own on the shunt's
  side); a PWM setting across the barrier; the regulation from a third winding with a Microchip
  MCP4018 set by the Báze over I²C (rougher, and the loop through the UART); budgets of 4 and 8 W
  in SOIC.
- **To the bench:** the SGM8434-2Q's intermodulation (middle with high) against the slots; the
  flyback's noise and its transformer; the relays' operate time; the creepage and clearance for
  500 V CAT III; the heat, and with it whether the low band runs above ~300 V rms; the 10 Ω and
  what follows them against 70 A pulses, the leads moved from line to line a few hundred
  times; the TVS, the diodes and the AMC3301's inputs in a surge; relay 2's changes on a live
  line with the choke across the amplifier and without it; the Murata choke's inductance
  against its current, and with it the low band's resonance on 400–500 V.

## Open

- **The low band above ~300 V rms:** switched off there for the heat, or run on — the bench.
- **A relay for lines of 500 V rms,** with two changeover contacts, or two with one each:
  Panasonic's DS2E-SL2 looked at so far (ASCTB17E: 1000 V rms across open contacts, ~20 × 10 mm).
  With it, the logic's 3.3 V giving the coils' pulse beside the H723, or a capacitor behind it, and
  the room on the board.
- **Iskra's two heads, not drawn:** Popov on port A; Předseda's head on port C, on the cell's rail,
  its own H723 driving the two ESP32-C5 (`../baze/HARDWARE.md`, *The small ports*).
- **The sub-GHz radio's module:** a RAK3172-T on the Báze's port D (`../baze/HARDWARE.md`, *The
  radio*); that its frame is a plain LoRa frame, to try on the bench.
- **How the varistor's third lead is read:** proposed, a resistor chain and an AC
  optocoupler from that lead to the other line lead, as the sheet's application examples
  have it (lit while the thermal element holds; the lead bears 100 mA), the H723 holding it
  against the voltmeter: a voltage on the line and nothing from the lead says that the
  varistor has parted.
- **Still to read:** the SN6505B's transformers and the flyback's wire for 500 V reinforced, the
  board's creepage.
