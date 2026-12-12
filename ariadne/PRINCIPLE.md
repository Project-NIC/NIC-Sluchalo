<div align="center">

# Ariadné: the principle

**The blocks, what passes between them, and the physics of each, roughly computed.**

↑ [Ariadné](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## The tool

**Ariadné is the Báze and its head,** held like a cable locator: a rod with the Báze on top and
**Klubok**, two plates, near its foot. The head is the Báze's front cover with all it carries,
screwed on; it is changed seldom. The Báze gives what every head has — the display, the buttons, the
sound, the cell, the store, the radio to a phone and headphones, and **Gradusnik**, the camera and
the thermal camera, which look down beside the rod.

## The blocks

| block | where | what it does |
|---|---|---|
| **the lower Talíř** | at the rod's foot; its face is what touches the surface (the head's Valenki) | carries three rods at right angles — x and y level, z upright |
| **the upper Talíř** | 20–30 cm up the rod | carries the fourth rod, level and parallel to the lower x |
| **a front for each rod** | beside its rod | brings the rod's signal to the converter's range at a gain fixed once; no gain switched |
| **the rods' converter** | the head's board | the four rods sampled at one instant, wide enough to hold the mains and a faint tracer at once, fast enough for 130 kHz |
| **the head's processor** | the head's board | reads the rods' converter, finds the frequencies, computes the field and the cable, sends the results |
| **the head's board** | midway on the rod between the Talíře, its copper kept away from the rods | the converter and the processor; each rod's two wires twisted to it |
| **the link** | along the rod to the Báze | power in; the commands and the results on a serial line; the reset — nothing else |

## What passes between them

- **A rod → its front:** the rod's own voltage, microvolts to millivolts, on a twisted pair.
- **A front → the converter:** one differential signal per rod.
- **The converter → the processor:** the four rods' samples, all taken at the same instant, on a
  serial data link, with the lines that set the converter up. The full band stays in the head.
- **The processor → the Báze:** on the serial line, some 10–20 times a second, the results of the
  mode in use: for each frequency followed, the field at the foot in three axes and the level field
  above, the cable's place, heading, depth and strength. When the user saves, a
  snippet of the four rods' full band, ~50 ms at 24 bit, held in the head's RAM and sent after
  in under a second, goes with the reading as its raw signal. The full band, ~49 Mbit/s, stays
  in the head; the results are ~16 kbit/s on one of the port's UARTs, at up to 4 Mbit/s
  (`calc/ariadne.out`). The port's 16-line bus is not used.
- **The Báze → the processor:** the mode, the frequencies to follow, the tool's tilt from the Báze's
  motion sensor, start and stop, a new firmware.

## How a reading comes to be

**The thread.**
1. The head listens on the four rods; the processor finds the lines in the spectrum
   — the mains and its harmonics, the tracers' frequencies, Iskra's sender when there is one — and
   lists them. The user follows one, or all, each in its own colour.
2. For each frequency, filtered narrow: the lower three rods give the field at the foot as a
   vector, its signs kept against the strongest; the upper rod the level field higher up.
3. From them: **the place** — over the cable the upright field goes through zero and the level one
   peaks; **the heading** — the level field's direction, square to the cable; **the depth** — from
   the lower and the upper level fields and the plates' spacing, from one place; **the strength**
   — the current's size, which tells the cable carrying the signal from those it only couples
   into.
4. The Báze shows an arrow to the cable, its line, the depth, and sounds as the cable is crossed.

**Sparking.** The converter at its full rate, the same four rods: the bursts of a joint or a
cable sparking caught by a trigger and held as snippets, the Báze sorting them; a mode of the
firmware ([`WHY.md`](WHY.md)). What it finds, the trials show.

**Heat.** Gradusnik's pictures on the Báze; the head's rods sleep.

## Power and sleep

The head lives on the Báze's supply over the link and sleeps when the Báze does; in heat its
converters sleep too.

*Per block, the physics and a rough calculation. Every figure below comes from
[`calc/ariadne.py`](calc/ariadne.py), its output in [`calc/ariadne.out`](calc/ariadne.out); what it
assumes is written at its head. Rough: the trials give the real values.*

## A cable's field

- **A tracer's signal** goes out on one conductor and comes back far away, through the earth or
  another cable: **one current**, its field falling as 1/r. Depth and place are read from it.
- **The mains** go and come back in the same cable, a few millimetres apart: **a pair**, whose
  fields nearly cancel; what is left falls as 1/r², weak and fast. A cable with no load carries no
  current at all, and is not Ariadné's to find.

## The rods

A ferrite rod 8 × 60 mm has an own permeability of ~32 (its shape, not its material, sets it).
Wound with 150 turns it gives ~1.5 nV per nT per Hz, with 300 turns ~3 nV; its resonance lies at
~1.2 MHz or ~580 kHz, far above the band's 130 kHz.

The rod's voltage grows with frequency: **the strongest case is a high-frequency tracer close by,
the weakest the low frequencies far off.** Computed (1 A at 130 kHz at 2 cm and the mains' 16 A at
1 cm the strongest; 5 mA at 1 m and the mains' 1 A at 30 cm the weakest):

| the rod and its front | the strongest, of full scale | the weak, over the noise in 0.1 s |
|---|---|---|
| 8 × 60 mm, 150 turns, a voltage front ×1 flat | 68 % | 33 kHz 57 dB; 512 Hz 20 dB; the mains 21 dB |
| 8 × 60 mm, 300 turns, a voltage front ×10 to 1 kHz, falling as 1/f above | 8–10 % | 33 kHz 52 dB; 512 Hz 41 dB; the mains 41 dB |
| **10 × 100 mm, 200 turns, into a virtual short, 200 Ω feedback** | **22–73 %** | **33 kHz 59 dB; 512 Hz 47 dB; the mains 48 dB** |

**The rod goes into a virtual short** — the input of a fully differential amplifier held at zero
by its feedback, a transimpedance front. The rod's current is its voltage over R + jωL, and its
voltage grows with the frequency as the field's change does; so above R / 2πL, ~240 Hz here, the
current follows the field itself, flat, with no stage shaped for it, and nothing switched. The
short also damps the coil's own resonance and leaves the cable's capacitance no voltage to load;
one amplifier a rod drives the converter. Its noise ends where any front's does: the rod's voltage
against the amplifier's own.

## The rods' size and place — proposed, settled with the construction

- **The length sets the sensitivity, the diameter hardly:** a turn gets area × own permeability,
  which grows about as the length squared — against 8 × 60 mm, 10 × 100 mm gives ×2.3 and
  10 × 140 mm ×3.8. A level rod over a shallow cable averages the field along its length:
  10 × 100 mm sees 48 % of the middle's over a cable 2 cm down, 79 % at 5 cm, 93 % at 10 cm —
  known, and taken into the depth's sum. 10 × 100 mm proposed.
- **A cross, not an L:** x and y with their middles at one point, one over the other; an L would
  measure them at two points and couple them. z upright in the rod's tube just above: its zero
  lies over the cable at any height. The upper Talíř's rod of the same kind, so that the two level
  rods match by themselves.
- **To the board:** a shielded twisted pair from each rod, its shield earthed at the board alone;
  over each winding an electrostatic shield, split so as not to be a shorted turn, earthed at one
  point — else the winding hears the mains' voltage.

## The converter

The band to 130 kHz asks for 400–512 thousand samples a second on each rod. Its own noise, ~23 nV
per root hertz, is the floor that matters; the narrow filter in software, 0.1 s, takes a reading
out of it, and every tracer is one frequency.

## The depth, from one place

The two level rods, the lower and the upper, measure the same field at two heights s apart; for
one current the depth is **d = s / (R − 1)**, R the ratio of the lower to the upper. If the two
rods differ by 1 %, the depth errs by:

| spacing | at 5 cm | at 30 cm | at 50 cm | at 1 m |
|---|---|---|---|---|
| 20 cm | 1.2 % | 2.5 % | 3.5 % | 6.0 % |
| **25 cm** | 1.2 % | 2.2 % | 3.0 % | 5.0 % |
| 30 cm | 1.2 % | 2.0 % | 2.7 % | 4.3 % |

- **25 cm between the Talíře:** the requirement's 10 % kept to a metre, the rod short. The two
  level rods matched to about 1 % by their calibration windings (below).
- **Depth only for one current,** and Ariadné tells which by herself (below): read on a pair's
  field, the same formula gives 55–88 % too shallow, so a pair gets a place and a heading, no
  depth; a tracer driven against earth gets all three.

## Matching the rods — proposed

A calibration winding of a few turns over each rod's own, the four in series, driven by the
head's converter-out through a resistor at a known current: at every start the head matches its
four channels at the frequencies in use, to about 1 %, as the depth needs; the bench shows whether
1 % holds. A loop in the Báze's box would not do: its field falls about as the distance cubed, the
two level rods would see fields 11 times apart, and a millimetre's shift would move the upper's by
1.5 % (`calc/ariadne.out`).

## Two lengths — the wall and the ground

The same electronics on two rods; only the rods, the front's feedback for them and the spacing,
kept in the head's data sheet, differ. The depth's error if the two level rods differ by 1 %
(`calc/ariadne.out`):

| head | Talíře apart | at 5 cm | at 30 cm | at 1 m | at 2 m | at 3 m |
|---|---|---|---|---|---|---|
| **the wall** | 10 cm | 1.5 % | 4.0 % | 11 % | 21 % | 31 % |
| as drawn | 25 cm | 1.2 % | 2.2 % | 5.0 % | 9.0 % | 13 % |
| **the ground**, a 1 m rod | 75 cm | 1.1 % | 1.4 % | 2.3 % | 3.7 % | 5.0 % |

The ground head takes **10 × 200 mm rods**, 8.7 dB more a turn: a tracer's 5 mA at 3 m stays
~58 dB over the noise in 0.1 s. **The band** is the converter's: at 512 kS/s usable to about
200 kHz; 130 kHz is a ceiling chosen for the senders, not a limit.

## The place

Over the cable the upright field goes through zero. **A tilted tool moves that zero by
d × tan(tilt):** 1° 1.7 % of the depth, 5° 8.7 %, 10° 17.6 %. The requirement's tenth of the depth
asks for the tilt to be known: **the Báze's motion sensor gives it, and the head turns its field
upright by it before it finds the place.** The heading, from the two level rods at the foot, errs
by the rods' squareness, a degree or two, within the requirement's few degrees.

## Told by itself

- **What is in the signal:** the lines in the spectrum — the mains at 50 or 60 Hz, found by
  itself, and its harmonics; the tracers' frequencies; Popov's frames and numbers; other makers'
  codes once read off them — each found by a filter matched to it.
- **One current or a pair, by one sweep across the cable,** with no depth and no place known: the
  three rods at the foot give the field's direction and size, and the size against the field's
  turn from its direction over the cable is cos(turn) for one current, cos²(turn/2) for a pair
  lying any way — at a 60° turn 50 % against 75 % (`calc/ariadne.out`). **The depth is shown only
  where she finds one current;** a pair gets its place and heading, and the reason.
- **The place by the null, not the peak:** over a cable 50 cm down the level field 10 cm aside is
  still 98 % of its peak and 1 m aside 45 %, which is why a peak spreads and asks for the
  sensitivity turned down; the upright field against the level one is x / d, crossing zero over
  the cable and growing to either side whatever the sensitivity. Nothing is turned down.
- **The rods for the depth:** the electric field is screened by damp masonry, earth, steel and
  earthed metal; the magnetic field passes all but steel, so the depth is the rods'. A live cable
  with no current, where the rods are blind, is not Ariadné's.
- **Learning** (the Báze's neural unit) only if the trials show cases these rules miss; it learns
  from the raw snippets stored with the readings.

## The board's copper

Copper's skin depth is 9.3 mm at 50 Hz, 0.36 mm at 33 kHz, 0.18 mm at 130 kHz — thicker than a
board's copper, so the board does not shield; its eddy currents bend the field near it. Midway on
the rod it stands 12.5 cm from each Talíř, two rod lengths; the bench shows whether that is enough.

## What the trials give

The rods' own permeability and capacitance from their sheets; the front's noise; the two level
rods' match after calibration; the display's line rate (~37 kHz, roughly) at the upper Talíř.

## Open

- The rods' length and turns, the fronts' gain, the converter's rate — the principle, by a script.
- The board's place on the rod and how far the rods keep from copper — the principle.
- The depth's accuracy against the requirement's 10 % at a 20–30 cm spacing — the principle.
- The Báze's display draws its lines at roughly 37 kHz, in the band: measured, and its frequencies
  masked if they show.
- The UT25CL's frequency and the form of its code, read off with an oscilloscope.
