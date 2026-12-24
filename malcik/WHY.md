<div align="center">

# Malčik: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Malčik](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## The tool and its supply

- **Malčik as a head on the Báze:** set aside; it is a tool on its own, the one exception to "a tool
  is the Báze and its head" ([`README.md`](README.md)). The Báze is too big for the daily check at a
  wall, and Iljič's own STM32H723 does the filters and Popov's frames with room to spare. Its supply
  is an nPM1300 with a buck-boost behind it: the nPM1300 holds the charger, the switch and the
  cell's measuring in one part; its system rail gives 1 A where its bucks give 200 mA.
- **An 8 MB PSRAM:** weighed and left; no memory outside the processors. The display holds its own
  picture and the filters run on the stream.
- **A larger supply for the worst cases:** set aside; the firmware keeps them out. At its
  ordinary clocks everything at once passes the 1 A from the cell only with the radio and Wi-Fi
  sending together and the rangefinder on: 1015 mA with 802.11n, 1112 mA with 802.11b
  ([`calc/power.out`](calc/power.out)). The radio's frames are short and few, the
  ESP32 is wanted only with headphones or a phone, and Bluetooth takes far less than Wi-Fi's
  strongest sending (the chip's datasheet v5.3, Table 5-4; the module's v1.8, Table 16): a supply
  sized for a case that need never come would be weight and cost for nothing.

## The display

- **A display of 5" at 800 × 480, or of 320 × 240:** set aside for 3.5 to 4" at 480 × 320. The body
  stays in the hand, and the letters stay large enough to read: a finer picture only has them made
  larger; 320 × 240 is too little. Two 5" 800 × 480 modules with a drawing chip were weighed and
  left, too big and too hungry for the cell's 1 A: EastRising ER-TFTM050-3 (RA8875; the board 132.7
  × 75.95 mm, up to 450 mA at 3.3 V; its datasheet V1.1, 2.2 and 2.3) and Newhaven
  NHD-5.0-800480FT-CSXP-CTP (FT813; 120.7 × 75.8 mm, 100 mA and 770 mA for the backlight at 3.3 V,
  dimmed only by chopping at 800 Hz to 10 kHz, inside Iljič's band; its specification rev. 6,
  *Electrical Characteristics*, *Backlight Driver Configuration* and the drawing).
- **A touch panel:** out; the controls are buttons. A capacitive panel fails in rain and snow and
  under a glove, a resistive one wants a stylus; a capacitive panel also drives its electrodes
  beside Iljič's plate.
- **The panels besides the Focus LCDs E35RM-I-XS800-N,** 3.5" IPS on an ST7796SI, found by a wide
  search. At 4" and 480 × 320 only TN panels were read, seen well from one side, and the tool is
  held in several positions: Elecrow DLS31040B2 (ST7796S, 12 o'clock, −10…+50 °C; specification
  V1.0, 14 Dec 2023), DisplayModule DM-TFT40-380 (with a touch panel); EastRising's ER-TFT040-5,
  listed as IPS, was not read, the maker's site refusing a script. Of the bare 3.5" IPS panels this
  one is the brightest, the widest in temperature and the cheapest: 800 cd/m², −30…+85 °C, about
  $28, against DisplayModule DM-TFT35-431 (600 cd/m², −20…+70 °C, $39.90; datasheet of 19 May 2022)
  and Focus LCDs E35GH-I-RW300-N (350 cd/m², −20…+70 °C, about $40). Left besides: Elecrow
  DLS30035B2 (IPS, 300 cd/m², on a board of 55.5 × 98.0 mm, 13 to 14 mm thick), HS HS35B01A (TN,
  ILI9488; LCSC C19632787, about $10), Focus LCDs E35RG13248LW6M250 (TN), EastRising ER-TFT035IPS-6
  (not read). A panel with a drawing chip was not found at 480 × 320 in this size.

## The backlight and the light

- **One source into the panel's anode:** set aside for an ADI ADP8866, each of the panel's eight
  LEDs on a current sink of its own, set over I2C and fed from the system rail. The panel brings out
  one anode and eight cathodes, and one source into the anode cannot make the eight share alike:
  that takes a sink in each cathode. The ADP8866 has nine, within 1.4 % of each other, each set by
  its current in 128 levels by the square of the code, never chopped (data sheet Rev. B, Table 1;
  Output Current Settings). Above the LEDs' voltage nothing switches. Below it the firmware chooses:
  the pump makes one and a half times the rail at 1 MHz and the full brightness holds to the cell's
  end, or the pump is held still and the backlight fades (Tables 20, 21). Twenty leads on 4 × 4 mm,
  no balls and no coil. The price is taken: pumping, it takes one and a half times the LEDs'
  current, where a converter with a coil takes less; its working input ends at the 5.5 V the nPM1300
  passes from USB, and it bears 6 V (Tables 1, 2; PS v1.1, 6.1.1, 6.1.2); a sink gives 25 mA, so the
  tip's LEDs want another driver; the chip wakes in a range over the panel's 160 mA, so the firmware
  sets the range first ([`calc/backlight.out`](calc/backlight.out)).
- **The other backlight drivers:** weighed and left. **The LM3645 for all,** one source into the
  anode and a small resistor in each cathode — one chip, but the eight share only roughly, to be
  tried on the first panel; TI LM3537 (SNVS634B), eight sinks in one group at 128 levels — 30 balls,
  and four regulators not wanted; Awinic AW9358 (datasheet V1.0), eight sinks of 20 mA with 50 mV
  across and nothing switching — 16 even steps, the lowest a sixteenth, and no pump for a low cell;
  onsemi NCP1840 (its data sheet), eight sinks with a pump — within 4 % typical, 6.9 % at the most;
  TI LM3535 (SNVS598B) and LM2756 (SNVS504C) — six LEDs on the fine scale, the other two on eight
  steps; TI LM27965 (SNVS380B) — it dims by its own chop at 20 kHz, in the measured band; NXP
  PCA9955B (Rev. 2.3) and TI TLC59108 (SLDS156B), sinks with no pump — 0.8 V and 0.6 V across a
  sink, so a rail above the cell, and the TLC59108's dimming a chop at 97 kHz; TI LM3466 (SNOSB96F),
  which shares a source's current among strings — one chip a string, from 6 V; two Awinic AW9364,
  sinks with no switching (datasheet V2.4: 50 mV typical, 170 mV at the most across a sink at 20 mA)
  — as the AW9358; TI TPS60250 (SLVS769C), a charge pump with its input to 6 V — seven sinks for
  eight LEDs, 64 steps; **a second TPS63020 closed on the LEDs' current** through a small sense
  resistor, the H7A3's amplifier and its DAC — far finer steps and a top no command could pass, but
  a loop to tune, three analog pins, a second converter at the first one's frequency, and the cell
  on the LEDs if it failed through; TI TPS7510x (for LEDs on one cathode; SBVS080J); a plain boost
  (it holds a rail only above the cell). Not read, the maker's site did not answer: ADI LTC3454, a
  buck-boost made for LEDs.
- **One LED at the tip, an ordinary 5 mm one on the LDO, or a flash:** set aside for two wide white
  LEDs, one each side of the camera's lens, on a steady current of two levels, low as a torch and
  high for the magnifier or a picture. The picture wants its whole view lit, and close up a single
  LED lights from one side. An ordinary 5 mm LED lights a spot a third of the picture's width, and
  its light spread over the view is enough only at a hand's breadth; wide LEDs on a higher current
  carry some tens of centimetres, and past that the room's light and a longer exposure make the
  picture (an estimate from no LED's sheet, [`calc/light.out`](calc/light.out); the sensor's 600
  mV/(lux·s) from the OV5640's datasheet v2.03). A poor picture is better than none: the light is
  not sized for a room. Steady, because it stands beside the plate and the coil. A flash: light for
  a room at two metres wants a pulse of amperes where the worst cases already stand near the cell's
  1 A ([`calc/power.out`](calc/power.out)), and a pulse of current beside the coil.
- **The tip's drivers besides the TI LM3645,** a source for each LED, raised and lowered level by
  level: under the LEDs' voltage it lifts the rail at 2 or 4 MHz, above it nothing switches
  (SNVSCV4, 6.4.2, 6.4.6.2); its output's limit stands at 5.55 V at the least, over USB's rail
  (5.5); 25 balls ([`calc/lightdriver.out`](calc/lightdriver.out)). Weighed and left: TI LM3644, the
  same kind with two sources — its output's limit stands at 5 V, 4.86–5.1 V, under USB's rail
  (SNVSA52E, 7.5, 8.4.5.3); Microchip MIC2870, with leads — its input ends at 5.0 V and the part is
  at its end of life (the maker's page, by a search); TI TPS6131x (SLVS978D), Awinic AW36413 and
  AW3644 (the maker's page, the sheets not read) — the same kind in the same kind of body.

## The camera

- **No camera; a second camera for close work, a camera under the body, a body with a joint:** set
  aside for one small camera at the tip beside the light, one that focuses by itself. What is missed
  most afterwards is a picture of the place. At the tip the light serves the eye and the camera, and
  nothing of the tool stands in the picture; anywhere else it would want a light of its own. It
  focuses by itself, so one camera gives the picture from a step away, the look from close up and,
  by a part of its picture, the magnifier. A camera that packs the picture itself leaves the
  processor only to store the file, so no memory is added (OV5640, datasheet v2.03; DS13195 Rev 8,
  3.27).
- **A moving picture to aim by while measuring:** out; the camera is for the magnifier and for a
  picture, never on while measuring. The tool is led by eye; its tip is the narrowest place, so the
  camera is for looking closely at where the tip has been put, and for keeping it. So the camera's
  fast lines and the light's rise never fall into a reading, and the supply's worst cases lose the
  camera ([`calc/power.out`](calc/power.out)).

## The processors

- **One processor for everything:** set aside for two: Iljič's STM32H723 measures and does nothing
  else, an STM32H7A3 does all the rest; one small bus between them. One chip's pins, RAM and flash
  were shared between the measuring and the pictures: a picture of 480 × 320 is nearly the whole of
  the 320 KB the H723 gives as one block, a packed picture of several megapixels is larger than it,
  and its flash is 1 MB for everything (DS13313 Rev 5, 2). The H7A3 has 1.18 MB of RAM, 2 MB of
  flash and a unit that packs and unpacks JPEG (DS13195 Rev 8). The H723 keeps Iljič's firmware and
  sums as they are; the display's, the camera's and the card's fast lines stand on the other chip,
  away from the receivers. Both run slow. Weighed and left: one H723 for everything — its memory; a
  second H723 — no more memory in one block and no unit for JPEG; the H7A3 in both places — Iljič's
  sums stand on the H723's converters; a processor with Linux — wanted for video or for reading a
  picture's content, and Malčik does neither. It costs a second firmware and the bus's protocol.
- **The H7A3's pins on 3.3 V, 2.8 V, 2.5 V or 1.8 V:** set aside for 2.0 V, its core with them; what
  cannot take 2.0 V stands on its ten pins at 3.3 V or behind a level translator, the H7A3 the
  LQFP144 for those pins. The cores' regulators are fed from the pins inside the chips, neither
  package bringing out a pin for them (DS13313 Rev 5 and DS13195 Rev 8, Table 7): the lower the pins
  stand, the less the cores take from the cell ([`calc/power.out`](calc/power.out)). 2.0 V is the
  lowest that keeps its highest clock: it wants 1.71 V (DS13195 Rev 8, Table 24), and the nPM1300's
  bucks hold their voltage within 5 % and start at the voltage a resistor sets, 1.8 V or 2.0 V and
  nothing between (PS v1.1, 6.3, Tables 18 and 19). Straight on the 2.0 V: the camera's lines, which
  take 1.71–3.0 V, its maker preferring 1.8 V there with the core on its own regulator (OV5640,
  datasheet v2.03, table 8-3, 2.7); the display's lines, 1.65–3.3 V (Sitronix ST7796S, V1.0); the
  power chip's, from 1.7 V (PS v1.1); the LED drivers', which read a high from 1.55 V and from 1.2 V
  (ADP8866, data sheet Rev. B; LM3645, SNVSCV4). The SD NAND wants 2.7–3.6 V on six fast lines
  (datasheet V1.1): it goes on the pins the H7A3 feeds apart, which come out on the LQFP144 (DS13195
  Rev 8, 3.5.1, Table 7). The radio wants 2.0 V at the least (the maker's datasheet page), which a
  buck's 5 % does not keep, and the ESP32 3.0–3.6 V (datasheet v1.8); they and the rangefinder are
  switched off between their uses and have four lines at the most: a TI SN74AVC4T774 for each, which
  lets its lines go when a side's supply is down (SCES693I). Each processor stands on a buck of the
  nPM1300 to itself, so nothing but the H723 and its converter's logic hangs on the measuring
  processor's supply. Weighed and left: the pins on 2.5 V with no translator — the cores' power
  higher by the voltages' ratio, to save two small parts; the pins on 3.3 V — the camera's lines
  take 3.0 V at the most, no 5 megapixel camera found that packs the picture and focuses takes 3.3
  V, and the power chip's lines may not stand over the cell's rail (PS v1.1); the pins on 2.8 V —
  under the ESP32's 3.0 V; a translator at the camera, eleven fast lines; 1.8 V — a buck's 5 %
  leaves nothing over the 1.71 V; the cores fed straight from a buck — whether these packages allow
  it is not in their sheets.
- **Both processors on one 2.0 V:** set aside; the H723 stands on 1.8 V with its converter, whose
  IOVDD is 1.65–1.95 V and whose inputs may stand no higher (SBASAM0B, 5.3), where a buck set to
  2.0 V may give 2.1 V. The H723 keeps its highest clock down to 1.7 V (DS13313 Rev 5, Table 13),
  and a buck set to 1.8 V gives 1.71 V at the least. The price is a translator between the
  processors, on three slow lines at the H7A3's end. **The H723 left on 2.0 V and translators at the
  converter:** its clock, its data and its SPI, all beside the receivers.
- **SPI between the processors:** set aside for a UART of four lines: the data each way, the H723's
  reset and its BOOT0 from the H7A3; every frame numbered and closed by a CRC-32. The link has to be
  good: a lost frame is seen and counted, a silent H723 is shown and restarted, and no old reading
  passes for a live one. What crosses is small beside what the UARTs carry, 10 Mbit/s on the H7A3
  and 17 Mbit/s on the H723 ([`calc/link.out`](calc/link.out); DS13195 Rev 8, 3.36; DS13313 Rev 5,
  3.34). Either side speaks when it has something, and no clock runs into the measuring side. The
  pair of pins is the one a head has toward the Báze, and the same lines load the H723's firmware by
  the loader in its system memory (DS13313 Rev 5, 3.4; its pins by ST AN2606, to cite). SPI is
  faster than anything here needs, puts a clock line beside the receivers, and has one side waiting
  for the other's clock.

## The records

- **A plain SPI flash:** set aside for an SD NAND, CS CSNP1GCR01-BOW. It answers as an SD card: the
  same firmware serves the chip or a card, and what it holds are a card's files. Its bad blocks and
  its error correction are its own (datasheet V1.1, 1.1). A plain flash would want its own file
  system and its own care for wear.
- **A memory on eight data lines:** out; the records stay on four. A picture of a megabyte goes to
  the SD NAND in a fraction of a second, so nothing waits for the memory. An eMMC, the same kind on
  eight lines, has a body of 11.5 × 13 mm or 11 × 10 mm and starts at 4 GB (sellers' lists; no sheet
  read). A NAND on eight lines — Winbond W35N01JW, 1 Gbit, 24 balls in 8 × 6 mm (datasheet brief,
  Revision A) — is a bare memory: the wear and the file system would be the firmware's. On the
  H7A3's 100-pin packages an eight-line memory on the Octo-SPI port would also meet the display's
  8-bit bus in one line, PD5 or PE8 (DS13195 Rev 8, Table 7).

## Loading and debugging

- **The loaders' lines on pads alone, a part that does not start going to a bench:** set aside;
  Malčik is an open platform, a part whose firmware can be had or written is loaded in the tool, the
  reset and the boot line of its loader drawn to the H7A3 — the H723's, the radio's, the ESP32's.
  Each of the three has a loader in its chip that wants a boot pin and a reset: the H723 (DS13313
  Rev 5, 3.4); the radio, whose maker publishes its firmware and names that loader for a module that
  answers no more (RAKwireless, *RAK3172 WisDuo Module Firmware Update*); the ESP32, by its IO0 at
  its EN (datasheet v1.8, 4). The radio's and the ESP32's lines fill the four of a level translator
  that stands there anyway, so they take two pins of the H7A3 each and no part.
- **BOOT0 on the ESC button, on a pad inside, by a soldered 10-pin connector or by the firmware's
  own jump alone:** set aside. The debug ports come out on TC2030 pads, as the heads'; the H7A3's
  BOOT0 has a button of its own, sunk behind a hole in the body and pressed with a pin. The pads
  cost no part and no height, and one cable serves the heads and Malčik
  ([`../netopyr/HARDWARE.md`](../netopyr/HARDWARE.md); Tag-Connect, *TC2030-CTX* sheet). The sunk
  button held while the tool is switched on raises BOOT0, which is read at a start only (DS13195 Rev
  8, 3.4): the closed tool is loaded over USB even when its firmware does not run, and nothing
  pressed by chance starts the loader. The ESC button pressed by chance while the tool is switched
  on would leave it dark in its loader; a pad inside means the body opened; a connector is a part
  and its height for a port used at the bench, and a second cable; the firmware's jump is gone when
  the firmware is.

## The radio module

- **The ESP32-MINI-1 alone, the module on SPI, the sound over I2S:** set aside; the Bluetooth and
  Wi-Fi module is the Báze's, an ESP32-S31-WROOM-1 first, pads for an ESP32-MINI-1 as well, one of
  the two fitted. The units take the same parts wherever they can, and Malčik may grow for it. With
  its own antenna the S31's module is 18.0 × 25.5 × 3.1 mm against the MINI-1's 13.2 × 19.0 × 2.4 mm
  (ESP32-S31-WROOM-1 datasheet, pre-release v0.5, Table 1-1; ESP32-MINI-1 datasheet v1.8, Table 1);
  no smaller module with the S31 was found — Espressif lists the WROOM-1, -1U, -3 and -3U (its
  modules page, December 2026). Its currents lie near the MINI-1's: Wi-Fi 265–375 mA sending and
  110–120 mA receiving at the peaks, classic Bluetooth 170 mA sending at 0 dBm and 99 mA receiving
  (Tables 6-4, 6-6; [`calc/power.out`](calc/power.out)). The S31 is new — a pre-release sheet, a
  preview in Espressif's framework, a report of its music-profile source not joining some sinks
  (`esp-idf`, issue 19130) — hence the MINI-1's pads. On the Báze the module is a network card on
  USB and Linux carries the Bluetooth; the H7A3 does not, so on Malčik the module carries it and
  takes commands on a UART: the same part, another program in it. The MINI-1 alone is smaller and
  long on sale, but not the Báze's first part; the module as a network card too, on SPI, wants six
  more lines and two more translators for a speed the records do not need; the sound sent to the
  module over I2S, or spoken prompts: the tone is made in the module from commands, and the beeper
  is the H7A3's own.

## Iljič

- **The processor's own converter; the ferrite level with the wall:** set aside. Malčik's Iljič
  stands on the ADS127L14, hearing the discharges too; its ferrite square to the wall at the tip,
  Ariadné's rod, Ø10 × 80–100 mm, along the body. The converter is for a joint or a cable sparking,
  and is every field head's; for Iljič's sums alone the processor's own would do. Square to the wall
  the ferrite gives a sharp null over the cable and the side by its phase, with one coil; level with
  the wall it peaks over the cable only when turned across it. The body takes ~12 cm along it; the
  rod is the same part as Ariadné's and Netopýr's, and 10 × 100 mm hears 13.8 dB more than 6 × 40 mm
  ([`../iljic/calc/iljic.out`](../iljic/calc/iljic.out)).
