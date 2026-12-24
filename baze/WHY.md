<div align="center">

# Báze: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## The processor module

- **A phone in the Báze's place, the tool its accessory:** set aside. The phone would save the
  display, the camera, the cell and most of the case, perhaps a third of the hardware; the
  microphones, their board and a USB 2.0 High-Speed bridge stay (64 × 192 kHz × 16 bit is
  197 Mbit/s). Paid for with an app to write, and a tool that is not its own: the phone's camera not
  at the array's middle.
- **A Raspberry Pi 5 or its Compute Module 5, the microphones straight on the RP1:** not taken.
  The RP1 brings out 28 GPIO (RP1 Peripherals, 3.1; CM5 datasheet, Release 4, 2.9) where 64
  microphones want 32 data lines and a clock, so the head that gathers them stays; the module draws
  about three times as much from the cell (0.4 A idle, 0.9 A working from 5 V, CM5 datasheet, 3.3).
- **The STM32N6 on Alientek's CNN647B:** set aside for the RV1126B, then for the RK3576. The
  RV1126B's parallel input took the heads' lines on one bus; MIPI DSI freed the choice of display;
  two CSI with an ISP; Linux. The RV1106 was weighed and left (one USB, an RGB display only);
  Boardcon's CM311Y3 has no parallel input.
- **Boardcon's Tiny1126B (RV1126B):** set aside for Forlinx's FET3576-C (RK3576). FlexBUS1 takes
  up to sixteen lines on the head's own clock, one word a cycle, up to 100 MHz (RK3576 TRM Part
  1, Rev 1.2, 37.1; Rockchip's driver), straight from Ucho's two RP2354B. On the RV1126B the stream
  would have gone through its camera input as RAW8 with HREF, and whether that input takes bare
  data was not known. The module brings out five MIPI CSI and two USB controllers, so the cameras
  go on CSI and the USB stays free. Given up: the RTC and its backup supply inside the module (an
  RTC chip on I2C instead), and a higher draw (0.82 W idle, 5.87 W under stress, by Forlinx's
  manual, against 0.44 / 1.54 W in Forlinx's brief for an RV1126B module). FlexBUS1's pins are
  1.8 V only, so the heads' port is at 1.8 V.
- **The FET3576-C for 0 to +80 °C:** out for its industrial version, the FET3576J-C, −40 to +85 °C;
  the tool works from −10 °C ([`REQUIREMENTS.md`](../REQUIREMENTS.md)).
- **Allwinner's T536 on Forlinx's FET536-C:** not taken. Its sheet (T536 Family Datasheet V0.90,
  3.6.2) names no raw data on the parallel input; Allwinner's driver takes raw of 8, 10 or 12 bits
  with HSYNC and sixteen lines only as YCbCr, so it settled no more than the RV1126B. The input's
  clock and syncs sit on a MIPI camera port's lanes, the module draws about three times the power,
  and the cores are of the same class.

## The module's system

- **Debian or Yocto on the module:** not taken. Debian stands on packages and loadable modules, for
  a computer whose use changes; Yocto builds the same small system as Buildroot with far more to
  learn and to keep.
- **The mainline kernel:** it has no driver for FlexBUS, by which the heads' data come, nor for the
  RK3576's NPU.
- **Rockchip's ready ADC driver for the heads' data:** it copies every block for the program
  and arms the next one only after that.
- **The filters in the kernel:** the program reads the very memory the DMA writes, so nothing would
  be faster, and a mistake there would stop the whole tool, not only the program.
- **The whole system as one file in the memory:** right for a unit with one small program; here the
  NPU's library, the models, the Bluetooth and the sound would fill the memory.

## The power

- **One sodium-ion cell (Paragonage 32140):** set aside for one Li-pol cell with a
  MAX17055 gauge. The CE fuse and the sodium settings of the charger went with
  it. **Two cells in series** were weighed (MAX17320, BQ40Z50, BQ28Z610, MP2672A) and left: no part
  found that makes 2S simple; one cell and a 5 V boost do.
- **The BQ25628 charger:** set aside for the BQ25895. The BQ25628 leaves its shipping mode with its
  registers at their defaults; the BQ25895 keeps them, and its battery switch is the tool's main
  switch.

## The heads and their port

- **A quick outer connector for the head:** out. The head is the Báze's whole front cover, joined
  inside by ordinary cables and screwed on; a head is changed seldom. **One Valenki for all:** out;
  each head touches the surface in its own way.
- **The cameras on the heads:** out; they stay on the Báze, and short cables keep the camera on
  MIPI. **The cameras in the middle of the front:** out; Netopýr's propeller, Rys's axis and the
  rods of Ariadné and Jezevec stand there. One strip at the side is open in every head's cover, so
  the distances between the cameras are the same on every tool and measured once.
- **The strip's camera alone for Netopýr:** out for one more in the propeller's middle. From the
  strip, 106 mm beside the sound's axis, a leak at 5 m would show 7 cm beside its place with the
  rangefinder's dot at 3 m ([`calc/face.out`](calc/face.out)); through the middle the spot lies
  right at any distance.
- **A speaker or a beeper on a head:** out; the sound is the Báze's, its piezo beeper, the pitch and
  the rhythm following the head's signal, and Bluetooth headphones. A speaker's voice coil is a
  magnetic dipole in the band where the heads listen: on a measured tone 22–38 dB over Jezevec's
  noise at 1 m, and a thousand times nearer on Rys; a piezo has no magnet and no coil, 9–15 dB
  under that noise ([`calc/speaker.py`](calc/speaker.py), rough).
- **An STM32H7R/S or a bigger chip in a head that hears a field:** set aside for the ADS127L14 read
  by the head's own STM32H723, an octal PSRAM on an Octo-SPI where a snippet outgrows the RAM. One
  converter and one processor read alike in every head's firmware. The H7R/S keep only a small
  flash inside, to boot, and run from an outside flash: a second memory and its pins for nothing
  the H723 lacks (550 MHz, 564 KB RAM, two Octo-SPI; DS13313 Rev 5). **The raw band sent to the
  Báze:** out. Four channels at 1024 kS/s and 24 bit are ~100 Mbit/s, two ~50, and the port's UART
  carries up to 4 Mbit/s (`../ariadne/calc/ariadne.out`): the head finds, triggers and sends
  results and snippets; the Báze stores, sorts and shows.
- **A clock shared between the heads, or the ADS127L14 on 25.6 or 24.576 MHz:** set aside; every
  head with the ADS127L14 has its own 32.768 MHz oscillator, the converter in max-speed mode. The
  full rate, 1024 kS/s at OSR 16 with 101 dB, and the 512 kS/s wideband are max-speed mode's, at
  32.768 MHz (SBASAM0B Tables 6-1, 6-2); 25.6 MHz gives 800 kS/s, 24.576 MHz 768. Jezevec's tones
  stay on 500 Hz, 2048 samples in 2 ms. Max-speed mode's current against the slower ones: to check.
- **One 24.576 MHz from the Báze for every head:** set aside; each head samples on its own
  oscillator. The packets carry frame numbers, so the bus need not run on the sampling clock, and
  each head's converters get the frequency they want. The head gives the bus's clock and FlexBUS1
  takes it straight, so **the Báze's buffer of the bus clock, U12,** went too.
- **Two heads on one bus:** set aside; a tool has one head, so the whole width is its own: no bus to
  release, nothing to collide.
- **The heads' port at 3.3 V but for its parallel lines:** set aside for 1.8 V on every signal. The
  head's chips run their pins at 1.8 V, as FlexBUS1 does, so every line goes straight and neither
  side needs a translator; the strobe has a 1.8 V pin of its own for this port.
- **BOOT on the heads' port:** out, SWD in its place. The RP2354B's own UART loader stands on its
  flash's pins (RP2350 datasheet, 5.8); SWD has pins of its own and loads a chip whatever its flash
  holds.
- **1.8 V, or the cell's rail, in the heads' flat cable:** out. The head makes its 1.8 V beside the
  chips, by the same LDO as its petals, so the cable's drop does not matter. The cell's rail, up to
  3.5 A, takes thirty wires with its ground; it has a flat cable of its own, J6, beside port B, for
  Rys's data go by that port.
- **Two crimped wires for the large head's rail:** out for J6's flat cable, the board's own kind,
  which is sold ready-made and loses no more. A small connector of two contacts is rated at 3 to
  3.5 A (Molex's Pico-Lock 1.50 mm at 3.5 A in LCSC's list, C5119943), under the 4.12 A that U48 may
  let through, and its wires want the maker's crimping tool.
- **A marker in the stream, a stopped clock, an interrupt a packet:** set aside for bursts of 64
  packets under a handshake on two lines of their own, RTS and CTS; on the Báze the BUS_MCU
  answers, the kernel's driver if it cannot be had. FlexBUS1 has no input for a packet's start
  (RK3576 TRM Part 1, chapter 37). A marker in front of each packet (CCSDS 131.0-B-3, 9.2) costs
  four bytes a packet and a search in software; a stopped clock alone marks nothing, FlexBUS1
  seeing no pause; one interrupt a packet would be over 20 000 a second. The strobe as CTS: it
  carries the common time on every port. The CSN as a CTS by itself: its behaviour in slave mode
  is not written, so it goes to a test point. With the handshake each burst starts in step, a lost
  edge spoils one burst, nothing rests on timing, and the BUS_MCU answers at once whatever Linux
  does.
- **An EEPROM for a head's calibration:** out; it sits in a reserved part of the flash the head's
  own processor has, the STM32H723's or the 2 MB inside each of Ucho's RP2354B, and is rewritten
  seldom.

## The buttons, the display and the waking

- **The domes on the main board:** out for two small key boards. The main board lies behind the
  display, 5.7 mm thick, and its pane, so its domes would stand nearly a centimetre under the foil,
  out of a finger's reach; stems between them would be nine more parts to wear. The key boards lie
  right under the foil, and the main board need not reach across the whole box.
- **Inductive buttons, TI's LDC2114, then two Azoteq IQS7222C:** set aside for snap domes under the
  front foil. The LDC2114 runs on 1.8 V only with one fixed address. An inductive
  button wants its metal target at an exact small distance, a wall that gives by hundredths of a
  millimetre and its thresholds tuned, and its chip drives the coils all the time; a dome is a
  contact, nothing to tune, no current. The display wants a window in the body anyway, and one foil
  covers both. A membrane keyboard made to order was left: a maker's part, ordered again for every
  change.
- **A TCA9554 expander for the buttons:** out; each dome on a module's pin at 1.8 V, a dome being a
  contact to ground that needs no level of its own; the power key alone wakes, on a GPIO0
  wake-up. One chip less.
- **A magnet over a Hall switch as the power key:** set aside for a dome like the others on the
  charger's QON. The domes are sealed under the front foil already, so the magnet's whole wall
  gains nothing: one kind of button, and the Hall switch and its 1.6 µA gone. The charger's QON
  switches on and restarts by itself; the processor switches off by the shipping mode; the
  module's PWRON_L keeps its diode for a forced off by the module's power chip.
- **The scene's LEDs straight on 3.3 V:** out. A white LED takes about 3 V itself, so 3.3 V leaves
  nothing to hold its current; their driver holds it.
- **A dimmed light for the scene, or small LEDs with a lens:** out. The OSLON's sheet allows no less
  than 100 mA, and a chopped current would sing. JNJ's LEDs of 3.5 × 2.8 mm with a lens of 60 or
  90° (LCSC C7500119, C7500126) name no such limit, but their sheets give neither a thermal
  resistance nor a lifetime.
- **The beeper on 3.3 V, or on a bridge:** 5.2 V is 4 dB louder and costs nothing. A bridge would
  give 6 dB more for one more chip and one more pin; where the beeper is not heard, the headphones
  are.
- **The microphone IM69D130:** set aside for its successor, the IM72D128, proof against dust and
  water by itself, quieter (72 dB(A) against 69) and hearing lower (from 20 Hz against 28).
- **The cameras, the thermal camera and the air probe on three I2C buses, each shared:** out for one
  bus behind a switch. A part switched off, or the probe's cable broken or wet, may hold its bus
  low, and the thermal camera shared one with the charger, the gauge and the clock: the tool would
  lose sight of its own cell. The two cameras answer to one address and wanted a bus each.
- **A USB-C in the wall:** out for a magnetic connector of four contacts. A waterproof USB-C seals
  the box, not its own hole, which holds water and dirt; and a cable torn out may take the socket
  with it, where a magnet lets go. The price is the ready-made cable's thin wires: ~2 A in place of
  3 A, the cell full in 4–6 hours. More than 5 V from the adapter would need the charger's own talk
  on the data lines, which are the module's.
- **Plain load switches for the heads' port's 3.3 V:** out for the small ports' fuses: a short in
  the head's cable would pull down the 3.3 V of the whole Báze.
- **Waking by movement, the IMU's interrupts, the touch, the Qwiic port J10:** dropped. The tool
  wakes by the power key and by the RTC's alarm for the self-off; the charger and the gauge are read
  when awake. The box is closed and rugged, so the panel has no touch. J10 came with a pin layout
  since dropped, and nothing on the Báze uses it.
- **An RGB display on the core board's connector:** set aside for a Riverdi 7" MIPI DSI panel,
  without touch: any DSI panel fits, this one chosen among those compared; its backlight is bare,
  for our DC driver.

## The pins and the links

- **Translators; a common bus behind translators; resistor dividers for levels:** out. Every line
  goes straight between two pins of one voltage: 1.8 V for the heads' port (FlexBUS1 is 1.8 V only),
  3.3 V for the small ports, the cameras and the sensors; an enable, an open-drain flag or a
  driver's PWM may stand on either. The strobe, wanted at both, leaves on two pins, two channels of
  one PWM controller started together. The 3.3 V pins suffice because the radio has no lines of its
  own but takes port D. Each unit's lines leave the module by one edge, side by side, for the
  board's layout ([`HARDWARE.md`](HARDWARE.md#the-fet3576-cs-pins)).
- **Port A on P4_29 and P4_31, port D's fuse on P2_71:** out. The module leads these pins, and
  P2_29, through converters of its own. On the first two Forlinx gives them pull-ups of 10 kΩ and
  1.5 kΩ (its manual V1.6, 3.5.12), which would feed a unit that is switched off; of the other two
  only their level tells, and P2_71 is listed as an input (2.7.15), so whether it could switch
  anything is not known.
- **The SD group's pins:** left to JTAG; their 3.3 V hangs on the module's VCCIO1, not confirmed by
  Forlinx.
- **A connector of its own for the radio:** out; it takes a small port like any unit. Four ports
  suffice, for no tool fills more than three: Iskra has Popov, Předseda's head and the radio.
- **A box header of 2.54 mm or a crimped plug for the small ports:** out, too large for the box; the
  flat cable's connector is 2 mm high, and the cable the same for all four.
- **One switch for the small ports' power:** out; each port has a fuse for the cell's rail and one
  for 3.3 V, so a short in one unit takes nothing else down and the firmware learns of it.
- **The IMU on SPI:** set aside for I2C; the LSM6DSV16X takes either (DS13510 Rev 4).
- **The radio on SPI:** set aside for a module with a UART, which takes any small port.
- **The radio modules of 27 to 30 dBm and the rest:** set aside for a RAKwireless RAK3172-T. A wide
  search for a module with a UART that sends plain LoRa frames with the frequency inside
  869.4–869.65 MHz and the spreading factor 7 to 12 at 125 kHz set by us. The modules of 27 to
  30 dBm stand on a raster of 1 MHz that misses the band and set an air rate, not a spreading
  factor: Ebyte E22-900T22S and E22-900T30S on 850.125 MHz + n (manual v1.5, 27 Oct 2025, register
  05H), the 30 dBm one wanting 5 V and 460–620 mA; G-NiceRF LoRa6100Pro on 849.92 MHz + n, 27 dBm
  at 868 MHz, under 600 mA at 5 V (manual V4.2, 2025-02). REYAX RYLR998: the spreading factor 7 to
  9 at 125 kHz and an address of its own in every frame. Würth Thebe-II: made for this band,
  27 dBm, 500 mA, not LoRa (a distributor's listing). Seeed Wio-E5, the same chip, 12 × 12 ×
  2.5 mm, 111 mA at 22 dBm: LoRa frames in its test mode alone (AT command specification V1.0).
  Microchip RN2483: 14 dBm (DS50002346D). IMST iM880B: 19 dBm, the maker's own binary protocol
  (datasheet V1.6). 22 dBm is 158 mW at the pin against the band's 500 mW e.r.p.; it runs from the
  3.3 V of both tools.
- **A part loadable only through pads inside:** out. Every part that runs our firmware is loaded in
  the tool, by the processor it hangs on, through the loader in its own ROM, which nothing can wipe:
  the Báze's module over the charging connector's USB; the ESP32-S31 over its own USB; the head on
  the heads' port over SWD in its cable; the units on the small ports, the radio among them, by
  their loaders' UARTs, a reset each and one BOOT line for all; SWD pads on every head as the
  fallback; Rys's ESP32-C5 receivers by Rys's head. So no unit needs a programmer, nor a loader of
  ours. Parts with their makers' firmware — the rangefinder, the thermal camera, the cameras, the
  charger, the gauge, the sensors — are not. The box is closed and watertight
  ([`konstrukce/valenki.md`](konstrukce/valenki.md)); the lines cost the Báze a few pins
  ([`HARDWARE.md`](HARDWARE.md), *The FET3576-C's pins*).
- **The module's loading buttons sunk behind holes in the wall:** out. Each would be a hole in a
  watertight box, for a press needed only when U-Boot itself is gone. Before that come the second
  copy of the system and MENU held at the start; the two buttons stay inside.
- **The tool as a plain disk on a computer** (USB mass storage): out for folders over MTP, as a
  phone shows them. A disk belongs to the computer while it is open, so the tool could not save to
  it; and the magnet lets the cable go at a pull, which may spoil a disk half written.
- **The communication module on SPI, its loader on a UART, an ESP32-MINI-1's pads beside it:** out
  for USB. Ten lines became four, the USB's two, the reset and BOOT, on a port of the RK3576 that
  had nothing on it; and the module is loaded over the same two. The MINI-1 has no USB, so its pads
  would keep all ten lines. They stood there while the S31 could not be bought; it is made in series
  [now](https://linuxgizmos.com/espressif-begins-mass-production-of-esp32-s31-wireless-risc-v-soc/),
  and the one with its own antenna fits the pads of the one with a socket. The price is a young
  driver: music to the headphones is still to try.
- **An antenna on the outside of the box:** out for flat ones stuck inside. The wall is plastic and
  lets the waves through; an antenna that sticks out is the first thing to break, and wants a hole
  in a watertight wall.

## The board

- **The cell behind the board, or in front of it:** out for the cell beside it; the box would be a
  centimetre thicker.
- **Parts on the display's side, or on both:** out. The module would warm the display, every head's
  cable would go round the board's edge, and a board with parts on both sides is assembled twice.
- **The module with no metal over it:** out for an aluminium sheet. In the closed box the processor
  would be ~20 K warmer at work ([`calc/heat.out`](calc/heat.out)).
- **Six layers:** not needed. Forlinx's own carrier board brings out far more fast lines on four
  (its manual V1.6, 3.2).

## The units on the Báze

- **The knocker straight on SYS:** out; it takes the cell's rail behind U48, so that a short in its
  coil does not open the charger's battery switch and put the tool out.
- **A microSD card:** out; the records are kept in the module's own eMMC, and the box, closed and
  watertight, has no slot to seal.
- **The Benewake TF40:** set aside for the Meskernel LDL-S: 0.03–80 m, ±(1 mm + D/10 000),
  measuring on its own at 5 Hz, or 30 Hz to 10 m; 16.6 × 17.0 × 7.0 mm, 2 g; 4.0 V from its own
  LDO, U46 (TI TPS7A90, as the thermal camera's), on U22's 5.2 V, the LDO's EN its switch. The
  TF40 is a box of 44 × 64.5 × 23 mm, 57 g, on a 35 cm cable, up to 0.6 W, and measures only when
  asked (5 Hz; Benewake's Product Specification V1.0); the LDL-S fits beside the camera. Its
  3.5–4.2 V wants a rail of its own: the LDO loses ~0.1 W while it measures and nothing when off.
  Both are rated from −10 °C only.
- **The rangefinder's and the thermal camera's connectors on the Báze:** out for one small board in
  the cameras' strip and two flat cables. Neither maker has yet told what the Báze would have to
  carry, the one its connector, the other the length and the end of its flex; a small board drawn
  with the box can wait for them, the Báze cannot. The strip's lines go round the module in the
  cable, not as tracks. The thermal camera's 4.7 V is made on that board, for over a cable it would
  move with the camera's own current by more than its noise may be.
- **Thermal cores with no 5 V rail:** set aside; the thermal camera stays the InfiRay Tiny1-C, its
  VDD50 4.7 V from an adjustable LDO, U49 (TI TPS7A90), on U22's 5.2 V, U22 unchanged. A core with
  no 5 V rail adds more to the board than one LDO: the Meridian MI1602 a chip of its own (the
  MI48A3) with a crystal, 160 × 120, its NETD not given; the FLIR Lepton 3.5 two rails and a level
  translator; the Seek Mosaic Core a USB link and Seek's own SDK, Linux on ARM not verified; the GST
  TIMO256's supply and signals not given. 4.7 V sits 0.2 V inside VDD50's 4.5–5.5 V (InfiRay's
  interface table V1.1) and 0.5 V under 5.2 V, where the TPS7A90's figures hold (VIN ≥ VOUT +
  0.3 V, SBVS324B); ~12 mW lost. A fixed 5.0 V LDO would have needed U22 raised.

## The running time

- **A running time in hours:** none promised, in any tool; as long as the compact size allows.
  Whatever the hours, a mode that drains the cell sooner can be found; the aim is the longest life
  the size allows.
