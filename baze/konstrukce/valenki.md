<div align="center">

# Báze: Valenki

**What touches the surface.**

↑ [Báze](../README.md) · [NIC-Sluchalo](../../README.md)

</div>

---

What a tool sets against the wall, the pipe or the floor.

- **Netopýr / Datel:** rubber feet and the knocker's sprung pin at the output J8
  (`../../netopyr/HARDWARE.md`, *Datel — the knock*); the face's mask, smooth, the microphones'
  holes through it (the hole and the thickness from the coupons).
- **Rys:** its rod and foot (`../../rys/HARDWARE.md`).
- The material, the box and the masks: to come with the box.

## The cameras' strip

**One strip at the side of the front, 2.5 × 6 cm, at the same place on every tool.** It is the
Báze's, and every head's cover leaves it open, so the distances between its parts are measured once.
From the top down: **the camera** with the scene's four LEDs and the audio microphone around it,
**the thermal camera**, **the rangefinder**, on one small board behind the mask
([`HARDWARE.md`](../HARDWARE.md#the-strips-board--j12-and-j13), which also says how the light is
kept apart from the thermal camera and from the lenses); their axes parallel, ~106 mm beside the
box's middle. The sizes and the room, with a wall of 3 mm taken
([`../calc/face.out`](../calc/face.out)):

| part | size | height above the box's middle | room beside Ucho |
|---|---|---|---|
| the camera, a Raspberry Pi camera's board | 25 × 24 mm | 33–57 mm | 36 mm |
| the thermal camera, Tiny1-C | 13 × 13 mm | 16–29 mm | 31 mm |
| the rangefinder, LDL-S | 16.6 × 17 mm | −5 to 12 mm | 29.5 mm |

- **On Netopýr** the strip stands beside the propeller, 18 cm across. **A camera of its own looks
  through the propeller's middle,** where the sound's spot lies right on the picture at any
  distance. Iljič's plate takes the other side.
- **On Rys** it stands on Předseda's side of the row, where 89 mm are free; the other side has 11.
- **On Ariadné and Jezevec** the cameras look down beside the rod.
- **On Iskra** the strip is without the thermal camera; Popov's live part stays off it.

## The rangefinder's optics

The red-dot module in the strip: two openings in the mask before its two lenses with a baffle
between them (or a clear window close to the lenses — never one pane across both without a
baffle), clean and unscratched; its axis parallel to the camera's, screwed to the face; the dot in
the picture calibrates the offset. Class 2 — not into the eyes.

## The air probe

The SHT45 in a threaded probe (M8/M12, a PTFE membrane) screwed through the case's wall on its
cable, the sensor in the outside air, away from the board's and the display's heat.

## The thermal camera's window

An open hole or a **germanium window** before the Tiny1-C (ZnSe or chalcogenide glass also pass the
long-wave infrared) — glass and plastics are opaque to it.

## The rugged box

Massive and hard to break, retro on purpose, like an old handheld radio: a watertight box, **a
strong pane over the front (plexiglass or toughened glass) held by eight plain screws**, switched on
by **the power key, a dome under the foil**, **a magnetic connector on the side for charging and for
a computer** (a slot of 22.25 × 4.9 mm in a wall of 3 mm, an O-ring from inside: `../HARDWARE.md`,
*The charging connector*). No touch on the display and no card slot: nothing opens the box. **The
cell's bay** 12 × 62 × 115 mm. What the pane must leave open: the **microphones** (ultrasound does
not pass plexiglass — the head needs its open mask or a mesh), the **thermal camera** (germanium or
a hole), the **rangefinder** (its own window, or the pane reflects its laser back into it). The
display behind the pane. The buttons, snap domes under their foil, beside the pane or in cut-outs of
it: a pane does not give way enough for a dome. Their two key boards, about 35 × 100 mm, lie right
under the foil, one on each side of the display (`../HARDWARE.md`, *The buttons and the power key*).

**Two small holes more, for the sound:** the beeper's, close before it, under a stick-on waterproof
acoustic membrane, and the audio microphone's, in the cameras' strip beside the camera, sealed to it
by a gasket — the microphone is proof against water by itself (`../HARDWARE.md`, *The beeper*,
*The audio microphone*).

**The antennas lie inside, flat on the plastic top wall,** so nothing sticks out and there is no
hole for them: the communication module's, 50 × 15 mm, and the optional radio's, 38 × 10 mm
(`../HARDWARE.md`, *The communication module*, *The radio*). Each at least 5 mm from metal (Molex,
AS-2111400100, 6.1 and 6.2, for the radio's), better 20 mm: the display's edge is 8 mm from that
wall, the main board's 12, the cell beside them; its cable 5 mm off its edge (5.2); the wall under
it smooth and clean, for the glue. The communication module stands at the main board's upper edge.
**The module's two buttons** for loading it from nothing are inside, on the board.
