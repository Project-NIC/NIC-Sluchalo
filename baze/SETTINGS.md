<div align="center">

# Báze: settings

**The menu and the settings.**

↑ [Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

**Everything the user can change is one row of one table, the settings table** — as a mouse's
driver has its short and long presses, its sliders and its levels. Each row has a kind:

| kind | what it holds |
|---|---|
| on / off | a part, a sound, a layer |
| a time | 1 s – 5 min, or never (the tool's self-off 1–60 min) |
| a level | a slider (0–100 %) or steps |
| a choice | one of a list (a key's function, a sound's pattern, a preset) |

The table is kept in the module's memory and can be saved to a file and loaded from it. The
menu, the quick menu, the help and the defaults are all drawn from it, so they always agree with
what is set. Every value below is a default, to be tuned.

## The screen

```
┌──────────────────────────────────────────────┐
│ 82 %  Wi-Fi  BT   12:40     ⌖ 4.2 m  ACOUSTIC │ ← status bar, the preset's name
├────┬──────────────────────────────────┬──────┤
│ map│                                  │ 80k ┬│
│ cam│                                  │     ││ ← the spectrum of the spot under
│ IR │        the picture, the spots    │ 45k █│   the cross; the band between
│ ⌖  │               ┼                  │ 25k █│   two sliders
│ ☼  │                                  │     ││
│    │                                  │  2k ┴│
└────┴──────────────────────────────────┴──────┘
 left: the layers, each on / off and its ratio     right: the band, from – to
```

- **The layers** (left): the acoustic map, the camera, the thermal camera, the rangefinder (its
  distance in the status bar, a cross in the middle), the light. Each on or off, with its ratio
  0–100 %. A black screen with only the spots is the map alone. The layers are blended by the
  RK3576's display controller (layers with 256 levels of alpha) and its 2D engine RGA (datasheet
  Rev 1.6, 1.2.10 and 1.2.6), not by the processor.
- **The band** (right): two sliders, from and to, 0.2–86 kHz in 187.5 Hz steps; behind them the
  spectrum of the spot under the cross. Quick choices: 2–10, 10–20, 25–45, 45–80 kHz.
- **ESC hides both strips:** the picture alone.

## The presets

A preset is a saved set of layers, their ratios and the band; a row of the table, so the user can
change them and add his own. ◄ ► switch them.

| preset | layers |
|---|---|
| Camera | the camera, the rangefinder, the light |
| Acoustic | the map, Netopýr's own camera behind it at 50 % |
| Thermal | the thermal camera, the camera, the rangefinder |
| Discharges | the map, and a panel for the spot under the cross: the histogram of its bursts over the mains' period — two clusters half a period apart, their widths, which is stronger — and from it the kind (corona, surface discharge, arc) |

## The buttons

Eight buttons: ▲ ▼ ◄ ► OK ESC MENU and the trigger. **A short press acts on release; a long press
(2 s, settable 0.5–3 s) is the button's second function, set for each in the menu.** The trigger
has none: holding it is measuring.

| button | short, in the picture | short, in the layers (left) | short, in the band (right) | long (default) |
|---|---|---|---|---|
| ▲ | zoom in | the layer above | the slider "to" | the quick menu |
| ▼ | zoom out | the layer below | the slider "from" | a photo |
| ◄ | the preset before | the layer's ratio − | the slider down | the distance measured |
| ► | the next preset | the layer's ratio + | the slider up | the light on / off |
| OK | opens the layers | the layer on / off | a quick choice of band | the picture frozen |
| ESC | hides the strips | back to the picture | back to the picture | everything off but the spots |
| MENU | opens the band | — | — | the settings |
| the trigger | held: measures | held: measures | held: measures | — |

**The second functions' list** (each button can be given any of them): the quick menu, a photo, the
distance measured, the light, a preset, a layer on / off, a quick choice of band, the picture
frozen, the sounds muted, Wi-Fi, Bluetooth, the settings. **The trigger's mode:** held to measure,
or a press to start and another to stop (on a tripod, or a long search).

**The quick menu** (long ▲): only what the current preset can change — its layers and their
ratios, the band, the sounds' volume, the brightness. ▲ ▼ choose the row; ◄ ► change its value,
a press a step, held it runs; the change is seen at once. OK or MENU keep it; ESC returns
everything as it was and closes the menu. Its last line shows what each button does now.

**The help** (MENU → Help): a page of what every button does now, short and long, drawn from the
table — it changes when the table does.

## Power — what is off, and when

**What is not needed is off from the start; each part goes off after its own time, with a sound
before it if that is set.** Woken by the power key.

| part | at start | goes off (default) |
|---|---|---|
| the backlight | on | dimmed after 30 s without a button; off after 5 min |
| the display | on | with the backlight; the panel to standby |
| the buttons' labels | lit | with the backlight; or never lit, by the settings |
| the status LED | dark | lit while the display is dark and the tool is not off; blinking while an otherwise dark tool charges, lit when the cell is full |
| the camera | with the display | with the display; 5 frames a second while still, 10 while moved |
| the thermal camera | with the display | with the display (its warm-up time from its sheet; its own low-power mode if it has one) |
| the scene's light | off | after 1 min |
| the rangefinder | off | after a reading |
| Wi-Fi | off | 1 min without a connection, or 1 min after it is lost |
| Bluetooth | off | the same |
| the head | off | 1 min after the trigger is released: the microphones' clock stopped, its two RP2354B waiting on their UARTs; its supply off with the tool's sleep |
| the processor | — | its clock lowered by Linux (cpufreq) to what the work needs; the NPU off outside a measurement |
| **the tool's sleep** | — | 2 min without a button |
| **the tool's self-off** | — | 20 min from the last button (1–60 min) — the BQ25895's shipping mode |

**On the charging cable** a tool switched off only charges, dark but for the status LED; the power
key switches it on, and when the cable is pulled it is off again. While a head measures, the tool
runs on the cell alone, so that the charger does not disturb it.

**The battery** (the MAX17055's percent): a warning at 20, 10 and 5 %; **below 10 % the load is
shed** — the backlight at half at the most, the scene's light off, Wi-Fi and Bluetooth off unless
connected; **at 0 % the tool saves and switches itself off.** The gauge's 0 % is the cell's cut-off
under load (its VE, ~3.0 V by the cell's sheet), so the percent shown is what the tool can use.

## On a computer — the records, a new firmware

**Switched on and on the cable of a computer, the tool shows its folders, as a phone does (MTP):**
the records to copy out, and a place for a new firmware. **A new firmware is one file for every
part,** the heads among them. The tool checks the file, asks whether to take it, and starts anew
with it; if the new one does not start well, the old one comes back by itself. A head or a unit
plugged in later is brought to the same version when it is plugged in.

**A tool that does not start:** MENU held while it is switched on. The status LED lights, and the
tool waits on the cable for a firmware from a computer (`HARDWARE.md`, *Loading*).

## Sounds

Matjugalnik: the piezo beeper on the Báze (`HARDWARE.md`, *The beeper*) and the Bluetooth
headphones, one unit. **All sounds on or off at once; a
volume in steps; for each event its own pattern:** off, 1–5 beeps, short or long, and the pitch.
A head's tone, its pitch and rhythm following the head's signal, is one more row: on or off.

| event | default |
|---|---|
| a button pressed | off |
| a part about to go off (its warning, 5–30 s before) | 1 short |
| the tool about to sleep or switch off | 2 short |
| the battery at 20 / 10 / 5 % | 1 / 2 / 3 long |
| a measurement started, stopped | 1 short, 2 short |
| connected, connection lost | 1 short, 1 long |
| an error | 3 long |

**No beep while the head measures:** its harmonics would reach the map; a beep then waits.

## Time

The RTC chip, U25 (`HARDWARE.md`, *Power*), on the cell while the tool is off, keeps the time
through the off; the time is set from the phone when it connects, and the RTC's own flags (PORF,
VLF) tell when the time was lost, the cell having been disconnected. The RTC's alarm wakes the
processor from its sleep for the self-off (on GPIO0, TRM Part 1 Rev 1.2, 6.3.4).

## Open

- Each default above; the second functions' list; the help's wording; the menu's look.
