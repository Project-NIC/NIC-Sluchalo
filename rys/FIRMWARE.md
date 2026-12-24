<div align="center">

# Rys: firmware

**Rys's and Iskra's programs, described.**

↑ [Rys](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

**This page waits.** It is written for Gensek on the head and ten receivers. Gensek is the Báze's
RK3576, the head has an STM32H723 of its own and eleven receivers, and Iljič has left it
([`WHY.md`](WHY.md)); the programs follow once the head's port is drawn.

Three programs: **Gensek's** (the STM32H7A3), **a receiver's** (the ten ESP32-C5 in Kolchoz, one
program for all) and **Iskra's** (the two ESP32-C5 behind the wall, one program for both). Words
only, no code; what is written here as **a proposal** is new here and not yet settled; what waits
for the trial says so. The record they write is [`RECORD.md`](../RECORD.md).

## The modes

| mode | what the tool does | the receivers |
|---|---|---|
| **Fonar** | a picture: Samokritika, a turn, the picture | on |
| **Iljič** | the mains, held like a tester | off — their rail switched off by Pajok, quieter and longer on the cells |
| **Samizdat** | on a computer's USB: the files out, programs in | off |

Pravda's buttons choose between Fonar and Iljič; Samizdat begins when a computer is plugged in
and nothing is being measured.

## Gensek

### On waking

1. Felčar's first round: every receiver answers on its link and gives its program's version;
   Razvedčik answers; the card is there and has room; the cells are above their floor.
2. A receiver whose program is not Gensek's own copy is given it, through its boot line and its
   link (the boot and reset lines shared, each receiver's link its own).
3. Each receiver is told its channel and **its gain, held fixed** (Espressif's gain control) — so
   that a shadowed frame stays shadowed.
4. Pravda shows *ready*; Matjugalnik a short tone.

### A picture (Fonar)

1. **Stand.** The user presses Valenki to the wall and presses *start*. Gensek opens a file: the
   head, the set's table, the constants (Samokritika's reference).
2. **Samokritika.** Serp sends a short frame, then Molot; every Mužík reports what arrived. Gensek
   sets it against the reference and scales by it; Felčar takes it as a check (a Mužík far off its
   reference is a fault). The reports go to the file like any others.
3. **Iskra woken.** One of Předseda's receivers tells Iskra, by radio through the wall, the channel
   and *start*. **Kuranty** gives its edge; each receiver catches it in its timer, and every report
   from now carries time from that edge. *A proposal:* a second edge at the turn's end, so that each
   receiver's crystal is measured against Gensek's and its drift taken out.
4. **The turn.** For every report that comes in on a link, Gensek:
   - reads Razvedčik's angle once a frame and writes it to the frames stream;
   - writes the report, cut into its parts, to Kádrovák;
   - reduces it to its groups of subcarriers and adds it into the picture's sums (`picture.py`);
   - counts it for Felčar — every receiver, every frame.

   Pravda is dark (it cannot be read while turning). *A proposal:* Matjugalnik ticks with the
   angle, faster as the turn speeds up, and warns when it is faster than the frames bear
   (`PRINCIPLE.md`, *a turn needs few frames*) — so that the user learns the right pace by ear.
5. **The turn's end** — the angle has gone once round from where it began. Gensek tells Iskra
   *stop*; levels the receivers, solves, focuses (`cpu8.py`: under a second); writes the picture to
   the file and closes it (reason 16).
6. **Shown.** Pravda shows the picture with the layer, contrast and thresholds set;
   Matjugalnik tells it by ear in the pitch and rhythm set. The user marks the wall by the rim's
   notches.

**Given up** (reason 17): the angle stands still too long, goes back, or Razvedčik loses its magnet
(the head lifted, Valenki slipped). The file is kept, the picture not drawn.

### Iljič

The receivers off; Iljič's plate, its amplifier and the processor's op-amp on; the gain stepped
until the signal fills half to four-fifths of the ADC (`PARTS.md`); the band the user's to set —
50 Hz for the mains, a tracer's frequency where one is at hand. Gensek takes the level in that
band and shows it: a light, a bar, the display. **Matjugalnik's beeper is silent while Iljič
measures** (on Rys it stands some 10 cm from Iljič's coil, and what its wires' field does there
is not computed), so the two take turns: a slice measured, a slice sounded.
The levels go to a file of their own if the user asks.

### Felčar and Karanténa

Felčar checks, all the time the tool runs: every receiver reports every frame; its gain is the
one set and its noise sane; it agrees with its neighbours; Kuranty's edge was caught by all; the
supplies, the cells, the warmth. **On a fault** Karanténa names it on Pravda, the measuring stops,
the file is closed with the core's reason 5 — the tool never carries on with a unit that has failed.

### Samizdat

*A proposal:* the card shown to the computer as a USB drive while nothing is measured — the files
taken off without any program of ours. Programs in: Gensek's own through its USB bootloader; the
receivers' and Iskra's through Gensek, which keeps one copy of each and gives it on waking.

## A receiver (ten, one program)

Espressif's esp-csi is where it starts. On its link it takes: the channel, the gain to hold, *send*
(Serp's and Molot's frames, for Předseda's two), *start* and *stop* for Iskra (one of Předseda's),
a new program. It gives, for every frame from Iskra, Serp or Molot (others are dropped): the
channel measured as the chip gives it, the time from Kuranty's edge, the frame's counter and sender,
the RSSI, the noise, the gain. The link must carry the half megabit a second a receiver's reports
need (`PRINCIPLE.md`), with room; its speed is set at the pins.

## Iskra (two, one program)

Two ESP32-C5, one upright, one level. **One leads**: it hears Kolchoz's *start*, the channel,
*stop*, and leads the hops (channels 1, 36, 165). *A proposal:* the leader sends, the other sends as
soon as it hears the leader's frame — so they take turns without a wire between them and never
collide. Every frame says which sender it came from and carries a counter. The power capped in
software below 20 dBm EIRP with the antenna's gain counted (`PARTS.md`). It runs from a power bank
and sleeps when no *start* comes.

## The boot log

Gensek and Iskra each keep NIC-SDK's boot log (`BOOTLOG.md` there): a record of 64 B a start, the
last 64 starts kept through power-off; the receivers' starts are written in Gensek's. **Open, until
the heads are settled:** each program's steps, where the log lies in the flash and how it is read
out.

## Waiting for the trial

- What the C5 gives as its CSI — its fields, the subcarriers, the time it stamps — and so the
  report's layout and `RECORD.md`'s cut.
- Whether the C5 holds its gain fixed as Espressif's control promises, and on 5 GHz.
- The frame rate a pair of C5 senders keeps without loss.
