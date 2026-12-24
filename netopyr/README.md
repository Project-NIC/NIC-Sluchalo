<div align="center">

# Netopýr

**The acoustic camera's head, and Datel, its knock.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

Netopýr sees sound: gas leaks hissing, a machine's bearings, partial discharges. **Datel** is its
tap mode — the knock heard and the hollows behind a surface seen. The head, its microphones on
**Ucho**, plugs into the Báze (`../baze/`).

## What it does

It shows **where a gas under pressure is escaping** — steam, oxygen, argon, nitrogen, compressed
air — as a picture: the camera's view of the plant, and over it a spot where the hiss comes from.
It is held from a distance, in a hall that is loud with its own machines, and finds the leak by
the part of its sound that the hall does not make.

It has **modes, switched on the tool**, all on the same microphones:

- **The camera** — listening only: the leaks, as above.
- **The tap seen** — a surface is knocked and the picture shows which patch of it rings: plaster
  come away from the wall, a loose tile, a layer parted from what it was bonded to.
- **The tap heard** — Datel's own knock on a sheet, a laminate or a slab, and from the echo how
  sound the material is under that spot and how deep a parting lies.

## The picture, not a verdict

As with a thermal camera, the tool does not say what is wrong; it shows where the sound comes
from and how strong it is, and a person reads it. Which gas is escaping, the pipe says, not the
tool. **No recording is kept** — what is saved is the picture, compressed, as a photograph is.

## For whom

The maintenance technician in a plant with gases on pipes — who today walks the lines with a
leak spray or an ultrasonic listener, or borrows a camera that costs as much as a car. And anyone
who wants to see the same thing for the price of a tool, built from what can be bought, with its
design open to be checked.

## How we know it works

- **A leak made on purpose** — a known opening on a known pressure — is found in the picture,
  from a working distance, while the hall runs, and the spot lies on it.
- **Two leaks side by side**, one weaker, are both seen.
- **A panel with hollows made on purpose** is tapped, and the picture marks the hollows and not
  the solid parts.
- **Against a bought acoustic camera** on the same leaks, if one can be borrowed: the same places
  found.

## Where to find what

| file | what |
|---|---|
| [`HARDWARE.md`](HARDWARE.md) | the head: the propeller of 64 microphones, two RP2354B, sixteen lines out to the Báze; the petals' power; Datel's knock |
| [`WHY.md`](WHY.md) | what was weighed and set aside, and why |
| `calc/` | `spiral8.py` (the microphones' places, `ucho18.csv`), `layout.py` (the judge of an array), `spiral_sq.py` and `scatter_sq.py` (a square board, weighed), `acam.py`, `air.py`, `leak.py`, `membrane.py`, `port.py`, `compute.py` (what the map costs to compute), `pdm64.c` (the bits turned into sound) |
| `netopyr.jpg`, `datel.jpg` | the pictures |

## Decided

- **The propeller, Ø 18 cm, a round board:** 8 staggered spiral arms, 8 microphones an arm, **64
  fitted, every place** (SPH0641LU4H-1), two on a line, no converter. At 10 m, 25–45 kHz: spot
  64 cm, ghost −15.0 dB (`calc/spiral8.out`).
- **The head, one board:** two RP2354B, the PIO of each reading the bits of its 32 microphones on
  sixteen lines → **raw on sixteen lines, eight from each,** at 18.432 MHz into the Báze's FlexBUS1,
  in bursts under RTS and CTS; the commands on a UART to each; **one 12.288 MHz oscillator** for
  both, the microphones' 3.072 MHz from the first one's PIO (no timer, no PPS). The Báze turns the
  bits into sound in software.
- **Datel's knock:** rubber feet and a sprung pin; the output J8 on the Báze drives a solenoid or
  an exciter.

## Open

- The head's PCB (the places from `calc/ucho18.csv`); the microphones' clock at the farthest petal,
  on the bench; the coupon (one petal) first.
