<div align="center">

# The principle

**How the tools are built: one base and its heads.**

↑ [NIC-Sluchalo](README.md)

</div>

---

Each block in short; each tool's own principle is in its folder: [Rys](rys/PRINCIPLE.md),
[Ariadné](ariadne/PRINCIPLE.md), [Jezevec](jezevec/PRINCIPLE.md); Netopýr, Iljič, Malčik and
Popov in their READMEs.

## One base, many heads

- **The Báze** carries what every tool shares: Forlinx's FET3576J-C processor module (the Rockchip
  RK3576J), one Li-pol cell, a 7" display, the camera and the thermal camera laid over each other,
  the laser rangefinder, the air's temperature and humidity, the motion sensor, eight buttons and a
  power key, the sound and the storage ([`baze/README.md`](baze/README.md)).
- **A head** brings only what senses. It is the Báze's whole front cover, joined inside by ordinary
  cables and screwed on, every head centred on the box's centre and leaving open the cameras' strip
  at its side.
- **Malčik** alone is a tool on its own, a hand-held Iljič for the daily check where the Báze is
  too big ([`malcik/README.md`](malcik/README.md)).

## What passes between them

- **The port:** a head's raw data on sixteen lines and on the head's own clock into the RK3576's
  FlexBUS1, in bursts under RTS and CTS, each packet with its header and CRC; two UARTs, the reset,
  the strobe and SWD beside them; every signal at 1.8 V, the power 3.3 V. Four small ports, A–D, at
  3.3 V, take the heads that need only a UART, and Rys's on an SPI
  ([`baze/HARDWARE.md`](baze/HARDWARE.md)).
- **The clocks:** each head samples on its own oscillator; the packets carry frame numbers, so the
  bus need not run on the sampling clock, and the strobe gives every port the common time
  ([`baze/KURANTY.md`](baze/KURANTY.md)).
- **The work split:** a head finds, triggers and sends results and snippets; the Báze stores,
  sorts and shows them. A head that hears a field reads it by an ADS127L14 on its own STM32H723,
  the same in every such head's firmware ([`baze/WHY.md`](baze/WHY.md)).
- **The sound** is the Báze's alone: its piezo beeper and Bluetooth headphones, each event its own
  pattern, and a tone whose pitch and rhythm follow the head's signal; no head has a speaker.
- **The record:** what a tool keeps it writes in MUF, NIC-SDK's format
  ([`RECORD.md`](RECORD.md)).

## The senders

- **Iskra** sends from behind the wall: Wi-Fi for Rys by Předseda's head, a signal into a wire for
  Ariadné and Malčik by **Popov** ([`rys/PRINCIPLE.md`](rys/PRINCIPLE.md),
  [`popov/README.md`](popov/README.md)).
