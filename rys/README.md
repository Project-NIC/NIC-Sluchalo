<div align="center">

# Rys

**What is in a wall, seen by the shadow Wi-Fi casts through it — with Iskra, its sender.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

A hand-held head with eleven Wi-Fi receivers turns on a rod held to one face of the wall; **Iskra**,
a small box on the other side, sends. A cable, a pipe or a steel stud between them dims the field,
and the head maps where. Every setting and all the raw data stay open to whoever uses it. The head
plugs into the Báze ([`../baze/`](../baze/README.md)).

<p align="center"><img src="../pictures/rys.jpg" width="300" alt="Rys"/> <img src="../pictures/iskra.jpg" width="300" alt="Iskra"/></p>

## What it does

It shows what lies in a wall before the wall is drilled, chased or broken into. A hand-held head is
pressed to one face of the wall and turned once round the rod it stands on. From the other face the
wall is lit by Wi-Fi — a small box of ours in the next room, or the network the building already
has. What is in the wall casts a shadow, and the tool draws the shadows as **a picture of the wall
on its own display**, the way an X-ray shows a piece of material or a thermal camera a facade.

## The picture, not a verdict

The tool does not decide what a thing is. It shows the wall as a surface with its own grain — the
joints, the stones, the noise — and in it the shapes that do not belong to the grain: a stripe
where a conduit runs, something darker inside it where the copper is. A person reads the shapes,
as with a thermal camera, where nobody needs the temperatures: noise never draws the same
rectangle over every window, and it never draws a straight stripe from a socket to the ceiling.

So the contrast and the thresholds are in the user's hands, and beside the tool goes a book of
examples — pictures of known walls with what was in them — from which reading it is learnt.

## For whom

The electrician and the tradesman at a renovation with no drawings, who need to know where the
cables and the pipes run. The small company that will not buy a ground radar. And anyone who minds
the closed firmware of the scanners on sale: here every setting and all the raw data stay open.

## What it looks for

Cables, metal pipes, steel profiles, bundles of data cables, the rebar in concrete — and whatever
else dims the field enough to show, such as a thick-walled conduit. Nothing is promised about what
does not show.

## What it is not

- Not a one-sided radar: it needs the other face of the wall. A radar may follow later.
- Not every finder in one. The scanners on sale pair a radar with an inductive sensor and a
  mains sensor, and thermal cameras show which cable has carried a load; Sluchalo is one
  experiment — the shadow Wi-Fi casts through a wall.
- Not an app on a phone.

## How we know it works

1. On a wall whose contents are known, the picture shows the cable as a shape where the cable is —
   at every turn, the same.
2. Where there is nothing, the picture shows only the wall's grain.
3. This holds on drywall and on plastered brick.
4. A person who did not build the tool reads the picture after the book of examples.

Before Rys is built, cheap trials with two boards decide. If the radio does not pass, Rys stops and
the results are published.

## Its parts

| part | what it is |
|---|---|
| <img src="../pictures/iskra.jpg" width="90"/><br/>**Iskra** | the sender behind the wall: Předseda's head on a Báze of its own, its two crossed antennas taking turns, upright and level |
| <img src="../pictures/rys.jpg" width="90"/><br/>**Rys** | the tool held to the wall — Valenki and Kolchoz |
| <img src="../pictures/valenki.jpg" width="90"/><br/>**Valenki** | the undercarriage — **Nožka**, a rod with a rubber foot pressed to the wall, and a grip; it holds the head off the wall and square to it |
| <img src="../pictures/kolchoz.jpg" width="90"/><br/>**Kolchoz** | the head and the Báze behind it — everything that turns on the rod |
| <img src="../pictures/levsa.jpg" width="90"/><br/>**Levša** | the construction, all of metal and plastic that holds the units |
| <img src="../pictures/brigada.jpg" width="90"/><br/>**Brigáda** | nine receivers in a staggered row, the **Mužíci**, each with its antenna, its **Kosa** |
| <img src="../pictures/predseda.jpg" width="90"/><br/>**Předseda** | the crossed pair at the row's end — the work of two Mužíci — with **Serp** and **Molot** in its hands, the only senders in Rys, for **Samokritika** |
| <img src="../pictures/kuranty.jpg" width="90"/><br/>**Kuranty** | the time base — one edge on a line shared by all receivers |
| <img src="../pictures/razvedcik.jpg" width="90"/><br/>**Razvedčik** | the sensor of the head's angle on the rod |
| <img src="../pictures/gensek.jpg" width="90"/><br/>**Gensek** | one processor over everything — the reports, the angle, the picture, the display, the sound — the Báze's FET3576J-C (the Rockchip RK3576J) |
| <img src="../pictures/pravda.jpg" width="90"/><br/>**Pravda** | the display and the buttons |
| <img src="../pictures/matjugalnik.jpg" width="90"/><br/>**Matjugalnik** | the sound, the Báze's beeper and Bluetooth headphones — what the picture shows, by ear, in a tone and a loudness the user sets |
| <img src="../pictures/kadrovak.jpg" width="90"/><br/>**Kádrovák** | the store of every picture with its raw data; **Samizdat** takes them out to a computer |
| <img src="../pictures/pajok.jpg" width="90"/><br/>**Pajok** | the power — the Báze's one Li-pol cell, 37 Wh |
| <img src="../pictures/karantena.jpg" width="90"/><br/>**Karanténa** | the watch over every unit, its **Felčar** the checks; on a fault the tool stops |

## The head

| | |
|---|---|
| size | the antennas' block, about 15 × 9 cm, behind the Báze's front mask |
| the row | **Brigáda**: nine bought dual-band antennas (2.4 and 5 GHz) lying across the row, in two lines half a pitch apart |
| its end | **Předseda**: two of the same antennas, crossed |
| the rod | **Nožka**, between Předseda and the Mužíci; one turn covers a disc about 26 cm across |
| the turn | a motor in the tool, on a gear fixed on Nožka: one turn in 2–8 s; with the motor off the hand turns it |
| marking | a pencil by notches on the head's rim, once it has stopped |
| the receivers | eleven ready-made ESP32-C5 modules, each on its own crystal, each joined to its antenna by a short cable |
| the head's processor | an STM32H723: it reads the receivers and the angle, gives the receivers their common edge and talks to the Báze |
| Front | the face towards the wall: a metal plate with a thin insulating face, the antennas on it — their ground and the shield behind them |
| Tyl | the head's board, and the Báze behind it: the processor, the power, the display, the sound |
| against the wall | it does not touch: **Valenki** holds it off; felt on the head where it may brush the wall |
| power | the Báze's one Li-pol cell, 37 Wh |

The first concept ([`CONCEPT.md`](CONCEPT.md)) describes the earlier head — nine patches of
our own, one clock for all, on foam, slid over the wall; where it differs from the pages
listed below, they hold ([`WHY.md`](WHY.md)). The row is [`calc/rows.py`](calc/rows.py)'s; an
earlier ring of eight is in [`calc/layout.py`](calc/layout.py).

## How it works

- **Why a shadow, not a radar.** The signal crosses the wall once. There is no echo from the
  near surface and no transmitter leaking into the receiver — the two things that blind a
  one-sided radar.
- **Amplitudes, not phases.** Every receiver measures the channel of the same frame on every
  subcarrier (the CSI), its gain held fixed. Every receiver runs on its own crystal, so only the
  amplitudes are compared: on each frame the receivers against one another, which removes the
  sender and the room; in each receiver the frames of the sender's two crossed antennas against
  each other, which removes the receiver's own gain; and over a whole turn each receiver against
  its own circle. The sender's own wave is the reference that focuses the picture, as in a
  hologram.
- **A turn as the scan.** The head turns once on a rod held to the wall that stands near the row's
  end, so the antennas draw circles of different sizes and together fill a disc about 26 cm across.
  The head does not touch the wall.
- **Samokritika.** Before a turn the crossed pair sends a short frame in each polarization and
  every receiver measures what arrives — against knocks, damp and drift.

## Where to find what

| page | what |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | what it must do, in ranges |
| [`PRINCIPLE.md`](PRINCIPLE.md) | the bodies, the units and what passes between them; the physics of every block, roughly computed, and what is left to measure |
| [`PARTS.md`](PARTS.md) | the parts, each with the requirement it meets |
| [`HARDWARE.md`](HARDWARE.md) | its netlist, still for an earlier core board |
| [`FIRMWARE.md`](FIRMWARE.md) | Rys's and Iskra's programs, still for that board |
| [`WHY.md`](WHY.md) | what was weighed and set aside, and why |
| [`CONCEPT.md`](CONCEPT.md) | the first concept: what it is for, the head, why it should work, the electronics, the sound, the heat, the paths left and why, what is not known, the trials |
| [`calc/`](calc) | the scripts behind every calculated figure, Python 3 with numpy (scipy for four of them, matplotlib for three), and their outputs; `budget.py`, `array.py`, `acoustics.py` and `cpu.py` run at once, the FDTD models take minutes to an hour a case |

## Open

The trial that decides it, and what it must show, is in the [README](../README.md#open); what is
open is in [`STATUS.md`](../STATUS.md).
