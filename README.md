<div align="center">

<img src="NIC-Sluchalo.jpg" width="300" alt="Sluchalo"/>

★ N.I.C. ★

# NIC-Sluchalo

**English** · [Čeština](README.cs.md) · [Русский](README.ru.md)

**What is in a wall, seen by the shadow Wi-Fi casts through it** — a hand-held head with ten Wi-Fi
receivers turns on a rod held to one face of the wall; a small box on the other side sends. A
cable, a pipe or a steel stud between them dims the field, and the head maps where. Every setting
and all the raw data stay open to whoever uses it.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.5 — concept](https://img.shields.io/badge/version-0.5%20concept-blue.svg)

</div>

> ⚠️ **Concept 0.5:** nothing built, nothing measured. Every figure is marked by where it comes
> from: a datasheet, published work, our own calculation, or not known. The calculations are
> models — 2D and 3D FDTD and simpler physics — not measurements.

## What it is

Sluchalo is a family of tools on one base — **the Báze** ([`baze/`](baze/README.md)): Forlinx's
FET3576-C processor module (the Rockchip RK3576), one Li-pol cell, a 7" display, a camera, a thermal
camera, a laser rangefinder, the air's temperature and humidity, eight buttons under a foil, a
Bluetooth and Wi-Fi module — and the port for **heads**; a tool is the Báze and its head behind its
front mask:

- **Rys**, with **Iskra** behind the wall — listens to the shadow Wi-Fi casts through
  it, and sees what is inside: the rest of this page.
- **Netopýr** — an acoustic camera: a head of 64 microphones on a propeller 18 cm across,
  **Ucho**, their raw bits sent to the Báze, that shows where a gas under pressure escapes, a
  bearing wears, a discharge crackles; and **Datel**, its knock — which patch of a surface rings
  hollow. Both in [`netopyr/`](netopyr/README.md).
- **Ariadné** — three finders in one head, held like a cable locator, its end **Klubok** at the
  foot of a rod: the thread, a cable followed by the signal on it, the mains or any tracer already
  plugged in; a joint or a cable sparking; and heat by **Gradusnik**, the Báze's camera and thermal
  camera laid over each other. In [`ariadne/`](ariadne/README.md).
- **Jezevec** — metal in the ground, the floor and the wall, iron told from copper, aluminium and
  the rest, by a ring, **Tlapa**, swept at the end of a rod. In [`jezevec/`](jezevec/README.md).

Beside them: **Iljič**, the voltage and the current, a unit for any head
([`iljic/`](iljic/README.md)); **Malčik**, a hand-held Iljič, the one tool on its own
([`malcik/`](malcik/README.md)); **Popov**, Iskra's sender into a wire
([`popov/`](popov/README.md)).

<p align="center"><img src="pictures/rys.jpg" width="300" alt="Rys"/> <a href="netopyr/README.md"><img src="netopyr/netopyr.jpg" width="300" alt="Netopýr"/> <img src="netopyr/datel.jpg" width="300" alt="Datel"/></a> <a href="ariadne/README.md"><img src="ariadne/ariadne.jpg" width="300" alt="Ariadné"/></a></p>

### What it does

It shows what lies in a wall before the wall is drilled, chased or broken into. A hand-held head is
pressed to one face of the wall and turned once round the rod it stands on. From the other face the
wall is lit by Wi-Fi — a small box of ours in the next room, or the network the building already
has. What is in the wall casts a shadow, and the tool draws the shadows as **a picture of the wall
on its own display**, the way an X-ray shows a piece of material or a thermal camera a facade.

### The picture, not a verdict

The tool does not decide what a thing is. It shows the wall as a surface with its own grain — the
joints, the stones, the noise — and in it the shapes that do not belong to the grain: a stripe
where a conduit runs, something darker inside it where the copper is. A person reads the shapes,
as with a thermal camera, where nobody needs the temperatures: noise never draws the same
rectangle over every window, and it never draws a straight stripe from a socket to the ceiling.

So the contrast and the thresholds are in the user's hands, and beside the tool goes a book of
examples — pictures of known walls with what was in them — from which reading it is learnt.

### For whom

The electrician and the tradesman at a renovation with no drawings, who need to know where the
cables and the pipes run. The small company that will not buy a ground radar. And anyone who minds
the closed firmware of the scanners on sale: here every setting and all the raw data stay open.

### What it looks for

Cables, metal pipes, steel profiles, bundles of data cables, the rebar in concrete — and whatever
else dims the field enough to show, such as a thick-walled conduit. Nothing is promised about what
does not show.

### What it is not

- Not a one-sided radar: it needs the other face of the wall. A radar may follow later.
- Not every finder in one. The scanners on sale pair a radar with an inductive sensor and a
  mains sensor, and thermal cameras show which cable has carried a load; Sluchalo is one
  experiment — the shadow Wi-Fi casts through a wall.
- Not an app on a phone.

### How we know it works

1. On a wall whose contents are known, the picture shows the cable as a shape where the cable is —
   at every turn, the same.
2. Where there is nothing, the picture shows only the wall's grain.
3. This holds on drywall and on plastered brick.
4. A person who did not build the tool reads the picture after the book of examples.

Before anything is built, cheap trials with two boards decide. If the radio does not pass, the
project stops and the results are published.

## The parts

| part | what it is |
|---|---|
| <img src="pictures/iskra.jpg" width="90"/><br/>**Iskra** | the sender behind the wall, a ready-made board with two crossed antennas taking turns, upright and level |
| <img src="pictures/rys.jpg" width="90"/><br/>**Rys** | the tool held to the wall — Valenki and Kolchoz |
| <img src="pictures/valenki.jpg" width="90"/><br/>**Valenki** | the undercarriage — a rubber foot pressed to the wall, a rod and a grip; it holds the head off the wall and square to it |
| <img src="pictures/kolchoz.jpg" width="90"/><br/>**Kolchoz** | the head — everything that turns on the rod |
| <img src="pictures/levsa.jpg" width="90"/><br/>**Levša** | the construction, all of metal and plastic that holds the units |
| <img src="pictures/brigada.jpg" width="90"/><br/>**Brigáda** | the ring of eight receivers, the **Mužíci**, each with its antenna, its **Kosa** |
| <img src="pictures/predseda.jpg" width="90"/><br/>**Předseda** | the pair in the middle, at right angles — the work of two Mužíci — with **Serp** and **Molot** in its hands, the only senders in Rys, for **Samokritika** |
| <img src="pictures/kuranty.jpg" width="90"/><br/>**Kuranty** | the time base — one edge on a line shared by all receivers |
| <img src="pictures/razvedcik.jpg" width="90"/><br/>**Razvedčik** | the sensor of the head's angle on the rod |
| <img src="pictures/gensek.jpg" width="90"/><br/>**Gensek** | one processor over everything — the reports, the angle, the picture, the display, the sound — the Báze's FET3576-C (the Rockchip RK3576) |
| <img src="pictures/pravda.jpg" width="90"/><br/>**Pravda** | the display and the buttons |
| <img src="pictures/matjugalnik.jpg" width="90"/><br/>**Matjugalnik** | the sound — what the picture shows, by ear, in a tone and a loudness the user sets |
| <img src="pictures/kadrovak.jpg" width="90"/><br/>**Kádrovák** | the store of every picture with its raw data; **Samizdat** takes them out to a computer |
| <img src="pictures/pajok.jpg" width="90"/><br/>**Pajok** | the power — the Báze's one Li-pol cell, ~30 Wh |
| <img src="pictures/karantena.jpg" width="90"/><br/>**Karanténa** | the watch over every unit, its **Felčar** the checks; on a fault the tool stops |

### The head

| | |
|---|---|
| size | about 18 cm across |
| the ring | **Brigáda**: eight bought dual-band antennas (2.4 and 5 GHz), each turned radially |
| the middle | **Předseda**: two of the same antennas at right angles, round the middle |
| the rod | between the middle and the ring; one turn covers a disc about 23 cm across |
| marking | a pencil by notches on the head's rim, once it has stopped |
| the receivers | ten ready-made ESP32-C5 modules, each on its own crystal, each joined to its antenna by a short cable |
| Front | the face towards the wall: a metal disc with a thin insulating face, the antennas on it — their ground and the shield behind them |
| Tyl | the Báze behind it: the processor, the power, the display, the sound |
| against the wall | it does not touch: **Valenki** holds it off; felt on the head where it may brush the wall |
| power | the Báze's one Li-pol cell, ~30 Wh |

The first concept ([`CONCEPT.md`](CONCEPT.md)) describes the earlier head — nine patches of
our own, one clock for all, on foam, slid over the wall; where it differs from the pages
listed below, they hold ([`WHY.md`](WHY.md)). The head's layout is redrawn for the bought antennas;
[`calc/ring8.py`](calc/ring8.py) has it for the earlier patches.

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
- **A turn as the scan.** The head turns once on a rod held to the wall, off its own centre, so
  each of the eight antennas of the ring draws its own circle and together they fill a disc
  about 23 cm across. The head does not touch the wall.
- **Samokritika.** Before a turn the middle pair sends a short frame in each polarization and
  every receiver measures what arrives — against knocks, damp and drift.

## Where to find what

The pages are in English.

| page | what |
|---|---|
| [`STATUS.md`](STATUS.md) | what is closed, what is open, what only the trials can tell |
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | what it must do, in ranges |
| [`HARDWARE.md`](HARDWARE.md) | Rys's netlist |
| [`FIRMWARE.md`](FIRMWARE.md) | Rys's and Iskra's programs |
| [`RECORD.md`](RECORD.md) | Sluchalo's profile in MUF, the format of NIC-SDK |
| [`PRINCIPLE.md`](PRINCIPLE.md) | the bodies, the units and what passes between them; the physics of every block, roughly computed, and what is left to measure |
| [`calc/`](calc) | the scripts behind every calculated figure, Python 3 with numpy (scipy for two of them), and their outputs; `budget.py`, `array.py`, `acoustics.py` and `cpu.py` run at once, the FDTD models take minutes to an hour a case |
| [`PARTS.md`](PARTS.md) | the parts, each with the requirement it meets |
| [`NAMES.md`](NAMES.md) | the names |
| [`WHY.md`](WHY.md) | what was weighed and set aside, and why; each part has its own |
| [`CONCEPT.md`](CONCEPT.md) | the first concept: what it is for, the head, why it should work, the electronics, the sound, the heat, the paths left and why, what is not known, the trials |
| [`baze/`](baze/README.md) | the Báze, the main board every tool plugs into: its netlist, the heads' port, every clock (`KURANTY.md`), the menu and the settings (`SETTINGS.md`), what was set aside, its scripts |
| [`netopyr/`](netopyr/README.md) | Netopýr, the acoustic camera's head, and Datel, its knock: what it does, its netlist, the propeller Ucho, what was set aside, its scripts |
| [`ariadne/`](ariadne/README.md) | Ariadné, the thread, sparking and heat in one head: what it does, its requirements, how it works, its parts, what was set aside, its script |
| [`jezevec/`](jezevec/README.md) | Jezevec, metal in the ground, the floor and the wall: what it does, its requirements, how it works, what was set aside, its script |
| [`iljic/`](iljic/README.md) | Iljič, the voltage and the current, a unit for any head |
| [`malcik/`](malcik/README.md) | Malčik, a hand-held Iljič, the one tool on its own |
| [`popov/`](popov/README.md) | Popov, Iskra's sender into a wire |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | how a change comes in |

## Open

What is closed, what is open and what only the trials can tell is in [`STATUS.md`](STATUS.md).

**The trial that decides it:** two ready-made ESP32-C5 boards, one sending behind the wall and one
listening in front, the gain fixed and the CSI logged by a laptop; a cable and a conduit behind
drywall and in a grooved brick wall, both bands, both polarizations; then the listening antenna on
metal, as on the head, and turned by hand about a rod, as the head turns. It passes when the cable
shows a repeatable dip of at least 2 dB at its place, above the wall's own pattern, and in the turn
crosses the antenna's circle at the right angles every time. If it does not pass, the project
stops. (The trials at the end of [`CONCEPT.md`](CONCEPT.md) are the earlier ones.)

The design is settled on paper — the physics of every block roughly computed, the parts bought
and ready-made where there is a choice; what is left is to build the trials and measure. Our
questions are out — to Espressif, to the authors of ESPARGOS, to the forums — and the trials are
built as soon as we can. Nobody has yet seen a cable's shadow through a real wall this way:
questions and corrections are why it is published.

The software under the MIT licence, see [LICENSE](LICENSE); the hardware design, the pages and the
pictures, under the CERN-OHL-P v2, see [LICENSE-HW](LICENSE-HW).

## Acknowledgements

To the AI assistant Claude (Anthropic), for its great help with this project.

Vive la résistance ! ✊
