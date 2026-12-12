<div align="center">

# The record

**Sluchalo's profile in MUF.**

↑ [NIC-Sluchalo](README.md)

</div>

---

Sluchalo writes **MUF**, Project-NIC's format
([`MUF.md`](https://github.com/Project-NIC/NIC-SDK/blob/main/MUF.md), its core); this is Sluchalo's
profile — its streams, its groups, its fields. The mark and the extension **`MUFO`**; one file a
turn, a session each: `S00042.MUFO`.

**A draft.** The reports' layout follows `rys/calc/cpu8.py`'s count of what a receiver measures — 53
subcarriers of the legacy field and 242 of the HE field, I and Q a byte each, about 600 B with its
head; what the ESP32-C5 really gives is learnt at the trial, and the cut below is made again to it.
The rule stays: **a report is cut into parts of at most 160 B, three to a block** — a step is at
most 255 B and a block holds 480 B, so 160 B parts fill it.

## The streams

| kind | stream | rate | a step | what |
|---|---|---|---|---|
| 0x10 | **frames** | Iskra's frame rate, both senders together | 2 B | the head's angle at each frame — the clock the reports point to |
| 0x11 | **reports A** | irregular | ≤ 160 B | the report's head and the legacy field; the HE field's first subcarriers |
| 0x12–0x14 | **reports B, C, D** | irregular | ≤ 160 B | the rest of the HE field, in order |
| 0x15 | **picture** | irregular, written at the turn's end | 1 + a row's pixels | the radio layer, a row a step |
| 0x16 | **Iljič** | as its mode sets | 2 B | the field's level; only in Iljič's mode |
| 0x05 | **information** | 1 Hz | 4 B | the cells, the warmth |
| 0x06 | **constants** | once | — | Samokritika's reference: what each Mužík received of Serp and of Molot when the tool was last known good |

Every report part carries **`T_STEP`** (the frame's step in 0x10) and **`RX`** (which receiver,
0–9), so that the four parts of one report, and the ten receivers of one frame, are found together.
Samokritika's frames before the turn are reports like the others, their sender saying so.

## The groups

| name | stream | type | unit, scale | what |
|---|---|---|---|---|
| `ANGLE` | 0x10 | `H` | deg, 8789 × 10⁻⁵ | Razvedčik's 12 bits |
| `T_STEP` | 0x11–0x15 | `I` | — | the frame's step in 0x10 |
| `RX` | 0x11–0x14 | `B` | — | the receiver: 0–7 the Mužíci, 8 and 9 Předseda's |
| `TIME` | 0x11 | `I` | s, 1 × 10⁻⁶ | Kuranty's time of the frame, as the receiver caught it |
| `FRAME` | 0x11 | `H` | — | Iskra's counter |
| `SENDER` | 0x11 | `B` | — | 1 Iskra upright, 2 Iskra level, 3 Serp, 4 Molot |
| `RSSI`, `NOISE` | 0x11 | `b` | dBm | the receiver's own |
| `GAIN` | 0x11 | `B` | — | the gain it was held at |
| `L_LTF` | 0x11 | `b` × 106 | — | the legacy field, I and Q of 53 subcarriers |
| `HE_A` … `HE_D` | 0x11–0x14 | `b` | — | the HE field, I and Q, cut so that no part passes 160 B |
| `ROW`, `RADIO` | 0x15 | `B` | — | the row, and its pixels as `picture.py` draws them |
| `ILJIC` | 0x16 | `H` | V, 1 × 10⁻³ | Iljič's level |
| `CELL`, `TEMP` | 0x05 | `H`, `h` | V 1 × 10⁻³; °C 1 × 10⁻² | the cells, Gensek's warmth |
| `SK_REF` | 0x06 | `H` × 20 | — | Samokritika's reference, ten Mužíci × two senders |

The time's source (the head's byte 23): 0, the unit's own crystal; the session's start from the
clock set when the tool was last on a computer.

## The set's table — Sluchalo's fields

CSV: `place`, `wall` (brick, drywall, …), `notes`.

## The end — Sluchalo's reasons, after the core's

16 the turn done, 17 the turn given up (the head lifted, Valenki slipped).
