<div align="center">

<img src="NIC-Sluchalo.jpg" width="300" alt="Sluchalo"/>

★ N.I.C. ★

# NIC-Sluchalo

**English** · [Čeština](README.cs.md) · [Русский](README.ru.md)

**What is in a wall, seen by the shadow Wi-Fi casts through it** — a hand-held head with eleven
Wi-Fi receivers turns on a rod held to one face of the wall; a small box on the other side sends. A
cable, a pipe or a steel stud between them dims the field, and the head maps where. Every setting
and all the raw data stay open to whoever uses it.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.6 — concept](https://img.shields.io/badge/version-0.6%20concept-blue.svg)

</div>

> ⚠️ **Concept 0.6:** nothing built, nothing measured. Every figure is marked by where it comes
> from: a datasheet, published work, our own calculation, or not known. The calculations are
> models — 2D and 3D FDTD and simpler physics — not measurements.

## What it is

Sluchalo is a family of tools on one base — **the Báze** ([`baze/`](baze/README.md)): Forlinx's
FET3576J-C processor module (the Rockchip RK3576J), one Li-pol cell, a 7" display, a camera, a
thermal camera, a laser rangefinder, the air's temperature and humidity, eight buttons under a foil,
a Bluetooth and Wi-Fi module — and the port for **heads**; a tool is the Báze and its head behind
its front mask:

- **Rys**, with **Iskra** behind the wall — listens to the shadow Wi-Fi casts through
  it, and sees what is inside. In [`rys/`](rys/README.md).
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


## The parts

| part | what it is |
|---|---|
| <img src="baze/baze.jpg" width="90"/><br/>**the Báze** | the main board every tool plugs into: the processor, the power, the display, the cameras, the sound and the storage — [`baze/`](baze/README.md) |
| <img src="pictures/rys.jpg" width="90"/><br/>**Rys** | sees into a wall by the shadow Wi-Fi casts through it — [`rys/`](rys/README.md) |
| <img src="pictures/iskra.jpg" width="90"/><br/>**Iskra** | the sender behind the wall: Wi-Fi for Rys by **Předseda**, a signal into a wire for Ariadné by **Popov** — [`rys/`](rys/README.md) |
| <img src="netopyr/netopyr.jpg" width="90"/><br/>**Netopýr** | the acoustic camera, 64 microphones on **Ucho**; **Datel**, its knock — [`netopyr/`](netopyr/README.md) |
| <img src="ariadne/ariadne.jpg" width="90"/><br/>**Ariadné** | the thread, sparking and heat in one head, its end **Klubok** — [`ariadne/`](ariadne/README.md) |
| **Jezevec** | metal in the ground, the floor and the wall, its end **Tlapa** — [`jezevec/`](jezevec/README.md) |
| <img src="pictures/iljic.jpg" width="90"/><br/>**Iljič** | the voltage and the current, a unit for any head — [`iljic/`](iljic/README.md) |
| **Malčik** | a hand-held Iljič, the one tool on its own — [`malcik/`](malcik/README.md) |
| **Popov** | Iskra's sender into a wire — [`popov/`](popov/README.md) |

## How it works

- **One base, many heads.** The Báze carries what every tool shares — the processor module, the
  cell, the display, the camera and the thermal camera, the rangefinder, the buttons, the sound and
  the storage; a head brings only what senses, and is the Báze's front cover.
- **The port.** A head's raw data come on sixteen lines and on the head's own clock into the
  RK3576's FlexBUS1, in bursts under RTS and CTS; the commands go on a UART. Four small ports take
  the heads that need only a UART, and Rys's on an SPI.
- **Each head on its own clock.** A head that hears a field reads it by an ADS127L14 on its own
  STM32H723 and its own oscillator; the packets carry frame numbers, so no sampling clock is shared
  ([`baze/KURANTY.md`](baze/KURANTY.md)).
- **The head finds, the Báze shows.** A head finds, triggers and sends results and snippets; the
  Báze stores, sorts and shows them, and sounds them on its piezo beeper or Bluetooth headphones.

## Where to find what

The pages are in English.

| page | what |
|---|---|
| [`STATUS.md`](STATUS.md) | what is closed, what is open, what only the trials can tell |
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | what each tool must do, and where its ranges are |
| [`PRINCIPLE.md`](PRINCIPLE.md) | how the tools are built: one base and its heads |
| [`PARTS.md`](PARTS.md) | the chief parts of every tool, and where each is chosen |
| [`RECORD.md`](RECORD.md) | Sluchalo's profile in MUF, the format of NIC-SDK |
| [`NAMES.md`](NAMES.md) | the names |
| [`WHY.md`](WHY.md) | what was weighed and set aside; each part keeps its own |
| [`rys/`](rys/README.md) | Rys, with Iskra: what it does, its requirements, principle, parts, netlist and programs, what was set aside, the first concept, its scripts |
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

**The trial that decides Rys:** two ready-made ESP32-C5 boards, one sending behind the wall and one
listening in front, the gain fixed and the CSI logged by a laptop; a cable and a conduit behind
drywall and in a grooved brick wall, both bands, both polarizations; then the listening antenna on
metal, as on the head, and turned by hand about a rod, as the head turns. It passes when, in at
least one of the two bands, the cable changes the signal at its place by at least 2 dB, up or down,
the same every time and more than the bare wall beside it does, and in the turn crosses the
antenna's circle at the right angles every time. If it does not pass, Rys stops, and with it
Předseda's head, its sender behind the wall; the Báze and the other tools do not hang on it. (The
trials at the end of [`rys/CONCEPT.md`](rys/CONCEPT.md) are the earlier ones.)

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
