<div align="center">

# Malčik

**A hand-held Iljič.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

Decided, to be built; what is still open is at the end. **A small tool on its own,** for the
daily check where the Báze is too big — the one exception to "a tool is the Báze and its head".

- **What it does:** finds a cable near the surface by the mains or a tracer on it — the voltage
  by the plate, the current by the coil, the side the cable lies on — as Iljič does
  ([`../iljic/README.md`](../iljic/README.md)); reads Popov's frames on the wire and commands
  the Popovs set on it ([`../popov/README.md`](../popov/README.md)); hears a joint or a cable
  sparking; shows a rough spectrum of its band; measures a distance, in a mode of its own.
- **Why it holds on a busy site:** a narrow digital filter (0.1 s, 10 Hz wide) on each tone, so
  the meters', inverters' and LEDs' signals beside a tracer fall away; with Popov, frames it
  cannot misread; the voltage and the current at once.
- **Iljič's own board in a body of its own:** the plate into an LMP7721, the coil into a
  THS4551, both into an ADS127L14, each on two channels, read by the STM32H723 — flat from 50 Hz
  to ~130 kHz for the cables, higher for the discharges
  ([`../iljic/README.md`](../iljic/README.md); [`WHY.md`](WHY.md#iljič)). The PSRAM for the
  discharges' snippets is left off ([`WHY.md`](WHY.md#the-tool-and-its-supply)).
- **At the tip, from the front:** the plate's comb; the ferrite's end just behind it — Ariadné's
  rod, Ø10 × 80–100 mm, along the body (it takes ~12 cm) — its axis square to the wall — a sharp
  null over the cable, its phase telling the side; a small board at the ferrite's back end with the
  LMP7721, the THS4551 and the converter; then the H723. The display and the H7A3 at the back, away
  from the ferrite's end.
- **Two processors, the work cut in two** ([`WHY.md`](WHY.md#the-processors)). **Iljič's STM32H723
  measures and does nothing else:** the plate and the coil into its converter, the filters,
  Popov's frames, the sums, the calibration. **An STM32H7A3 does all the rest:** the display
  and its backlight, the camera, the records, USB, the buttons, the radios, the sound, the
  power chip and the charge state, the sensors, the rangefinder, the LEDs.
- **The link between the two processors is a UART of four lines**
  ([`WHY.md`](WHY.md#the-processors)): the data each way — the readings and the spectrum one way,
  the commands the other — and the H723's reset and its BOOT0 on the H7A3's pins. On the H723 PA9
  and PA10, the pair a head talks to the Báze on ([`../baze/HARDWARE.md`](../baze/HARDWARE.md)); on
  the H7A3 USART3, PD8 and PD9 (DS13195 Rev 8, Table 7); a level translator between the H7A3's 2.0 V
  and the H723's 1.8 V (below). **Every frame numbered and closed by a CRC-32** from the processors'
  own units (DS13313 Rev 5, 3.16; DS13195 Rev 8, 3.15): a lost or broken one is seen and counted, a
  command is answered, and when the H723 falls silent the H7A3 says so on the display and restarts
  it; no old reading is shown as a live one. What crosses it fills a part of the line
  (`calc/link.out`): the UARTs carry 10 Mbit/s on the H7A3 and 17 Mbit/s on the H723 (3.36; 3.34).
  Through the same lines the H7A3 loads the H723's firmware, by the loader in its system memory
  (DS13313 Rev 5, 3.4).
- **The H723, run slow** — 29 mA at 144 MHz, 42.5 mA at 200 MHz, its peripherals off
  (ST DS13313 Rev 5, Table 21). **It may run to 550 MHz, its highest, on the same supply:**
  145 mA then, 220 mA with every peripheral on (Table 21: with the option CPU_FREQ_BOOST
  set, 520 MHz without) — the last over what its buck gives (`calc/power.out`); the supply
  wants 1.7 V at the least for it (Table 13). No operating system, on at once. Several tones at
  once are within it: four Popovs' twelve or sixteen tones on four channels take a small part
  of a third of its peak (`../popov/calc/popov.out`).
- **The STM32H7A3** (ST DS13195 Rev 8): to 280 MHz, 2 MB of flash, 1.18 MB of RAM beside
  192 KB of fast memory, a unit of its own that packs and unpacks JPEG, a camera port, two
  card ports, the display's bus. Its peripherals off, on its own linear regulator: 34 mA at
  160 MHz, 52 mA at 225 MHz, 69.5 mA at 280 MHz; 133.5 mA at 280 MHz with every peripheral
  on (Table 34). Its highest clock wants a supply of 1.71 V at the least (Table 24). No
  operating system, on at once.
- **The H7A3's pins stand on 2.0 V and the H723's on 1.8 V, each processor on a buck of its own,**
  and the cores with them: each core's regulator is fed from its processor's pins, inside the chip —
  neither package brings out a pin for it (DS13313 Rev 5 and DS13195 Rev 8, Table 7) — so the lower
  the pins stand, the less the cores take ([`WHY.md`](WHY.md#the-processors)). A buck holds its
  voltage within 5 % and starts at the voltage a resistor sets, 1.8 V and 2.0 V among them (PS v1.1,
  6.3, Tables 18 and 19). **2.0 V is the lowest that keeps the H7A3 at its highest clock:** 280 MHz
  wants 1.71 V (DS13195 Rev 8, Table 24), and 1.8 V less 5 % leaves nothing over it. **1.8 V is what
  the converter takes:** its IOVDD is 1.65–1.95 V and its inputs may stand no higher (SBASAM0B,
  5.3), so the H723 stands on one level with it, and keeps its 550 MHz down to 1.7 V (DS13313 Rev 5,
  Table 13). **On the 2.0 V, straight on the pins:** the camera's lines, the display's lines, the
  power chip's, the two LED drivers', the SHT45. **On the H723's buck:** the H723, the converter's
  IOVDD and the oscillator that clocks it, nothing else; the buck held in its PWM mode, whose ripple
  is 5 mVpp against 50 in the other (PS v1.1, 6.3.3, 6.3.6). **The SD NAND, 3.3 V on six fast lines,
  hangs on the H7A3's ten pins with a supply of their own,** held at 3.3 V — PB8, PB9, PD6, PD7,
  PG9–PG14; that supply may stand above the pins' (DS13195 Rev 8, 3.5.1, Table 7): on six of them,
  its second card port; four are free. Those pins come out on the LQFP144, so **the H7A3 is the
  LQFP144,** 112 pins for use, 20 × 20 mm (Table 1). **What else wants 3.3 V is switched off between
  its uses and stands behind a level translator, a TI SN74AVC4T774:** one each for the radio, the
  ESP32 and the rangefinder. **A fourth stands between the processors,** for the data each way and
  the H723's BOOT0; the reset needs none, the H7A3's pin only pulling it down and the H723 pulling
  it up to its own level. Four lines in each, every line's direction set by a pin of its own, tied
  for good; 1.1–3.6 V on either side; and with either side's supply at ground both sides let their
  lines go, so a part switched off is not fed through them (SCES693I, the description). The analog
  sides and the USB's pin stay on 3.3 V: once the pins' supply is up, the other supplies are
  independent of it (DS13313 Rev 5 and DS13195 Rev 8, the supplies' description).
- **No memory outside the processors for the computing:** the filters run on the stream and
  the display holds its own picture. **The records on an SD NAND, CS CSNP1GCR01-BOW,**
  1 Gbit, on the H7A3's second card port, four data lines ([`WHY.md`](WHY.md#the-records)): it
  answers as an SD card, so the same firmware serves it or a card, and its bad blocks and
  error correction are its own. LGA-8, 8 × 6 × 0.75 mm; 2.7–3.6 V; 25 mA at the most writing;
  −30…+85 °C (datasheet V1.1: 1.1, 1.2, 4). **A folder for
  each measurement:** the CSV file, a line a reading, and the picture if one was taken — or
  the picture alone — in a card's file system. They leave over USB or over Wi-Fi.
  The calibration in the H723's own flash.
- **The display: Focus LCDs E35RM-I-XS800-N — 3.5", IPS, 480 × 320, on its 4-wire SPI, no
  graphics system in the processor** — plain routines for text, lines and bars; the display
  holds the picture and takes only what changed. It shows the signal, the levels, the rough
  spectrum and the basic diagnostics. 320 × 240 is too little; a finer picture only has its
  letters made larger ([`WHY.md`](WHY.md#the-display)). Its figures stand below, *The
  display*.
- **The backlight on a driver of its own, an ADI ADP8866:** each of the panel's eight LEDs on a
  current sink of its own, set over I2C, so that the eight share alike; the anode from the system
  rail. The current itself is set, never chopped. While the rail stands above the LEDs' voltage
  nothing switches, and **the tail and the LEDs carry DC alone,** no antenna beside the plate and
  the coil. Below it the firmware chooses: the driver's pump holds the full brightness to the cell's
  end, or it is held still and the backlight fades ([`WHY.md`](WHY.md#the-backlight-and-the-light)).
  Its circuit stands below, *The backlight's driver*. **Set by hand or by the light around:** a
  light sensor, and a curve the user shifts.
- **The controls as the Báze's, with fewer buttons:** four beside the display, ▲ ▼ OK ESC —
  snap domes under the front foil, each a contact on the H7A3's own pin
  ([`../baze/WHY.md`](../baze/WHY.md)) — a short and a long press, the same order of the menu
  (`../baze/SETTINGS.md`). They serve the settings; the measuring runs by itself. **The power
  key,** a button to ground on the nPM1300's SHPHLD: it brings the tool out of its ship mode
  (PS v1.1, 7.4); with the tool on, a short press saves the reading and a long one switches
  off. **No touch panel** ([`WHY.md`](WHY.md#the-display)).
- **The sound: Matjugalnik** — a piezo beeper and Bluetooth headphones, the pitch and the rhythm
  following the signal. No speaker
  ([`../baze/WHY.md`](../baze/WHY.md#the-heads-and-their-port)).
- **Two wide white LEDs at the tip, one each side of the camera's lens,** light the place
  and the picture: their beam as wide as the camera's view, each on a current source of its
  own in the light's driver, a TI LM3645, low as a torch and high for the magnifier or a
  picture, raised and lowered level by level. Never chopped, and no flash: they stand
  beside the plate and the coil ([`WHY.md`](WHY.md#the-backlight-and-the-light)). Its circuit
  stands below, *The light's driver*.
- **The radio, 869.4–869.65 MHz:** the Báze's module, a RAK3172-T, switched off unless asked
  for. On its level translator, all four lines of it: a UART, the module's UART2, and its
  RST and BOOT0. Its maker's newer firmware goes over the UART, the module entering its
  loader on a command; the RST and the BOOT0 let the H7A3 load a module that answers no
  more, or another firmware, by the loader in its chip (RAKwireless, *RAK3172 WisDuo
  Module Firmware Update*; [`WHY.md`](WHY.md#loading-and-debugging)).
- **Bluetooth and Wi-Fi: the Báze's module, an Espressif ESP32-S31-WROOM-1 — the one with
  its own antenna — and pads for an ESP32-MINI-1 as well, one of the two fitted**
  ([`WHY.md`](WHY.md#the-radio-module)); switched off unless used. The headphones want the classic
  Bluetooth, which either carries whole in itself; the commands to it on a UART through
  its level translator. The translator's four lines: the UART of the module's loader, its
  EN and its boot pin — on the MINI-1 TXD0, RXD0 and IO0 (datasheet v1.8, 3.2, 4), on the
  S31 to read in its chip's sheet — so the H7A3 loads its firmware too. Its supply
  3.0–3.6 V, able to give 0.5 A (the MINI-1's sheet, 6.2; the S31's peaks reach 375 mA,
  its datasheet, pre-release v0.5, Table 6-4).
  **The sound in the plainest way:** the H7A3 sends the tone's pitch and rhythm down the
  UART as commands, and the module makes the tone itself for the headphones; no sound
  crosses the UART, and there is no I2S. The beeper is the H7A3's own, on its timer; it
  beeps at switching on and off too. The headphones' delay is not chased.
  Speech quality, no music quality, at the lowest power that holds the link to headphones
  an arm away.
- **USB-C:** the H7A3's own USB for the data; the charging through the same connector.
- **The SHT45** on the H7A3's I2C: the air's humidity and temperature, kept beside the
  plate's reading; the measuring does not use them.
- **A laser rangefinder,** on a UART through its level translator, switched off outside its
  mode: a small module that runs from 3.3 V, one of those in *The rangefinder — the candidates*. The
  Báze's own, a Meskernel LDL-S, wants 3.5–4.2 V; the LDL-T is its relative for 3.3 V.
- **A small camera at the tip, between the two LEDs,** for two things only: the magnifier,
  and a picture kept with the reading. **Not while measuring:** the tool is led by eye, and
  the camera and the raised light come on when the place it has been put to is to be
  looked at or kept ([`WHY.md`](WHY.md#the-camera)). **It focuses by itself,**
  from close up to far away, and a part of its picture shown point for point is the
  magnifier. The kept picture stays small, a megapixel or so. It packs the picture itself,
  so the processor only stores the file ([`WHY.md`](WHY.md#the-camera)). **No microphone, no
  video.**
- **No galvanic isolation:** it touches nothing and runs from its cell; an insulating layer over
  the plate and the coil.

## The supply — one Li-pol cell

| part | job |
|---|---|
| **Nordic nPM1300** (PS v1.1) | the charger, 32–800 mA; the switch between USB and the cell; off in its ship mode; the cell's voltage, current and temperature for the charge state. Into the system rail up to 1 A from the cell (6.2.11, Table 16; the limit itself typically 1.46 A) or 1.5 A from USB |
| a buck-boost, **TI TPS63020** (SLVS916I) | 3.3 V from the system rail, 2 A of it from an input over 2.5 V, for what wants it: the analog sides, the display, the SD NAND, the radio, the ESP32, the rangefinder, the camera's focusing coil, the USB's pin, the H7A3's ten pins |
| the backlight's driver, **ADI ADP8866** (data sheet Rev. B) | the display's backlight, from the system rail: a current sink for each of the eight LEDs, set over I2C; the rail straight through while it stands above the LEDs' voltage; below it pumped to one and a half times at 1 MHz, or held still |
| the light's driver, **TI LM3645** (SNVSCV4) | the tip's two LEDs, from the system rail: a current source each, set over I2C; the rail straight through while it stands above the LEDs' voltage, lifted at 2 or 4 MHz below it |
| the nPM1300's first buck (200 mA; PS v1.1, 6.3) | 1.8 V, started by 47 kΩ on its setting pin (Table 18), for the H723 — its pins and, inside the chip, its core's regulator — for the converter's IOVDD and its oscillator, and the near side of the link's translator |
| the nPM1300's second buck (200 mA; 6.3) | 2.0 V, started by 10 kΩ on its setting pin (Table 19), for the H7A3 — its pins and, inside the chip, its core's regulator — and for what hangs on those pins: the camera's lines and through them its core, the display's lines, the power chip's lines, the LED drivers', the SHT45, the translators' near sides |
| four level translators, **TI SN74AVC4T774** (SCES693I) | the radio's four lines, the ESP32's four and the rangefinder's, between the H7A3's 2.0 V and their 3.3 V; the link's three, between the H7A3's 2.0 V and the H723's 1.8 V |
| the nPM1300's two LDOs (50 mA each, 1.0–3.3 V in steps of 100 mV, set over I2C; 6.4, Table 24) | one for the camera's analog side: 2.8 V, 40 mA at the most (OV5640, datasheet v2.03, table 8-3), on and off with the camera; the other free |

**The charge state** is worked out in the H7A3 by Nordic's fuel-gauge library from the nPM1300's
measurements. **The cell gives the system rail 1 A** — the most the nPM1300's sheet advises
at the high setting of its discharge limit (PS v1.1, 6.2.11, Table 16). The limiter itself
stands at 1460 mA, typical (6.2.12); a load over it drops the system rail and resets the
nPM1300. The tool is counted against the 1 A. **What each part takes,** the sums against the
1 A and the hours on a cell: `calc/power.py`, its output `calc/power.out`.

**The worst cases are computed, and the firmware is written so that they never come**
(`calc/power.out`, *the worst cases*; [`WHY.md`](WHY.md#the-tool-and-its-supply)):

- **The two radios send in turn,** never at once: the radio's frames are short and few, and
  even at the band's whole duty they add little to the average.
- **The camera and the raised light are on only for the magnifier or a picture;** the
  measuring stands then, the radio does not send and the rangefinder waits, and the
  reading kept with a picture is the last one taken before.
- **The ESP32 is held off** unless headphones or a phone are joined.
- **Of the ESP32's ways the one that takes least** for the job: Bluetooth before Wi-Fi.
- **Wi-Fi only when switched on by hand, the work done:** the tool joins a network it knows
  and serves its folders as pages to a browser. It looks for no network, sends nothing and
  updates nothing by itself.
- **The camera on only for the aiming and the picture.**

## The H7A3's pins

Each pin and its function is read out of the processor's sheet and checked by a script
(`calc/pins.py`, its print `calc/pins.out`): ST DS13195 Rev 8, Table 7 in the LQFP144's
column and Tables 8–17. In brackets the package's pin. 67 pins are used or kept, 45 are free.

| for | the H7A3's pins | notes |
|---|---|---|
| the link to the H723 | PD8 (77) USART3_TX, PD9 (78) USART3_RX, AF7; PD10 (79) to its NRST, open drain; PD11 (80) to its BOOT0 | the data and BOOT0 through the link's translator; NRST straight, pulled up inside the H723 |
| the camera's port | its eight data lines on PC6–PC9 (96–99) DCMI_D0–D3, PC11 (112) DCMI_D4, PD3 (117) DCMI_D5, PE5 (4) DCMI_D6, PE6 (5) DCMI_D7; its PCLK on PA6 (42) DCMI_PIXCLK, its HREF on PA4 (40) DCMI_HSYNC, its VSYNC on PB7 (137) DCMI_VSYNC; all AF13 | the package has no other pin for the pixel clock and the line signal; D6 and D7 have only PB8 and PB9 besides, which stand on 3.3 V |
| the camera's clock, XVCLK | PA8 (100): MCO1, AF0, or the timer's TIM1_CH1, AF1 | which of the two, with the clocks |
| the camera's I2C, SIOC and SIOD | PD12 (81) I2C4_SCL, PD13 (82) I2C4_SDA, AF4 | a bus of its own |
| the camera's RESETB, its PWDN, the switch of its coil's 3.3 V | PD14 (85), PD15 (86), PG2 (87) | |
| the display | PE11 (64) SPI4_SS to its CS, PE12 (65) SPI4_SCK to its SCL, PE14 (67) SPI4_MOSI to its SDA, PE13 (66) SPI4_MISO from its SDO, AF5; PE15 (68) to its RS; PE10 (63) to its reset | |
| the SD NAND | PD6 (122) SDMMC2_CK, PD7 (123) SDMMC2_CMD, PG9 (124) SDMMC2_D0, PG10 (125) SDMMC2_D1, AF11; PG11 (126) SDMMC2_D2, PG12 (127) SDMMC2_D3, AF10 | on the ten pins' 3.3 V |
| the radio | PD1 (115) UART4_TX, PD0 (114) UART4_RX, AF8; PD4 (118) to its RST; PD5 (119) to its BOOT0; PC10 (111) to its supply's switch | the first four through its translator |
| the ESP32 | PA2 (36) USART2_TX and PA3 (37) USART2_RX, AF7, to the UART of its loader; PA0 (34) to its EN; PA1 (35) to its boot pin; PG0 (56) to its supply's switch | the first four through its translator |
| the rangefinder | PE1 (142) UART8_TX, PE0 (141) UART8_RX, AF8; PE2 (1) to its switch-off line, if its module has one; PE3 (2) to its supply's switch | the first three through its translator |
| USB | PA11 (103) OTG_HS_DM, PA12 (104) OTG_HS_DP (Table 7) | PA9 (101), OTG_HS_VBUS, and PA10 (102) carry nothing else |
| the I2C | PB10 (69) I2C2_SCL, PB11 (70) I2C2_SDA, AF4 | the power chip, the ADP8866, the LM3645, the SHT45, the light sensor |
| the power chip's interrupt | PB12 (73) | from a GPIO of the nPM1300 set as its interrupt output (PS v1.1, 6.6) |
| the ADP8866's reset, the LM3645's EN | PB13 (74), PB14 (75) | |
| the buttons | PG3 (88) ▲, PG4 (89) ▼, PG5 (90) OK, PG6 (91) ESC | |
| BOOT0 (138) | a button of its own to the pins' 2.0 V, a resistor to ground | sunk behind a hole in the body, pressed with a pin |
| the beeper | PB5 (135) TIM3_CH2, AF2 | PB4 (134) beside it, TIM3_CH1, free for a second line |
| the debug pads | PA13 (105) SWDIO, PA14 (109) SWCLK, PB3 (133) SWO, NRST (25) | |
| kept for crystals | PH0 (23), PH1 (24); PC14 (8), PC15 (9) | the clocks are open |

- **Only the SD NAND stands on the ten pins held at 3.3 V;** PB8, PB9, PG13 and PG14 are
  free there. All else is on the pins' 2.0 V, the radio, the ESP32 and the rangefinder
  behind their translators.
- **The camera's I2C is a bus of its own:** the other bus works while the tool measures,
  and it does not run 20 cm down the wand to the plate and the coil; the camera's is
  silent then ([`WHY.md`](WHY.md#the-camera)).
- **The camera's port takes two of the three pins the DAC comes out on,** PA4 and PA6.
  PA5 stays free, and every pin of the two amplifiers: PA7, PB0, PC4, PC5; PE7, PE8, PE9,
  PG1 (Table 7).
- **PA9 and PA10 have the USB pins' structure,** their USB side on the USB's 3.3 V (FT_u,
  the legend to Table 7): nothing on 2.0 V is put there. PA9 is the USB's VBUS input,
  kept until the loader's needs are read (ST AN2606).
- **The supplies' switches** — the radio's, the ESP32's, the rangefinder's, the one of the
  camera's coil — are not chosen; each has its pin. **A translator's enable, OE, wants no
  pin of its own** if its far side is fed from its part's switched supply: with that
  supply at ground the translator lets both sides go (SCES693I, the description). To
  settle when drawn, with the resistors that hold each switch off and each line at its
  level while the H7A3's pins are still analog after a reset (DS13195 Rev 8, 3.8).
- **Each processor's debug port comes out on Tag-Connect TC2030 pads inside the body, as on a head**
  ([`../netopyr/HARDWARE.md`](../netopyr/HARDWARE.md)): six pads, no part soldered, one cable for
  the heads and for Malčik ([`WHY.md`](WHY.md#loading-and-debugging)). Pad 1 the processor's own
  level, 2.0 V or 1.8 V, 2 SWDIO, 3 NRST, 4 SWCLK, 5 ground, 6 SWO (Tag-Connect, *TC2030-CTX*
  sheet); on the H723 the same pins as on a head.
- **The probe has to take a target of 2.0 V and of 1.8 V.** ST gives its STLINK-V3MINIE for 1.65–3.6
  V (its product page and UM2910, as a search quotes them; not read here).
- **The H7A3's BOOT0 has a button of its own, sunk behind a small hole in the body and pressed with
  a pin** ([`WHY.md`](WHY.md#loading-and-debugging)): it closes to the pins' 2.0 V, and a resistor
  pulls BOOT0 low. Held while the tool is switched on, it starts the loader in the system memory,
  and the closed tool is loaded over USB; nothing pressed by chance does that. The pin is read at a
  start only (DS13195 Rev 8, 3.4) and takes 0.94 V and more for a high at 2.0 V (0.17 VDD + 0.6 V,
  Table 65). With the tool on, the power key held 10 s makes that start: the power chip cycles the
  supply (PS v1.1, 7.4.2.7). The loader's USB wants its 3.3 V (3.0–3.6 V, Table 22) before any
  firmware runs: the 3.3 V converter starts with the tool, by itself.

## Open

- **The filter before the converter's IOVDD and its oscillator** on the H723's buck: with the
  drawing.
- **The link's speed,** set in software, on the board, by what the receivers hear: the link is the
  one digital line on the measuring side, and a faster one is on for a shorter time and leaves less
  of itself inside the measured band (an estimate, `calc/link.out`); slow edges, a resistor at each
  source, the translator at the H7A3's end, the lines away from the plate and the coil. **Its
  frames' form.** The loader's pins and rate by ST AN2606, from memory: to cite.
- **The two processors:** both clocks, by the work, each inside its buck's 200 mA
  (`calc/power.out`). The H723 at 550 MHz takes 145 mA typical with its peripherals off and
  270 mA at the most at 85 °C (DS13313 Rev 5, Table 21); the measuring needs a far lower
  clock. The H7A3 at its highest with every peripheral on leaves no room for the camera's
  core (below). **The H723 when nothing is measured:** asleep, not switched off by its buck —
  its analog side stands on 3.3 V, which may not stand over a supply that is down (DS13313
  Rev 5, the supplies' description).
- **The H7A3's pins on 2.0 V:** under 2.7 V its outputs carry 66 MHz into 30 pF, and 90 MHz
  in the low-voltage mode its sheet gives for there; its camera port takes 80 MHz and its
  SPI4–SPI6 38 MHz at the least (DS13195 Rev 8, Tables 68, 69, 109, 118) — over the
  camera's 48 MHz, its 24 MHz clock and the display's 15 MHz. The display's controller
  gives its timing with 1.8 V on its lines (Sitronix ST7796S, V1.0). To cite: the SHT45's
  and the light sensor's supply. To check when drawn: the beeper's drive from a pin on
  2.0 V; the radio's RST driven by a translator's output, which pulls both ways.
- **The camera's core on the H7A3's buck:** the camera's own regulator feeds it from the
  lines' supply, 140 mA at the most (OV5640, datasheet v2.03, table 8-3). With the H7A3 at
  160 MHz the buck's 200 mA hold it; at the H7A3's highest, every peripheral on, they do
  not (`calc/power.out`). Else the core's 1.5 V from outside: to settle with the module.
- **The S31 is new:** its module's sheet is a pre-release, Espressif's framework builds
  for it as a preview, and a report stands of its music-profile source not joining some
  sinks (Espressif's `esp-idf`, issue 19130). The headphones are tried on it before it
  is taken; else the MINI-1 goes on its pads. The S31's boot pin and loader UART, and
  its antenna's clear space on the board, to read.
- **The firmware of each part** ([`WHY.md`](WHY.md#loading-and-debugging)). The H7A3's own: by the
  loader in its system memory, over USB (DS13195 Rev 8, 3.4), its BOOT0 on a sunk button
  (above, *The H7A3's pins*); the loader's own pins and clock by ST AN2606, to read. **A
  loader of our own** that writes BOOT on the display and waits for the USB, entered by
  a combination of buttons or from the menu, the tool switched off when nothing comes:
  open, software alone. **The parts through the H7A3 as a passage** — its USB a serial
  port joined to the chosen part's UART, that part's reset and boot lines driven, the
  usual program on a computer loading the H723, the radio or the ESP32: proposed, to try
  with those programs. The radio's: RAKwireless publishes it. The ESP32's: written
  here on Espressif's framework; Espressif's ready AT firmware for the module is not
  known to carry the sound. The camera's: the OV5640 focuses by a program of up to 4 KB
  that the H7A3 writes into it over the I2C at each start (datasheet v2.03, 6.3) — the
  file to ask for with the module. The rangefinder's: none known to be published.
- **The fuel-gauge library on the H7A3:** Nordic names hosts with a Cortex-M3, M4 or M33 that
  are not its own and shows an STM32F401; the H7A3 is a Cortex-M7. To build it, and to read
  its licence.
- **The start's order:** the 3.3 V not before either processor's buck: while a
  processor's supply is under 1 V, its analog side and the USB's pin may stand no more than
  0.3 V over it (DS13313 Rev 5 and DS13195 Rev 8, the supplies' description). How the 3.3 V
  converter is held until both bucks are up, when drawn.
- **The power budget** (`calc/power.out`) is for orientation: the built tool and its
  tuned firmware decide. At the working clocks every case on Bluetooth
  holds under the 1 A on an empty cell — both radios sending and the rangefinder on, all at
  once. The magnifier or a picture, the camera on and the light raised, holds with the
  ESP32 held off; with Bluetooth sending it passes the 1 A, by about what the focusing
  coil takes when it takes all its driver can sink, 100 mA (OV5640, datasheet v2.03,
  3.3): to settle by the camera module's own coil, or the headphones silent for the
  picture. With both processors at
  their highest and every peripheral on, Bluetooth with the rangefinder on holds only
  while the radio and the ESP32 send in turn, and the magnifier not at all: the clocks to
  settle by the work, the firmware holding them inside the budget. The backlight's pump
  is counted as running; held still, each case takes less. Wi-Fi's worst rows never
  come, the work done then. Bluetooth is counted sending at 0 dBm, 170 mA; the S31 takes
  120 mA at −18.5 dBm and 255 mA at 11 dBm (its sheet, Table 6-6). Not in the sheets: the
  camera module's coil; the LEDs' two currents, set here. Its estimates — the chains'
  losses, the amplifiers, the beeper — to replace by the parts' figures or a measurement.
- **Bluetooth's sound:** the hands-free profile, the ESP32 as its gateway (CVSD or mSBC), or
  the music profile at its lowest rate — which takes less, to measure. On the MINI-1 the
  power is set between −12 and +9 dBm (Espressif's ESP-IDF Programming Guide, the ESP32:
  *HFP AG API*, *Controller & HCI*); the S31's range to read. For the ESP32 Espressif
  gives the music profile's averages, 101–103 mA playing and 20–43 mA joined and silent
  (ESP-FAQ, *Classic Bluetooth*, the operating current: 160 MHz, sniff interval
  33.75 ms) — well under the sending peak the budget counts all the time. Nothing there
  for the hands-free profile, and nothing yet for the S31.
- **The SD NAND's size,** 1 Gbit or a larger one of its family on the same lands: 4 Gbit in
  the same 8 × 6 mm (CSNP4GCR01-DPW, V1.0), 16 Gbit and 32 Gbit in 8 × 6.2 mm
  (CSNP16GCR01-AOW, V1.1; CSNP32GCR01-BOW, V1.0) — the same eight pads, 7 mm between their
  rows; the 32 Gbit part's drawing has one pad more in the middle of a side, which its pin
  table gives no use: no copper under it. 64 Gbit has a larger body (LCSC's page). A picture
  of 5 megapixels is about a megabyte. Writing in a row (the sheets, 3): 17–19 MB/s for the
  4 Gbit part, 17–22 MB/s for the 16 Gbit part; the 1 Gbit part's sheet gives none. Working
  temperature (the sheets, 3): 1 Gbit −30 to 85 °C, 4 Gbit −40 to 85 °C, 16 Gbit −25 to
  85 °C, 32 Gbit to 70 °C only, its lower end printed as "−0°". **The records:** the CSV's
  columns; over USB the tool seen as a disk; how the files pass from the H7A3 to the ESP32
  for the pages, and how fast.
- **The camera:** not chosen; the candidates stand below. Its pins on the H7A3's camera
  port, with the others when drawn; **its lines on the 2.0 V of the pins,** inside the
  1.71–3.0 V they take (OV5640, datasheet v2.03, table 8-3); 2.8 V for its analog side,
  which takes 2.6–3.0 V and nothing lower, from one of the power chip's own regulators —
  its drop-out on an empty cell to read (PS v1.1, Figure 39); **its focusing coil on
  3.3 V through a switch, on with the camera** — the coil has a contact of its own and
  the sensor sinks up to 100 mA through it (3.3), too much for that regulator and not
  wanted on the analog side; its core from its own regulator, as OmniVision prefers for
  lines on 1.8 V (the same sheet, 2.7), half a volt dropped in it at 110–140 mA. **A bare
  module, the lines' supply on a contact of its own:** a board with one supply of 3.3 V
  brings none out. Its lens and its place between the LEDs; the picture's size; how the
  magnifier's moving picture reaches the display.
- **The camera's cable, 20 cm at the least, and the tip narrow**: nothing at
  the tip but the module's head — no connector and no board there; the module's own flex
  runs down the wand to its connector at the H7A3. Bare modules carry a flex of a few
  centimetres; one that focuses, on 24 contacts, with a flex of 15 cm is on sale (a
  marketplace's listing, no sheet), and makers list the flex as made to order (Sincere
  First, Sinoseen): 20 cm to ask for, with the module's sheet — the question is
  ready. That such a length carries a parallel camera: OpenMV sells a 20 cm
  extension for its cameras, the OV5640 among them, and warns that two in a row do not
  work (its shop's page, as a search quotes it). The sensor's outputs drive in four
  strengths, set by a register (OV5640, datasheet v2.03, 0x302C); the pixel clock low,
  by the picture's size and rate.
- **The light sensor:** not chosen. One on the I2C beside the SHT45 takes no pin; a
  photoresistor wants a pin of the converter, and one of cadmium sulphide is shut out by
  RoHS (from memory, to cite).
- **The parts not chosen:** the rangefinder, its size and current; the cell, its size by the
  hours in `calc/power.out`.
- **The light:** the LEDs' part, by a wide search; their two currents and how far they light
  a picture, by the part's sheet and the camera's lens — an estimate from no sheet stands in
  `calc/light.out`.
- **The rangefinder's module:** it wants ±2 mm or better and a reading without a wait, a
  maker's datasheet, a visible red dot, a fair price and a small body. Not chosen; the
  candidates stand below, *The rangefinder — the candidates*.
- **The backlight's driver** (`calc/backlight.out`): when the firmware lets its pump run
  and when it holds it still — what the receivers hear of the pump's 1 MHz and of its going
  on and off, against a backlight that fades on a low cell; whether the tail wants a bead
  and a capacitor. **Its address** beside the others on the I2C, when drawn.
- **The light's driver** (`calc/lightdriver.out`): which of its two frequencies, beside the
  3.3 V converter's 2.4 MHz, so that their difference stays out of Iljič's band; what the
  receivers hear where it goes over from passing the rail to lifting it. **Its body, with
  the board's maker:** balls at a fine pitch, drawn on the top layer. **Its address,** when
  drawn.
- **The display's noise at the tip,** to measure: the backlight at every brightness and the
  panel's line rate.
  **The ST7796SI's own sheet:** not read; the figures of the controller are the ST7796S's.
  **The tail's connector,** by the drawing, when drawn.
- **The domes:** their size, force and maker, with the Báze's; and their place: the display is
  2.5 mm thick, so domes on the board behind it stand too deep under the foil. A small board of
  their own under the foil, as the Báze has, or the display let into the board.
- **The spectrum's screen:** a 1024-point transform of the stream ten times a second stands in
  the sums (`../popov/calc/popov.out`) and fits the H723's own memory many times over; the
  low end, where the mains' harmonics stand 50 Hz apart, wants a finer one on a slowed stream.
  The axis and what is marked on it, with the screens.
- **The insulation over the plate and the coil:** its thickness and test voltage by the standard
  for such testers, to find.
- **Measuring while it charges:** the adapter's noise on the plate, to try; forbidden if it
  shows.
- **Another maker's pair of tied frequencies:** both tones are measured at once and the
  current's direction lies in their phases; the pairs and their rule to read off the makers'
  data or a transmitter.
- **The body:** a wand, the plate and the coil at its tip. **The screens.** The H723's
  pins, against its sheet when drawn; the H7A3's stand above, *The H7A3's pins*.

## The rangefinder — the candidates

All measure by the phase of a red laser of class 2, on a UART at 3.3 V levels. The modules that
time an infrared pulse give centimetres and no dot, and are left.

| module | range, accuracy, rate | supply | board, weight | papers | where, price |
|---|---|---|---|---|---|
| **Meskernel LDL-T** | 0.03–100 m at the most on a full reflector; ±(1 mm + D/10000) on a target of 0.2–1.0 in 1 klx, so ±2 mm at 10 m and ±3 mm at 20 m; 5, 30 or 100 Hz to 10 m; a single reading 0.3–4 s; 610–690 nm | 2.5–3.6 V (a version for 3.5–4.2 V); under 100 mA measuring, 15 mA standing by, 4 µA shut down | 27.87 × 17.03 × 7.01 mm, 3 g; −10 to +50 °C | the maker's table of parameters, a picture of it; the maker's page gives 16.57 mm, 2 g, 30 Hz, 80 m and ±1 mm; its user manual with the commands to get | not found |
| **Benewake TF40**, TF40-S | 0.04–40 m on a 90 % target, 0.04–20 m on 10 %; ±2 mm; 5 Hz; 635 nm | 3.3 V, 180 mA at the most | TF40-S 31 × 59 × 13 mm, 10 g; the TF40 without the S: to check | the maker's specification, datasheet and user manual are public at its distributors; not fetched here, the figures as a search quotes them | one shop about $140, on back order |
| **MyAntenna L1-40** | 0.03–40 m; repeats to ±1 mm, resolution 0.1 mm; the accuracy line is misprinted (±(1 mm + D × 5 %)), to clear; 10 or 20 Hz; 650 nm | 5 V, or 3.5–4.2 V with its protection diode bridged; 0.5 W at 20 Hz, under 0.2 W standing by; a pin to switch it off | 54.35 × 36.61 × 14.3 mm, 15.8 g; −10 to +50 °C, a version to −20 °C | the maker's manual v1.2, 51 pages, with the whole protocol, read | LCSC C22467667, about $66 a piece, 3 in stock (3 Dec 2026) |
| **JRT M703A,** the same figures as the Meskernel LDK-40 | 0.03–40 m; JRT says ±1 mm, Meskernel's own table ±(3 mm + D/10000), the sellers ±2 mm; 3–8 Hz | 2.0–3.3 V | 45 × 25 × 12 mm, 10 g; 0 to 40 °C | the makers' pages only; the specification on request | one reseller about $167; the makers' own price not found |
| **JRT U85,** the Meskernel LDL | 0.03–10, 20 or 40 m; the same two accuracies; 3–20 Hz | 2.5–3.6 V, under 120 mA | 42 × 17 × 7 mm, 4 g; 0 to 40 °C | the makers' pages only | not found |
| **DFRobot SEN0366** | 0.05–80 m indoors; ±1.0 mm as a standard deviation; 0.05–1 s a reading | 3.3–5 V | 48 × 42 × 18 mm, about 60 g | its wiki, with the protocol | Digi-Key |

Left for ±3 mm: Wiseome iPin DRB and DRC, Egismos. The makers' pages: jrt-measure.com,
meskernel.net, wiki.dfrobot.com/SEN0366, lcsc.com.

## The camera — the candidates

Searched wide for a small camera that packs the picture itself (JPEG); not chosen.

- **OmniVision OV2640** (datasheet v1.6, 28 Feb 2006): 1600 × 1200 at the most, smaller
  pictures by its own scaler, 800 × 600 at 30 pictures a second; **it packs the picture
  itself (JPEG)** and gives it on eight lines; 140 mW while packing, 600 µA standing by; the
  core 1.2 V, the analog part 2.5–3.0 V, the lines 1.7–3.3 V; −30…+70 °C. As a module, the
  sensor (5.725 × 6.285 mm, the same sheet) under a lens holder of about 8 × 8 mm, on a
  flex with 24 contacts at 0.5 mm: 21 × 12.5 × 5.85 mm over all (Arducam M0031, the maker's
  page), or with a flex of 75 mm (a seller's page); sold by many makers and shops. No
  drawing with its dimensions was found. On the H7A3's camera port, which takes packed
  data as it comes (DS13195 Rev 8, 3.27): eight data lines, three timing lines, a clock to
  the camera, two control lines, the I2C shared.
- **OmniVision OV3660** (product brief v1.2, February 2011): 2048 × 1536, packs the picture;
  the core from its own regulator, the analog part 2.6–3.0 V, the lines 1.8 or 2.8 V; 98 mA
  working, 20 µA standing by; −20…+70 °C; for a module of 6.5 × 6.5 mm, under 6 mm high —
  the smallest of the three. Seeed writes that it is out of stock and fits the OV5640 in
  its place (its pages).
- **OmniVision OV5640** (datasheet v2.03, May 2011): 2592 × 1944, packs the picture; the
  core from its own regulator, the analog part 2.6–3.0 V, the lines 1.8 or 2.8 V; 140 mA
  working, 20 µA standing by; −30…+70 °C; for a module of 8.5 × 8.5 mm, under 6 mm high.
  Sold widely; it takes the most current of the three and runs warm — Seeed sells it with
  a heat sink. It drives a focusing coil in its module (features, 3.3) and gives any part
  of its picture (4.2). **The candidate, in a bare module that focuses by itself.** A bare
  module brings the lines' supply out on a contact of its own (Seeed OV5640-8225N-120, its
  specification: 24 contacts, the eleventh; that one does not focus). Arducam's OV5640D AF
  is a board: one supply of 3.3 V, no contact for the lines' supply, the coil's supply of
  2.8–3.3 V on a pin of its own (datasheet Rev 1.0, 7) — not for lines on 2.0 V. **Bare
  modules that focus are sold on the same 24 contacts,** the motor's supply on the
  contact of the unused data bit D1 — 3.3 V on Adafruit's boards, which carry such
  modules with a 72° and a 120° lens (Adafruit, *OV5640 Camera Breakouts*, the pins). The
  sensor sinks the coil's current itself (3.3). **Its focusing program** is OmniVision's,
  written in at each start; its commands stand in *OV5640 Embedded Firmware User Guide —
  VCM AF Module*, v1.0. OmniVision's note on the module advises 1.8 V on the lines, the
  core from the sensor's own regulator, and the lines' supply up before the analog one
  (*OV5640 Auto Focus Camera Module Application Notes (with DVP Interface)*, R2.13, 2.1,
  2.2). Not found yet: a maker's sheet of such a module — how near it focuses, its size,
  the coil's current — and where the program's file is had: to ask a seller.
- **One connector for the three:** boards are sold that take the OV2640, the OV3660 or the
  OV5640 on one connector (Seeed's pages). The OV2640 alone wants its core's voltage from
  outside. The pin tables of the modules bought are to be compared when the connector is
  drawn, so that another fits if the first is no longer sold.
- **The lens sets how near a picture is sharp:** a module with a 3.6 mm lens, 56° × 43°,
  is sharp from 61 cm to infinity (Inventek INV-OV2640FF-2MP, datasheet Rev 1.2, 1.1); one
  with a 1.2 mm lens, 95° × 60°, from 20 cm (Sincere First SF4V2640BA-ESP-M12, the seller's
  page). The maker sets the focus for each variant — a small 120° module is sold set to
  3–4 cm (Sincere First SF4V2640FC02) — so the range is asked for with the module, not the
  angle alone.
- **Novatek NT99141:** 1280 × 720, packs the picture (the list of cameras Espressif's
  driver knows); its own sheet was not found, one seller seen.
- **OmniVision OVM7692** (product brief v1.9, April 2026): the sensor and its lens in one
  cube soldered like a part, about 3 mm a side (a distributor's figure, not read here);
  640 × 480 at 30 pictures a second; 2.6–3.0 V and 1.7–3.0 V. It does not pack the picture,
  and few sell it. Left.
- **Arducam Mega, 3 MP:** a camera with a processor of its own on four SPI lines, 8 MHz at
  the most; JPEG or plain pictures; one supply of 3.3 V, 56–136 mA; the board
  33 × 33 × 17 mm (the maker's pages). Few pins, too large beside the LED.
- **OmniVision OV5647** (datasheet, preliminary v1.0, November 2009): 2592 × 1944, the
  OV5640's supplies — the lines 1.7–3.0 V, the analog part 2.6–3.0 V, the core from its
  own regulator (key specifications, table 8-3); its currents not given yet. **It gives
  the raw picture only,** 8 or 10 bits a point (features): no packing, no colours ready
  for the display, its sizes by cropping and sub-sampling alone (table 2-1), and it
  drives no focusing coil. A raw picture of 5 megapixels is about 5 megabytes, over the
  H7A3's 1.4 megabytes of memory (DS13195 Rev 8, the features). Left: a sensor for a
  processor with a picture unit of its own.
- **Cameras that do not pack the picture** (GalaxyCore GC0308 and GC032A, OmniVision OV7670,
  SmartSens SC030IOT, the BF20A6): the H7A3 would pack it in its own unit (DS13195 Rev 8,
  3.30). Left: the candidate packs its picture itself and focuses.

## The backlight's driver

An ADI ADP8866 (data sheet Rev. B), from the system rail: a charge pump, and behind it nine
current sinks, each set over I2C.

- **The backlight:** the panel's anode on the driver's output; each of the eight cathodes
  on a sink of its own, with no resistor.
- **The eight share alike:** the sinks stand within 1.4 % of each other (Table 1).
- **The current itself is set, and nothing is chopped:** 128 levels, by the square of the
  code (Output Current Settings) — fine steps at the dark end. The eight are one group, set
  together by one register (LED Groups).
- **A sink's range is set to 19.2 mA** (Table 23): the eight together then stay under the
  panel's 160 mA at every code. The chip wakes in its 25 mA range, over the panel's figure
  at its top; the firmware sets the range before it lights the backlight. The panel's sheet
  gives no limit, only a shorter life above 160 mA (its specification rev. 1.0, 5.3). The
  levels and the lowest: `calc/backlight.out`.
- **The ninth sink is spare,** its pin open: the firmware takes it out of the group and
  leaves it off before it lights the backlight, or the pump would rise for it (LED Groups;
  Theory of Operation).
- **While the system rail stands above the LEDs' voltage nothing switches:** the rail passes
  straight to the anode, and what the LEDs do not need stays in the sinks as heat. **Below
  it the firmware chooses** (Tables 20, 21): the pump allowed — it makes one and a half
  times the rail, at 1 MHz (Table 1), takes one and a half times the LEDs' current, and the
  full brightness holds to the cell's end; or the pump held still — nothing switches, and
  the backlight fades with the cell. Twice the rail is never needed (`calc/backlight.out`)
  and is held off.
- **Under USB** the nPM1300 passes USB's voltage to the system rail, 5.5 V at the most (PS
  v1.1, 6.1.1, 6.1.2): the top of the driver's working input (Table 1); it bears 6 V
  (Table 2). The heat in the chip then stays far inside what it bears
  (`calc/backlight.out`; Tables 2, 3).
- **Raised and lowered by the chip itself,** over a time set up to 1.75 s (Automated
  Fade-In and Fade-Out).
- **Its reset pin on a pin of the H7A3,** with a resistor to ground: low, the chip stands
  by and the backlight is dark — so with the H7A3 in reset. Let go, it still stands by
  until it is set (Operating Modes).
- **Its interrupt pin** is not used, and left open (Table 4).
- **Its body: 20 leads on 4 × 4 mm,** the pad beneath to ground (Table 4): no balls.
- **The H7A3's pins:** the reset, and the I2C; the driver answers at 0x27 (I2C Programming
  and Digital Control) and reads a high from 1.55 V (Table 1). The H7A3's amplifiers
  are free, and one output of its DAC (*The H7A3's pins*).
- **Four capacitors of 1 µF** by its sheet: the input's, the output's and the pump's two
  (Applications Information); the driver away from the tip.

The levels, the rail it needs, what it takes from the cell and the heat: `calc/backlight.py`,
its output `calc/backlight.out`.

## The light's driver

A TI LM3645 (SNVSCV4), from the system rail: a converter, and behind it four current sources,
each set over I2C.

- **The tip's LEDs:** each on a source of its own, their cathodes to ground. The other two
  sources are spare.
- **The current itself is set, and nothing is chopped:** 256 levels a source, 1.41 mA apart,
  from 0.525 mA (6.4.2; 6.6, Dx_Torch), within ±10 % at the top (5.5). The two levels' codes:
  `calc/lightdriver.out`.
- **While the system rail stands above the LEDs' voltage nothing switches:** the rail passes
  straight to the sources, and what the LEDs do not need stays in the chip as heat
  (6.4.6.2). Below it the converter lifts the rail, at 2 or 4 MHz (5.7; 6.1).
- **Under USB** the nPM1300 passes USB's voltage to the system rail, 5.5 V at the most (PS
  v1.1, 6.1.1, 6.1.2); the driver's output limit stands above it, 5.55 V at the least (5.5,
  6.3.3.3). The heat in the chip then, both LEDs raised, stays inside what it bears
  (`calc/lightdriver.out`; 5.3, 5.4).
- **Raised and lowered by the chip itself,** level by level, over a time set from 1 ms to
  1024 ms (6.6, Torch_Ramp).
- **On and off by its EN pin,** one pin of the H7A3; the chip itself holds it low (4). **The
  H7A3 in reset:** EN low, both LEDs dark. After EN the sources stay off until they are set.
- **What it does not use:** its two strobe pins and its torch pin, held low by the chip
  itself (4); its two temperature inputs, off unless switched on (6.6, NTC_MODE).
- **Its body: 25 balls** on 2.2 × 1.9 mm. Each ball inside the outer ring carries the line
  of a ball beside it in the ring, or is one of the pins not used (4): it is drawn on the
  top layer alone.
- **The H7A3's pins:** EN, and the I2C; the driver answers at 0x65 (1) and reads a high from
  1.2 V (5.5).
- **The coil and the capacitors** by its sheet (7.2): a shielded coil, the driver away from
  the tip.

The levels, the rail it needs, what it takes from the cell and the heat:
`calc/lightdriver.py`, its output `calc/lightdriver.out`.

## The display

**Focus LCDs E35RM-I-XS800-N** (the maker's specification, rev. 1.0, 17 Sep 2020):

- **The panel:** 3.5", IPS, seen from every side, 320 × 480 dots of 0.153 mm, the picture
  48.96 × 73.44 mm; the body 55.50 × 84.96 × 2.50 mm, about 25 g; no touch panel. It works
  from −30 to +85 °C.
- **The controller, an ST7796SI,** with the picture memory. The bus is chosen by three pins:
  IM2, IM1 and IM0 high for the 4-wire SPI — SDA, SCL, CS and RS, with SDO back (3.1). The
  parallel buses' pins are tied as 3.1 says.
- **The supply:** VCC 3.3 V (2.5–3.6 V), the pins' IOVCC 1.65–3.6 V; 13 mA typical, 26 mA at
  the most (5.2).
- **The backlight:** eight white LEDs along one edge, one anode and each cathode on its own
  pin; 3.2 V, 160 mA: 800 cd/m² typical, 700 at least (5.3).
- **The tail:** 50 pins (3.1).
- **Bought** at the maker's shop, about $28 (3 Dec 2026).

**The ST7796S** (Sitronix, specification V1.0, 2014/11): the picture is turned and mirrored by
one command, MADCTL 36h (9.2.28); 16 bits a pixel, COLMOD 3Ah (9.2.32); on the 4-wire SPI a
write clock cycle of 66 ns at least (7.4.3).
