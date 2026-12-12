<div align="center">

# Jezevec: the principle

**The blocks and what passes between them.**

↑ [Jezevec](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## The tool

**Jezevec is the Báze and its head,** held and swept like a metal detector: a long rod, the Báze
on top, **Tlapa**, the ring, at the rod's end, away from the display and from anything metal. The
head is the Báze's front cover with the rod's mount, screwed on and changed seldom. **The rod and
its ring click on by a bayonet,** their cable plugged at the side, the rod folding: the ring is
changed to the need — about 20 cm the usual, larger for larger objects deeper. The Báze gives what
every head has — the display, the buttons, the sound, the cell, the store, the radio to a phone
and headphones, and **Gradusnik**, the camera and the thermal camera, which look down beside the
rod.

## The blocks

| block | where | what it does |
|---|---|---|
| **Tlapa** | the rod's end; a ring on three spokes, nothing metal; its underside, a cover that takes the scuffs, is the head's Valenki | carries the sending and the listening winding, laid so that the listening one hears almost nothing of the sending one (the null) |
| **the sender** | the ring's board | makes the sum of the tones, all at once, in step with the converter; off in the listening mode |
| **the power stage** | the ring's board | drives the sending winding by voltage, linear and flat across the band |
| **the listening front** | the ring's board, its winding's two wires twisted to it | brings what the listening winding hears — the leak through the null and the metal's answer, or with the sender off the fields around from 50 Hz — to the converter's range, with little noise of its own |
| **the converter** | the ring's board | samples the front, its clock the sender's, so every tone falls whole into each frame |
| **the ring's processor** | the ring's board | sets the tones, reads the converter, takes each tone's in-phase and quadrature part, takes the null's leak and the ground's answer out, tells how much metal and of what kind, sends the results |
| **the ring's board** | on the rod above Tlapa, its copper kept far enough from the windings that it does not spoil the null | the sender, the power stage, the front, the converter and the processor; **one board a ring:** each ring is its own unit, its size, windings and calibration in its processor's flash |
| **the link** | along the rod, through the side plug, to the Báze's port | power in; the commands and the results on a full-duplex RS-485, a pair each way — nothing else; the ring reset by switching its power |
| **a pulse stage** | later, beside the power stage, the same Tlapa | a second mode, pulses, for depth in wet ground; not in the first build |

## What passes between them

- **The sender → the power stage:** the tones' sum as one voltage.
- **The power stage → the sending winding:** the drive, a few volts, up to some hundreds of
  milliamperes at the lowest tone.
- **The listening winding → the front:** its own voltage on a twisted pair — the leak through the
  null and, far under it, the metal's answer.
- **The front → the converter:** one differential signal.
- **The converter → the processor:** the samples, frames of a whole number of every tone's cycles.
  The full band stays in the ring.
- **The processor → the Báze:** on the serial line, tens of times a second while it is swept: each
  tone's answer, how much metal, iron or not, its kind from how the answer turns across the tones,
  and the depth roughly. When the user saves, a snippet of the converter's samples, held in the
  ring's memory and sent after, goes with the reading as its raw signal.
- **The Báze → the processor:** the mode, the tones and their levels, start and stop, the ground
  balance, a new firmware. **When a ring is plugged** the Báze reads its data — its size, its
  windings, its calibration — and loads what that ring wants.

## How a reading comes to be

1. **The null:** with the ring held up in the air, away from metal, the processor learns what the
   listening winding hears of the sending one at each tone, and takes it out from then on.
2. **The ground balance:** the user pumps the ring up and down over a clean patch; the processor
   learns the ground's answer at each tone — its phase — and takes it out, as the detectors on
   sale balance (Garrett AT Pro's and Teknetics G2's manuals: pumped over clean ground until the
   ground's phase settles).
3. **The sweep:** every tone at once; each frame gives each tone's in-phase and quadrature part.
   What stays when the null and the ground are out is metal.
4. **What it is:** the answer's size says how much metal and how near; its phase at the low tones
   iron or not; how it turns across the octaves the object's time constant — its kind and, roughly,
   its size.
5. **The Báze** shows the reading — a bar, iron or not, the kind, the depth roughly — and sounds as
   the ring passes over metal, the pitch by its kind.

**Listening.** The sender off; the listening winding hears the fields around from 50 Hz — the
mains, a tracer, other signals in the band; the processor finds the lines in the spectrum and the
Báze shows them, a bar and a sound as the ring passes over a cable.

## Power and sleep

The ring lives on the Báze's supply over the link; its power stage takes the most, and only while
it sends. It sleeps when the Báze does; the Báze resets it by switching its power.

## Open

- **Concentric or DD:** the sending winding outside and the listening one inside, or two D's
  overlapping — by a calculation at the principle.
- The windings' turns, their inductance and resistance, the drive's level — the principle, by
  `calc/jezevec.py`; the depth for each ring's size there too.
- How far the ring's board keeps from the windings, and how the null is held against heat and
  flexing — the principle.
- **The reference:** the sender's own clock alone, or the sending winding's current measured as
  well — how the professional multi-frequency detectors do it, to be found out before the
  principle.
- The size of the raw snippet and how fast it goes over the RS-485 — the principle.
- **Listening:** whether the sending winding listens too, and how the front holds 50 Hz beside
  the tones — the principle.
- The Báze's display draws its lines at roughly 37 kHz, inside the band: measured, and the tones
  kept off its frequencies if it shows.
