<div align="center">

# Status

**Concept 0.6:** the tools and their base described, the physics of every block roughly
computed, the parts chosen; nothing built.

↑ [NIC-Sluchalo](README.md)

</div>

---

Nothing is built. The design is settled on paper: the physics of every block roughly computed, the
parts bought and ready-made where there is a choice; what is left is to build the trials and
measure. How Rys works is in [`PRINCIPLE.md`](PRINCIPLE.md).

## What is closed

- the family's form: one base, the Báze, and every tool a head on it
  ([`baze/`](baze/README.md#decided)),
- Rys: what it must do ([`rys/REQUIREMENTS.md`](rys/REQUIREMENTS.md)), how it works, with the
  physics of every block roughly computed ([`rys/PRINCIPLE.md`](rys/PRINCIPLE.md),
  [`rys/calc/`](rys/calc/)), and its parts ([`rys/PARTS.md`](rys/PARTS.md)),
- what Netopýr decides ([`netopyr/`](netopyr/README.md#decided)),
- Ariadné and Jezevec: what they must do and how they work ([`ariadne/`](ariadne/README.md),
  [`jezevec/`](jezevec/README.md)),
- Iljič, Malčik and Popov, decided, to be built ([`iljic/`](iljic/README.md),
  [`malcik/`](malcik/README.md), [`popov/`](popov/README.md)),
- what was weighed and set aside ([`WHY.md`](WHY.md), and each part's own).

## What is open

- the boards, to be drawn: Rys's head and its port to the Báze, Iskra's heads, and the Báze's own
  open points ([`baze/`](baze/README.md#open)),
- Netopýr's open points ([`netopyr/`](netopyr/README.md#open)),
- the open points of Ariadné ([`PRINCIPLE.md`](ariadne/PRINCIPLE.md#open),
  [`PARTS.md`](ariadne/PARTS.md#open)), Jezevec ([`PRINCIPLE.md`](jezevec/PRINCIPLE.md#open)),
  Iljič ([`iljic/`](iljic/README.md#open)), Malčik ([`malcik/`](malcik/README.md#open)) and Popov
  ([`popov/`](popov/README.md#open)),
- Rys's pages brought to the Báze: [`rys/HARDWARE.md`](rys/HARDWARE.md) and
  [`rys/PARTS.md`](rys/PARTS.md) still stand on the earlier core board (the STM32N6 on the
  CNN647B), PARTS on a sodium-ion pack too; [`rys/PRINCIPLE.md`](rys/PRINCIPLE.md), PARTS and
  [`rys/calc/body.py`](rys/calc/body.py) still carry the motor and its clutch, which are out
  ([`rys/WHY.md`](rys/WHY.md)), and Kuří nožka, which becomes Nožka,
- Iljič's sums ([`iljic/calc/iljic.py`](iljic/calc/iljic.py)) to redo for the ADS127L14,
- the answers to the questions sent to Espressif, to the authors of ESPARGOS and to the forums,
- what the pages mark open.

## Awaiting measurement

What only the trials can tell:

- **whether a real wall behaves as the models do:** the permittivity of real mortar and plaster,
  wet joints, and whether 8-bit CSI with a fixed gain holds a change of 20–30 % in amplitude
  steadily,
- **whether the amplitudes alone, with no clock in common, draw a real wall** as well as they draw
  the modelled one.

The trial that decides it, and what it must show, is in the [README](README.md#open): if it does
not pass, the project stops.

## What anyone can check

The pages cite their sources, and the scripts in each part's `calc/` compute every figure they
carry.
A wrong number, a misread datasheet or a broken link goes into
[Issues](https://github.com/Project-NIC/NIC-Sluchalo/issues); a question, an alternative or "we
tried that and it failed" into
[Discussions](https://github.com/Project-NIC/NIC-Sluchalo/discussions). How a change comes in is in
[`CONTRIBUTING.md`](CONTRIBUTING.md).
