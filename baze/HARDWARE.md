<div align="center">

# Báze: hardware

**The main board every tool plugs into, as a netlist.**

↑ [Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

Written as nets, to be drawn in KiCad. Calculations in `calc/`; every clock of the Báze and its
heads in `KURANTY.md`. Parts marked **(m)** are chosen from memory, their sheets still to read.

**The Báze** carries Forlinx's **FET3576-C** (the Rockchip RK3576) on four 100-pin board-to-board
sockets, 0.4 mm, which take the module's P1–P4. A pin written "P2_19" is the module's own numbering
(Forlinx's manual V1.6, 2.6.2). Around the module: the power from one cell, its charging connector,
the display, the cameras, the communication module, the buttons, the lights, its own sensors — and
**the heads' port**. A tool is the Báze and a head behind its front mask.

## The module — Forlinx's FET3576-C

**The module is Forlinx's FET3576J-C,** the FET3576-C in its industrial version (Rockchip RK3576J,
68 × 50 mm; [`WHY.md`](WHY.md)): −40 to +85 °C, the same board, both names printed on it. What is
settled for it is here, its pins in *The FET3576-C's pins*, its place in *The board*. Its figures
from Forlinx's *OK3576-C User's Hardware Manual* V1.6: the temperatures from its section 2.4.3, the
pins from 2.6.2, the power from its chapter 6.

- **The heads' data:** FlexBUS1 only, sixteen data lines (FLEXBUS_RX_CTL.rx_dfs = 3) and the
  head's clock, at 1.8 V; a head of eight lines takes D0–D7 (rx_dfs = 2). On the module
  FlexBUS1's pins are 1.8 V only (Forlinx's table, 2.6.2), on P2 and P4; the GPIO of each line
  from the RK3576 datasheet Rev 1.6, table 2-1, D12–D15 on their M0 places. They take UART8
  (M0), I2C4 and I2C5 (M3) and GMAC0 with them, which the Báze does not use:

  | line | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | clock |
  |---|---|---|---|---|---|---|---|---|---|
  | GPIO | GPIO3_D5 | GPIO3_D4 | GPIO3_D3 | GPIO3_D0 | GPIO3_C7 | GPIO3_C6 | GPIO3_C5 | GPIO3_C4 | GPIO3_D6 |
  | pin | P2_21 | P2_19 | P4_26 | P2_79 | P2_77 | P2_73 | P2_69 | P2_31 | P2_51 |

  | line | D8 | D9 | D10 | D11 | D12 | D13 | D14 | D15 |
  |---|---|---|---|---|---|---|---|---|
  | GPIO | GPIO3_C1 | GPIO3_C0 | GPIO3_B7 | GPIO3_A4 | GPIO3_D7 | GPIO4_A1 | GPIO4_A0 | GPIO3_D2 |
  | pin | P2_33 | P4_45 | P4_43 | P4_57 | P2_45 | P2_37 | P2_41 | P4_24 |

  Forlinx gives P2_19 the ball 1E21, which is GPIO1_D4's and P3_46's; the datasheet puts
  GPIO3_D4 on 1E12. The signal is taken as right, the ball as a slip, to ask Forlinx.
- **The ports' rule:** every signal of the heads' port at 1.8 V and its power at 3.3 V; every
  signal of the small ports at 3.3 V. Ucho alone takes the heads' port; the other heads (Rys,
  Ariadné, Jezevec, Iljič, Iskra's Popov and Předseda) take a small port each (*The small ports*).
- **How it sits on the Báze:** in four sockets **Hirose DF40C-100DS-0.4V(51)**, LCSC C597931,
  1.5 mm between the boards: the connectors' drawings in Forlinx's manual (V1.6, chapter 5) are
  Hirose's, with this part's measures. 0.3 A and at most 90 mΩ a contact, 30 matings (the DF40's
  catalogue). Four M2 screws with a nylon patch, at 0.15 N·m, hold it by its corners in soldered
  nuts 1.5 mm high (2.3, 2.8.2). Nothing of ours stands under it: its own parts there are 1.4 mm
  high, + 0.2 (2.3).
- **The Báze's power:** U22 set to 5.2 V (the module takes 5–13 V); U23's EN from the
  module's CARRIER_BOARD_EN (P3_87); MAX17055's R_S 5 mΩ. The module: 0.82 W idle,
  5.87 W under CPU, GPU, memory and eMMC stress, 3.66 W at the start's peak, 68 × 50 mm
  (Forlinx's manual V1.6, 2.3 and chapter 6).
- **USB, two ports, both taken:** the RK3576 has two USB controllers (RK3576 datasheet Rev 1.6,
  1.2): OTG0 to the computer (J3), OTG1 to the communication module, at USB 2.0 alone. OTG1 needs
  the PCIe1/SATA1 combo in USB mode ("USB2.0 port is disabled also when USB3.2 Gen1x1 is disabled");
  the Báze uses neither. A third device would need a hub.
- **The cameras** on MIPI CSI (the module brings out five): the OV5647 on J7 and, on Netopýr,
  another on J14 (*The cameras*). Not known: an ISP tuning file for the OV5647 on the RK3576.
- **The display:** the Riverdi on the DSI's four lanes; its U/D and L/R left to the panel's own
  pulls (U/D down, L/R up: Riverdi's sheet Rev 1.0, note 2), the picture turned by the RGA.
- **Loading** ([`WHY.md`](WHY.md)), all of it over the charging connector's USB, OTG0
  (`SETTINGS.md`, *On a computer*):
  - *A new firmware* is one file for every part. The system stands in the eMMC twice: the tool
    writes the file into the copy that does not run, starts that one, and goes back to the old one
    if the new does not start and report itself well.
  - *The other parts,* blank ones too, are loaded by the module from the same file. At every start,
    and when a head or a unit is plugged in, it reads each part's version and loads what differs:
    the S31 over its USB (*The communication module*), the small ports' units, the radio among them,
    through their loaders' UARTs (*The FET3576-C's pins*), the head on the heads' port over SWD, in
    the same cable (*The heads' port*).
  - *A system that does not start:* MENU held while the tool is switched on. U-Boot reads its pin,
    P3_53, lights the status LED and waits on USB for Rockchip's tools.
  - *U-Boot gone:* two small buttons on the board, reached with the box open. One pulls
    SARADC_VIN0_BOOT (P1_28) low at power-on for the Maskrom, the boot ROM waiting on USB whatever
    the eMMC holds; the other pulls RESET_L (P2_100) (Forlinx's manual V1.6, 2.7.4 and 3.5.3). A
    module with an empty eMMC waits on USB by itself.
- **The other parts** (the ESP32-S31 on USB, SHT45 and LSM6DSV16X on I2C, the rangefinder
  and the radio on UART, the lights and the beeper on PWM, the PDM microphone):
  the module's counts suffice (Forlinx: SPI ≤5, I2C ≤9, UART ≤12, PWM ≤16, PDM ≤2).
- **The RTC:** the FET3576-C has neither an RTC nor a backup supply pin (Forlinx's own carrier
  board adds an RTC chip and a battery socket: OK3576-C User's Hardware Manual V1.6, 3.5.9), so
  the Báze carries one, U25 (*Power*), on the main I2C, its alarm on GPIO0_A7 (P3_90), which
  wakes the module from its sleep (TRM Part 1 Rev 1.2, 6.3.4).
- **FlexBUS1, read in Rockchip's RK3576 TRM Part 1, Rev 1.2, chapter 37:**
  - *The clock:* "up to 100MHz in transmission mode and receive mode" (37.1); the pad's
    clock is half the controller's (37.6). FlexBUS1 only receives (37.1); its clock pin is
    an input or an output, its CSN an output only (Table 37-2).
  - *The head's clock:* the receiver takes it with FLEXBUS_SLAVE_MODE.clk1_in, which "uses
    flexbus_clk1_in as the 2xclk" (37.4.3); the TRM does not say how often a word is taken.
    Rockchip's own driver does: **one word each cycle of the outside clock.** Its sample
    rate in the slave mode is the outside clock's own rate, in the master mode the
    controller's clock halved, and both are capped at 100 MHz (Rockchip's kernel,
    develop-6.1, `drivers/iio/adc/rockchip-flexbus-adc.c`: `FLEXBUS_MAX_RX_RATE` 200 MHz,
    the read and write of `IIO_CHAN_INFO_SAMP_FREQ`). That is the driver's sum, not a
    sentence of the TRM; the bench confirms it.
  - *Setup and hold:* neither in chapter 37 nor in the datasheet Rev 1.6, nor in the RK3506's
    TRM (V1.2 Part 1, the same FlexBUS) and datasheets (Rev 1.1). The sampling point is set in
    software instead: a delay line on the receive clock (FLEXBUS_DLL_EN, FLEXBUS_DLL_NUM, 128
    steps, the step's length not given), a sample one 2xclk later (FLEXBUS_RX_CTL.rxd_dy), the
    clock inverted (VCCIO_IOC_MISC_CON0[7]). The delay line keeps its setting while the clock
    stands: Rockchip's two SPI drivers on FlexBUS set it once and keep it across transfers
    between which the clock stops (`drivers/spi/spi-rockchip-flexbus-spi.c`,
    `spi-rockchip-flexbus-fspi.c`). A figure would come from Rockchip or the bench.
  - *Bursts* ([`WHY.md`](WHY.md)): the head sends its packets in bursts, 64 packets on each of
    the two bytes, 132 096 bytes in all (2 × 64 × 1 032, a whole number of the DMA's 64-byte
    units, FLEXBUS_DMA_DST_LEN0), its clock standing between them. FlexBUS1 in its single mode
    takes FLEXBUS_RX_NUM words of the bus's width (27 bits, 37.4.3), here 66 048 of 16 bits, stops
    and raises its interrupt (37.3.3.1), as Rockchip's own ADC driver reads an outside clock, one
    block at a time (`drivers/iio/adc/rockchip-flexbus-adc.c`, `read_block`). A burst is 3.58 ms on the bus and
    5.33 ms of sound: 1.75 ms are left each time, 187.5 bursts a second. The FIFO holds 512 words
    of 32 bits (37.2); a full one raises an overflow interrupt (FLEXBUS_RISR bit 3). Into memory
    FlexBUS keeps 166 MB/s, measured by Tronlong with an FPGA, the RK3576J the master at 100 MHz
    on 16 lines ("RK3576 + FPGA并口通信方案", cnblogs.com/Tronlong818), against 36.9 MB/s here.
  - *RTS and CTS,* two lines of their own at 1.8 V beside the data (*The FET3576-C's pins*):
    CTS, the Báze to the head, goes high once the next burst is armed, at once, not waiting for
    RTS; RTS, the head to the Báze, stands high while the head runs its clock and sends; RTS
    low, the burst is out: an interrupt on the Báze, which checks FlexBUS1 and drops CTS. The
    head starts the next burst only after CTS has gone low and high again. Nothing rests on
    timing: a late answer only fills the ring of four bursts in each of Ucho's RP2354B, 21.3 ms
    of sound, 258 kB of its 520 kB. No empty packets are needed. The strobe keeps its own job,
    the common time on every port.
  - *A lost or extra edge:* with one edge lost FlexBUS1 waits for a last word; RTS low still
    ends the burst, and the Báze stops FlexBUS1 and drops that burst. With an extra edge it ends
    a word early and the rest falls on a stopped receiver: that edges while it is off are not
    stored, Rockchip's ADC driver relies on and the TRM does not say. Each packet's CRC shows
    the damage, the frame numbers a burst lost; the next burst starts in step either way.
  - *Who answers:* the RK3576's **BUS_MCU**, the Cortex-M0 open to the user (TRM 8.1, Table
    8-1), its clock up to 400 MHz (`drivers/clk/rockchip/clk-rk3576.c`). FlexBUS's interrupt
    and each GPIO bank's own go straight into its NVIC (FLEXBUS_IRQn 15, GPIO0–4_EXP3_IRQn 0–4;
    Rockchip's HAL for the RK3576, `soc.h`); the HAL drives FlexBUS from it
    (`hal_flexbus_adc.c`); Rockchip ships firmware for it (rkbin, `RK3576_EN.md`); U-Boot
    starts it before Linux (`drivers/cpu/rockchip_amp.c` in Rockchip's U-Boot), and Linux keeps its
    clocks on (`arch/arm64/boot/dts/rockchip/rk3576-amp.dtsi`) and only reads the finished buffers.
    The HAL is read from a copy on GitHub (`starwey604/rk3576-hal`), the files Rockchip's. If
    Forlinx's BSP cannot carry it (asked of Forlinx), the FlexBUS driver's interrupt in the kernel on a core
    of its own: PREEMPT_RT on the OK3576-C jitters 2.1 µs at most on such a core, 50 µs
    without (Forlinx's post "Real-Time Control on Linux: Preempt-RT + IgH EtherCAT Master on
    OK3576-C", hackaday.io).
  - *The CSN* on a test point (P4_34, FLEXBUS1_CSN_M2): FLEXBUS_CSN_CFG sets it "active low in
    advance", held by software as Rockchip's SPI driver uses it (`rk_flexbus_spi_set_cs`), or
    "follows data" (37.4.3); whether the latter marks a burst by itself in slave mode, on the
    bench and asked of Rockchip. The DVP slave mode with HREF and VSYNC is not wanted, and
    Rockchip's driver takes it only on eight lines as YUV422 anyway
    (`drivers/media/platform/rockchip/flexbus_cif/capture.c`).
  - *One discrepancy:* 37.6 sets "VCCIO_IOC_MISC_CON0[8]=1 to as slave", while the
    register's own table calls bit 8 flexbus_data_pipe_sel, Normal or Pipe (Part 1, p. 598).
    Rockchip's driver sets bit 8 in the slave mode, as 37.6 says, and bit 7, the clock
    inverted, when CPOL and CPHA differ (`drivers/mfd/rockchip-flexbus.c`,
    `rk3576_flexbus_grf_config`).
- The sources: Rockchip does not publish the TRM; a community mirror holds it:
  <https://rockchip.fr/Rockchip%20RK3576%20TRM%20V1.2%20Part1.pdf>,
  <https://rockchip.fr/RK3576%20datasheet%20V1.6.pdf>

## The module's system

**A small Linux of our own, built by [Buildroot](https://buildroot.org):** the kernel, BusyBox,
glibc, the libraries the tool needs and our program; no packages, no desktop.

- **The kernel is Rockchip's 6.1**
  ([`develop-6.1`](https://github.com/rockchip-linux/kernel/tree/develop-6.1)), the drivers built in
  and loadable modules switched off (`CONFIG_MODULES=n`). It has FlexBUS and the NPU
  (`rockchip-flexbus.c`, `rknpu`). The mainline kernel, read at 7.4, has no FlexBUS driver, and its
  NPU driver names only the RK3588.
- **The heads' data are never copied,** 36.9 MB a second of them. FlexBUS1's DMA writes each burst
  into a ring in the memory, and our program reads the same memory, mapped to it (`mmap`). The
  BUS_MCU arms the bursts (*The module*, FlexBUS1); **a small driver of ours in the kernel** sets
  the ring's memory apart, clears a finished burst from the cache and says that it is there. Should
  the BUS_MCU not be had, the same driver runs FlexBUS1 too. It is described in
  [`DRIVER.md`](DRIVER.md).
- **Rockchip's own ADC driver is only a pattern for it:** it takes one block at a time and copies
  each (`rockchip-flexbus-adc.c`, `iio_push_to_buffers_with_timestamp`).
- **The cores are divided:** the program that takes the bursts has a core of its own, the system and
  its interrupts are on the others. The turning, the filters and the picture are computed in the
  program, on the cores and the NPU, none of it in the kernel.
- **ESP-Hosted,** the communication module's driver, is not in the kernel; its source is put into
  ours and built in.
- **glibc,** because Rockchip's library for the NPU (`librknnrt.so`, closed, 8 MB) is built against
  it.
- **On the eMMC** the system lies twice, read-only, so a cell run flat does not harm it; a new
  firmware writes the other copy. The records, the settings and the journal lie apart from it.
- **Closed parts:** the NPU's library, and Rockchip's program in the boot loader that sets up the
  memory.

## Power — one Li-pol cell

| ref | part | job |
|---|---|---|
| BT1 | **one Li-pol cell of 10 Ah, 37 Wh,** in a bay of 12 × 62 × 115 mm, an ordinary one for now, the low-temperature kind later in the same bay: CMB's 9060113 is 9 × 60 × 112 mm (its catalogue of 2025). With a protection of its own that lets 10 A through and opens only below 2.8 V, and a thermistor of 10 kΩ, B 3435, a 103AT's | charged to **4.0–4.1 V**; the thermistor to TS |
| J1 | **Molex Micro-Fit 3.0, 43045-0600,** 2 × 3 contacts, LCSC C127367, 12.7 × 12.2 × 8.8 mm, 8.5 A a contact; the cell's lead ends in its housing 43025-0600, LCSC C293525 | 1, 2 the cell's plus; 4, 5 its minus; 3, 6 the thermistor |
| F1 | **Littelfuse 0451010.MRL,** a fuse of 10 A, 6.1 × 2.7 mm, 5.6 mΩ, LCSC C44479 | in the cell's plus right behind J1, before everything else, should the cell's own protection fail: it breaks 400 A at 32 V (its sheet) against ~200 A from the shorted cell; on end 7.5 A (its derating of 25 %) against the charger's 6 A |
| J3 | the flat cable from the charging connector in the wall (*The charging connector*) | VBUS to U20; its data to the module's USB2 OTG0 (*The FET3576-C's pins*) |
| U20 | **TI BQ25895RTWR** (SLUSC88C; WQFN-24, 4 × 4 mm; LCSC C80200) | a 5 A switching charger with power path: the tool runs from the adapter with the cell flat or out; **its battery switch is the tool's main switch**; in its shipping mode it stays biased from the cell (12–23 µA) and keeps its registers — they return to their defaults only at a power-on reset (§8.2.1) or a watchdog expiry |
| U24, R_S | **ADI MAX17055ETB+T** (19-8726 Rev 0; TDFN 2 × 2.5 mm; LCSC C2976422); **5 mΩ** sense resistor, TA-I RLM25FEER005, 1 %, 2 W, 2512, LCSC C185817 (±10.2 A, the gauge's Table 9; the Báze's peaks pass 5.1 A, `calc/power.out`) | the cell's charge and voltage (ModelGauge m5 EZ, no learning cycle; 7 µA); its 0 % is the tool's empty. **R_S stands in the cell's minus lead:** CSP, the chip's own ground, on the cell's side of it, CSN on the board's ground; BATT to the cell's plus (19-8726 Rev 0, the pin description) |
| U22 | **TI TPS61022RWUR** (SLVSDX7D; VQFN 2 × 2 mm; LCSC C915088) | **5.2 V from SYS**: 0.5–5.5 V in, 8 A valley limit, 94.7 % at 3.6 → 5 V and 3 A, the load disconnected when off; EN to SYS (on while the battery switch is closed); **MODE high: forced PWM** (pin 6); set to **5.22 V by 300 kΩ and 39 kΩ, 0.1 %** (0.6 V × (1 + 300/39), 8.2.2.1), 5.06–5.37 V with everything at its worst; feeds the module's VCC_DCIN (5–13 V) straight, 5.04 V at its pins at the least ([`calc/power.out`](calc/power.out); resistors of 1 % would let it fall to 4.9 V), and the LDOs U46 and U49 |
| U23 | **TI TPS63020DSJR** (SLVS916I; VSON-14, 3 × 4 mm; LCSC C15483) | **the Báze's 3.3 V**: 2 A at 3.3 V from VIN > 2.5 V; PS/SYNC to VIN: **forced PWM, 2.4 MHz** (pin 13); set to **3.34 V by 910 kΩ and 160 kΩ, 0.1 %** (LCSC C865698, C861146; 0.5 V × (1 + 910/160), 8.2.3), 3.26–3.42 V with everything at its worst, for the thermal camera's narrow window ([`calc/power.out`](calc/power.out)) |
| U25 | **Micro Crystal RV-3032-C7** (Application Manual Rev 1.3; 3.2 × 1.5 mm; LCSC C5366550), the RTC: its 32.768 kHz crystal and its temperature compensation inside, **±2.5 ppm from −40 to +85 °C** (1) | **VDD 3.3 V from U23, VBACKUP straight from the cell** (BAT, before the battery switch; both 1.3–5.5 V, 7.2). **Level switching** (BSM = 10 in its EEPROM PMU, C0h; 4.2.3): on VDD while VDD is above 2.0 V, on the cell when U23 is off — the shipping mode — so the time runs through the off, at 230 nA (4.2.3). Its **trickle charger stays off**, as delivered (C0h): the cell is not charged through it. I2C 0x51 on the main I2C (off on the backup supply); **INT** open drain, active low, to GPIO0_A7 (P3_90) on the pin's pull-up; **CLKOUT** off (NCLKE = 1, the pin then low), not connected; **EVI** to GND (it must not float: the pin list). The time lost shows in its PORF and VLF flags (register 0Dh). Linux's driver `rtc-rv3032` (v6.1, with the alarm) |
| U46 | **TI TPS7A9001DSKR,** the same as U49 | **the rangefinder's 4.0 V** from U22's 5.2 V: **R1 40.2 kΩ, R2 10.0 kΩ, 0.1 %**: 0.8 V × (1 + 40.2/10.0) = 4.02 V; P1_54 switches it by EN; ~0.1 W lost while the rangefinder measures (< 80 mA × 1.2 V), none when off |
| U49 | **TI TPS7A9001DSKR** (SBVS324B; WSON-10, 2.5 × 2.5 mm; LCSC C840111) | **the thermal camera's VDD50, 4.7 V** from U22's 5.2 V: adjustable 0.8–5.7 V, 500 mA, 4.7 µVrms of noise, ±1 %, its figures held from VIN ≥ VOUT + 0.3 V (5.5); **R1 49.9 kΩ, R2 10.2 kΩ, 0.1 %**: 0.8 V × (1 + 49.9/10.2) = 4.71 V (Equation 3), 78 µA through R2 against the 5 µA asked (Equation 4); EN high from 1.1 V, low below 0.4 V, no pull of its own (5.5) — on VDD33, so it runs with U47; ~12 mW lost (≤ 23 mA × 0.5 V). **It stands on the strip's board, beside the camera** (*The strip's board*) |

**Why the converters run in forced PWM:** in power save a converter switches in bursts at kHz to
tens of kHz — inside the microphones' band, as ripple and as coils and capacitors that sing. PWM
costs a few mA at light load and keeps every harmonic at its switching frequency and above. The
BQ25895 switches at 1.5 MHz; at light load it bursts when the cell stands below SYS_MIN or its
charging is off, and no bit forbids it (SLUSC88C 8.2.3.5). **So while a head measures with the cable
on, the charger lets go of it** (EN_HIZ, REG00) and the cell alone feeds the tool; below 10 % of the
cell the cable stays on.

**U23's loads:** the camera (~0.3 A at a peak), the communication module (375 mA sending),
the thermal camera's 3.3 V, the display's logic, the IMU, the SHT45, the buttons, the audio
microphone, the radio when fitted (87 mA sending at 20 dBm) — ~1.0 A at a peak — and the heads:
Ucho through U44 and U45, the others through their small ports' fuses, 0.15–0.35 A each. The most
is Netopýr with Iljič and its own camera, 1.78 A against the TPS63020's 2 A
([`calc/power.py`](calc/power.py)).

**U20, the BQ25895, pin by pin** (SLUSC88C Table 6-1 and Figure 9-1):

| pin | net |
|---|---|
| 1 VBUS | J3's VBUS, 1 µF 50 V |
| 23 PMID | 10 µF 50 V (≥ 8.2 µF asked; no boost mode used) |
| 19, 20 SW | L → SYS; 47 nF to BTST (21). **L 2.2 µH**, as the sheet's Figure 9-1 and TI's own board for this chip (SLUUBA2B, Table 7); the text of §9.2.2.3 names 1 µH |
| 15, 16 SYS | **SYS: U22, U23, U30, U31, U48, the small ports' fuses**; 2 × 10 µF (≥ 20 µF asked) and a C_P |
| 13, 14 BAT | the cell's plus, 10 µF (R_S is in its minus lead — U24) |
| 22 REGN | 4.7 µF, as Table 6-1 asks; alive only with the adapter in; the bias of TS |
| 11 TS | the thermistor with 5.23 kΩ to REGN and 30.1 kΩ to GND: **the 0–45 °C window** (§8.2.7.5: 5.21 kΩ, 29.87 kΩ); outside it the charge stops, in hardware |
| 10 ILIM | **130 Ω to GND: 2.46–3.0 A** (320–390 A·Ω, the electrical characteristics) — the input's ceiling, kept to a contact's 3 A in the charging connector |
| 9 CE | GND: charging enabled |
| 12 QON | the power key, through a diode (*The buttons and the power key*); its pull-up inside |
| 5 SCL, 6 SDA | the main I2C (I2C7 M1), **address 0x6A** (§8.3.3) |
| 7 INT | P1_74 (GPIO0_D2, a wake-up), open drain, pulled up to 3.3 V by the pin's own pull-up |
| 4 STAT | an LED to REGN, inside the box, for the bench: low while charging, open when done, 1 Hz on a fault |
| 8 OTG | GND (no boost mode) |
| 2 D+, 3 D−, 24 DSEL | off J3's data lines: the charger calls every adapter "unknown" and takes 500 mA (Table 8-3) until the processor has written the limit and cleared AUTO_DPDM_EN (§8.2.3.3); the three pins stay open, as TI's schematic checklist for this chip allows (V1.1, on its E2E forum, as a search quotes it) |
| 17, 18 PGND, pad | GND |

**What the processor writes to the BQ25895 at every start** (the registers outlast the off, and are
written all the same): the watchdog off (its expiry returns nearly all to the defaults); the charge
voltage, 4.0–4.1 V (REG06, 3.840–4.608 V in 16 mV; 4.208 V from reset until written); the charge
current, by the cell; the end of charge; the boost mode off; the two bits that ask quick-charge
adapters for more than 5 V cleared; the adapter's detection off (AUTO_DPDM_EN); SYS_MIN at 3.0 V,
for the chip measures the cell's thermistor without the cable only while the cell stands above it
(§8.2.8). **The input's limit is 500 mA from every plug for 3 s:** the connector's maker asks that
more than 1 A come 3 s after the contact. If a computer has answered on the data lines, it stays
there; else the processor starts the input current optimizer (FORCE_ICO, §8.2.4), and the chip takes
what the source gives without overloading it. When the cable is pulled, 500 mA is written back for
the next one. Before anything is written the tool has 500 mA of the cable, enough to start without
the display. **From a phone's adapter of 2.4 A the charger gets 8–11 W through the cable, and the
cell is full in ~4–6 h** ([`calc/power.out`](calc/power.out)). A model for this firmware: Electric
Imp's BQ25895 library, v3.0.0, MIT
([github.com/electricimp/BQ25895](https://github.com/electricimp/BQ25895)) — it writes the cell's
voltage and current, switches the watchdog off and reads the ADC; the rest above is ours to add.

**The MAX17055** on the main I2C beside the charger, at 0x36 (the Linux kernel's binding,
`maxim,max17042.yaml`). **It gets the cell's temperature from the charger,** whose ADC reads the
thermistor (REG10): the processor writes it into the gauge, told to take it from outside (Config.Tex
= 1); its own die sits on the board, warmer than the cell. ALRT to
P3_54 (GPIO0_B1, a wake-up), open drain, pulled up to 1.8 V by the pin's own pull-up (19-8726 Rev 0,
the pin description). Its start at every power-up (UG6365 Rev 0): the POR bit read; wait until
FSTAT.DNR clears; the EZ model loaded — DesignCap, IchgTerm, VEmpty, ModelCFG — and ModelCFG's
Refresh bit polled until it clears; the POR bit cleared. **The tool's empty is the gauge's 0 %:**
VE, its empty voltage under load (3.3 V from reset; 19-8726 Rev 0, Table 2), is written to the
cell's cut-off, ~3.0 V by its sheet, so the percent shown is what the tool can use. The electronics
hold below it: the module behind U22 never sees the cell, U23 runs from 1.8 V, the lights' drivers
from 2.7 V. At 0 % the processor saves and puts the tool into shipping mode; the voltage alert at
~3.0 V, filtered over a few seconds so that a peak does not trip it, is the guard. Below 10 % the
load is shed (`SETTINGS.md`).

**One polymer and one ceramic for the whole board:** **C_P = AISHI SA11CM470A19R55XXX**, 47 µF
16 V aluminium polymer, 55 mΩ at 100 kHz, 7.3 × 4.3 × 1.9 mm, LCSC C521542 (its A1 series' sheet,
GRS-DC-1710040; Panasonic's SP-Cap EEFCT1C470R, 40 mΩ, has the same outline), **+ 1 µF 50 V X7R
0805, Samsung CL21B105KBFNNNE, LCSC C28323**. Aluminium, not tantalum: tantalum dislikes current
surges (the cell's connection, SYS). A polymer keeps its 47 µF at the working voltage and does not
sing. **One C_P at each regulator and one at each branch's end** (a long track is an inductance):

| place | the sheet's word | C_P |
|---|---|---|
| SYS (U20's output) | BQ25895 §9.2.2.3: ≥ 20 µF ceramic; no maximum given, and TI's own board has ceramics alone (SLUUBA2B): to see on the first board | 1× |
| U22's output, 5.2 V | TPS61022 (SLVSDX7D 8.2.2.3, 8.2.2.4): 10–50 µF of ceramic; over 40 µF in all, a capacitor beside R1 for a zero at 2 kHz: 270 pF | 1× |
| U23's output, 3.3 V | TPS63020 (SLVS916I, Table 1, 8.2.2.3): three times 22 µF, no upper limit | 1× |
| J5, J6, J7, J14, J8, the thermal camera's VDD33 on the strip's board (branch ends) | U23's or U48's net | 1× each |
| VBUS, BAT | VBUS up to 18 V; the cell is the bulk | none |

**The small parts around the power's chips,** beside the C_P, as their sheets ask:

| part | where | LCSC |
|---|---|---|
| **2.2 µH, cjiang FXL0530-2R2-M,** 5.4 × 5.2 × 3 mm, 29 mΩ, saturates above 5.6 A | U20; 5.1 A at the most ([`calc/power.out`](calc/power.out)) | C177247 |
| **1 µH, cjiang FXL0530-1R0-M,** the same size, 14 mΩ, above 8 A | U22; 3.2 A at the most | C475517 |
| **1.5 µH, Coilcraft XFL4020-152MEC,** 4 × 4 × 2.1 mm, 15 mΩ, 5.1 A, TI's own choice (SLVS916I, Table 2) | U23; 2.5 A at the most | C3033018 |
| 22 µF 25 V X5R 1206, Samsung CL31A226KAHNNNE | three at U22's output, three at U23's; one at the input and one at the output of U46 and of U49 | C12891 |
| 10 µF 50 V X5R 1206, Samsung CL31A106KBHNNNE | U20: one at PMID, one at BAT, two at SYS; one at U22's input, two at U23's | C13585 |
| 4.7 µF 25 V X5R 0805, Samsung CL21A475KAQNNNE | U20's REGN | C1779 |
| 0.47 µF 25 V X7R 0603, Samsung CL10B474KA8NNNC | U24's REG, to CSP | C1623 |
| 0.1 µF 50 V X7R 0603, Samsung CL10B104KB8NNNC | U24's BATT, to CSP; U23's VINA, to GND alone (8.2.2.5); U25's VDD and VBACKUP | C1591 |
| 47 nF 50 V X7R 0603, Samsung CL10B473KB8NNNC | U20, from SW to BTST | C1622 |
| 10 nF 50 V X7R 0603, Samsung CL10B103KB8NNNC | U46, U49: at NR/SS, and from OUT to FB; their SS_CTRL to GND, PG open | C1589 |
| 270 pF 50 V C0G 0603, Samsung CL10C271JB8NNNC | U22, beside its 300 kΩ | C1657 |
| 300 kΩ, 39 kΩ, 0.1 %, Yageo RT0603BRD07 | U22 | C705762, C309652 |
| 40.2 kΩ, 10 kΩ; 49.9 kΩ, 10.2 kΩ, the same kind | U46; U49 | C723489, C95204; C705780, C515735 |
| 130 Ω; 5.23 kΩ, 30.1 kΩ, 1 %, Uniroyal 0603WAF | U20's ILIM; its TS | C22796; C23068, C23000 |

**The rails against the parts' windows:**

| rail | the part's window | what it gets |
|---|---|---|
| the module's VCC_DCIN | 5–13 V (Forlinx's manual V1.6, 2.6.2) | 5.04–5.37 V from U22 |
| the communication module | 3.0–3.6 V (ESP32-S31-WROOM-1U, pre-release v0.5) | 3.3 V from U23 |
| the IMU, the SHT45 | 1.71–3.6 V and I/O 1.08–3.6 V (DS13510 Rev 4); 1.08–3.6 V (SHT4x V7.3) | 3.3 V from U23 |
| the display's logic | 3.3 V only (Riverdi datasheet Rev 1.0) | 3.3 V from U23 |
| the lights' drivers | 2.7–5.5 V (SNVSA40B) | SYS, ~3.0–4.2 V |
| the RTC, U25 | VDD and VBACKUP 1.3–5.5 V (RV-3032-C7 Application Manual Rev 1.3, 7.2) | VDD 3.3 V from U23; VBACKUP the cell, ~3.0–4.1 V |
| the rangefinder, U41 | 3.5–4.2 V, 4.0 V recommended (Meskernel's LDL-S parameter table) | 4.0 V from U46, ~34 mV lost on J13's cable |
| the thermal camera's VDD33, VDD50 | 3.15–3.45 V; 4.5–5.5 V, its noise ≤ 200 µV from 1 Hz to 50 kHz (InfiRay's interface table V1.1) | 3.19–3.42 V from U23 through U47 and J12's cable, at its 350 mA and at none ([`calc/power.out`](calc/power.out)); 4.7 V ± 1 % from U49 |
| the LDOs U46, U49 | VIN 1.4–6.5 V (SBVS324B 5.3) | 5.06–5.37 V from U22 |

## The charging connector — J3

**Magnetic, four contacts, in the side wall: ATTEND 303D-L236F040** (drawing rev. 4 of 2025-11-06;
specification 303D-L186&236_SPEC_2): IP67, 24 V, 3 A a contact, at most 50 mΩ, 20 000 matings, −40
to +60 °C; its contacts flat, the springs in the cable's plug; two magnets of opposite poles, so the
plug holds only the right way round. It sits from inside in a slot of 22.25 × 4.9 mm in a wall of 3
mm, on its O-ring, 303-0012. **The cable is ready-made: ATTEND US-AP4P-10001,** 1 m, to an ordinary
USB-A plug, its four wires the USB's: VBUS, D−, D+, GND. Both from DigiKey, not from LCSC; soldered
by hand. Without the cable the contacts are dead: the BQ25895 blocks the way back, its boost is off.

**A small board on its back,** ~24 × 10 mm: **ST USBLC6-2SC6** (LCSC C7519) right at the contacts,
on D−, D+ and VBUS, against static; and the flat cable to **J3** on the Báze: JUSHUO
AFC01-S20FCA-00, LCSC C262667, 20 contacts at both ends, so that no other cable of the board fits
it.

| contact | net |
|---|---|
| 1–8 | VBUS: 0.30 A a contact at an adapter's 2.4 A, 0.38 A at the input's ceiling of 3 A |
| 9 | GND |
| 10, 11 | D−, D+, 90 Ω differential |
| 12–20 | GND |

A cable turned round shorts VBUS to ground and stops the adapter; nothing burns. **The module sees
the cable on USB2_OTG0_VBUSDET,** which is not for 5 V: 0.9–3.3 V (Rockchip's RK3576 USB guide,
3.3.1, [as ArmSoM prints it](https://blog.armsom.org/articles/168-rockchip-rk3576-usb/)). A divider,
10 kΩ from VBUS and 15 kΩ to GND, with the pin's own ~40 kΩ to GND (Radxa's NX4 schematic v1.11),
gives 2.6 V at 5 V, 2.9 V at 5.5 V. **To try:** whether the ready-made cable, which has no shield,
carries USB 2.0's 480 Mbit/s; if not, a shielded USB cable with the same maker's plug,
303D-L236M040.

## The cameras — the strip's on J7, Netopýr's own on J14

**A Raspberry Pi camera module with the OmniVision OV5647:** 5 MP, 2-lane MIPI CSI-2, one 3.3 V
supply (its regulators on the module), I2C address 0x36, VGA binned at up to ~90 fps. **One stands
in the cameras' strip, the same on every tool**
([`konstrukce/valenki.md`](konstrukce/valenki.md#the-cameras-strip)), its lens by the thermal
camera's ~56°, so that the two pictures lie over each other. **Netopýr has one more in the
propeller's middle,** its lens by the array's field, so that the sound's spot lies on the picture
at any distance.

**J7 and J14, the kind on the Pi camera itself: JUSHUO AFA07-S15FCA-00,** LCSC C262721, 15 contacts
1.0 mm apart, 22 × 6.8 × 2.5 mm, the contacts below, as on the camera's board (Arducam's pinout
page). Seen into the opening, contact 1 is on the left on both, so a stock Pi camera cable, its
contacts on opposite faces, joins each contact to its own number. The pins from the Raspberry Pi's
published pinout (raspberrypi.com, *Camera Module hardware*: CAM_IO0 "typically an active-high power
enable", SCL and SDA pulled up to 3.3 V on the host); the module's from Forlinx's table (its manual
V1.6, 2.6.2). A module draws up to ~300 mA at peak (Arducam's OV5647 figure).

| contact | J7, the strip's | J14, Netopýr's |
|---|---|---|
| 1, 4, 7, 10 | GND (between the pairs) | GND |
| 2, 3 | D0N, D0P — MIPI CSI1, P4_65, P4_67 | D0N, D0P — MIPI CSI3, P4_68, P4_66 |
| 5, 6 | D1N, D1P — P4_71, P4_73 | D1N, D1P — P4_74, P4_72 |
| 8, 9 | CKN, CKP — P4_77, P4_79 | CKN, CKP — P4_80, P4_78 |
| 11 | CAM_IO0, the enable — P4_38, 10 kΩ to GND | P4_46, 10 kΩ to GND |
| 12 | CAM_IO1 — open | open |
| 13, 14 | SCL, SDA: branch 0 of the sensors' I2C (*The sensors' I2C*) | branch 1 |
| 15 | VDD_CAM, 3.3 V from U23, with a C_P | the same |

The pairs 100 Ω differential, short on the Báze, ground between them; the flex to a camera a stock
Pi camera cable of the length the case wants (15 cm and longer are sold). Netopýr's own module as
small as is sold, to fit the middle of the propeller. **Open:** Rockchip's ISP wants a tuning file
for the sensor, and none for the OV5647 was found.

## The strip's board — J12 and J13

**One small board behind the strip's mask,** 2.5 × 6 cm, for all that stands in the cameras' strip:
the scene's four LEDs and the audio microphone around the camera's lens, the rangefinder, and the
thermal camera with its 4.7 V supply, U49. The camera itself keeps its own flex, to J7. The
rangefinder's and the thermal camera's own connectors stand here, not on the Báze, for their kinds
are still asked of the makers. On Iskra, without the thermal camera, U43, U49 and J12's cable are
left out.

**Two flat cables join it to the Báze,** 0.5 mm apart, up to 20 cm, the heads' port's kind of
connector at both ends, 2.0 mm high, each with a number of wires no other cable of the board has.

**J13, 16 wires: the lights, the microphone, the rangefinder.** JUSHUO AFC01-S16FCA-00, LCSC
C262665, 12.4 × 6.1 mm.

| contact | signal | dir |
|---|---|---|
| 1 | LED+, from U31 | → |
| 3 | LED−, back to U31's R_FB | ← |
| 5 | the microphone's CLK, 33 Ω at the Báze's end | → |
| 7 | the microphone's DATA | ← |
| 9 | the microphone's 3.3 V, 100 Ω at the Báze's end | → |
| 11 | the rangefinder's RX, 330 Ω at the Báze's end | → |
| 12 | the rangefinder's TX, 330 Ω at the strip's end | ← |
| 13 | the rangefinder's PWREN, 1 kΩ at the Báze's end | → |
| 15 | the rangefinder's 4.0 V, from U46 | → |
| 4, 6, 8, 10, 14 | GND | — |
| 2, 16 | open | — |

**A cable with its contacts turned round does no harm:** LED+, up to 39 V, and the 4.0 V meet open
contacts, every other line meets ground or a line of the other board through its resistor.

**J12, 22 wires: the thermal camera.** JUSHUO AFC01-S22FCA-00, LCSC C262668, 15.4 × 6.1 mm.

| contact | signal | dir |
|---|---|---|
| 1, 2, 21, 22 | VDD33, from U47 | → |
| 4, 19 | 5.2 V for U49, from U22 | → |
| 6, 8 | SPI CLK, MOSI, 33 Ω each at the Báze's end | → |
| 10 | SPI MISO, 33 Ω at the strip's end | ← |
| 12 | SPI CS, 330 Ω at the Báze's end | → |
| 14, 15 | SCL, SDA: branch 2 of the sensors' I2C | ↔ |
| 17 | RS_nRST, 330 Ω at the Báze's end | → |
| 3, 5, 7, 9, 11, 13, 16, 18, 20 | GND | — |

Its supplies stand the same from both ends, so a cable turned round puts none of them on a signal.
A ground runs between each two SPI lines (26.67 MHz). **U49 makes the 4.7 V beside the camera:** on
a cable the ground moves with the camera's own current, ~40 µV for each mA, and VDD50 may carry no
more than 200 µV of noise.

**To mind when the board and the box are drawn: the light is kept apart from the rest.**

- **Its heat from the thermal camera.** The four LEDs give off ~1 W while they shine, and the
  thermal camera stands right under them; warmed from one side, its picture drifts. A slot through
  the board parts the two, with one narrow bridge for the tracks and no ground plane across it. The
  LEDs give their heat to the mask, through the copper under them and a thermal pad.
- **Its light from the lenses.** Each face of the front pane throws ~4 % of the light back. So a
  black ring stands round the camera's lens, up to the pane, and a wall between the LEDs and the
  rangefinder's two lenses.

## The display — the Riverdi on J4

**Riverdi RVT70HSMNWN00, without touch** (datasheet Rev 1.0): the box is closed and rugged. 7",
1024 × 600, MIPI DSI of four lanes, logic at 3.3 V only, landscape. U/D and L/R are left to the
panel's own pulls, the picture turned by the RGA (*The module*). The panel's backlight is bare LEDs,
driven by U30 (*The lights*).

**J4: JUSHUO AFC01-S40FCA-00,** LCSC C262674, the heads' port's connector. The panel's flex has 40
contacts 0.5 mm apart, 20.5 mm wide, 0.3 mm thick, and is 80 mm long from the panel's lower edge
(its drawing). Its contacts lie on the panel's viewing side, so with the flex folded back behind the
panel they face the board, as this connector wants them; they still do on the board's other side,
where the flex comes to J4 through a slot (*The board*).

| J4 | signal | the Báze's side |
|---|---|---|
| 2, 3 | VDD, 45 mA at the most | U23's 3.3 V |
| 5, 6 | RESET, STBYB | P1_64, P1_66 |
| 8, 9 | D0N, D0P | P3_57, P3_59 |
| 11, 12 | D1N, D1P | P3_63, P3_65 |
| 14, 15 | D2N, D2P | P3_75, P3_77 |
| 17, 18 | the clock, DCLKN, DCLKP | P3_69, P3_71 |
| 20, 21 | D3N, D3P | P3_81, P3_83 |
| 7, 10, 13, 16, 19, 22, 25, 30 | GND | — |
| 31, 32; 39, 40 | the backlight, LED−; LED+ | U30 (*The lights*), 0.27 A on two contacts of 0.5 A each |
| 33, 34 | L/R, U/D | open |
| 1, 4, 23, 24, 26–29, 35–38 | no connection | open |

The clock and D2 change places on the way: one of the two pairs crosses on another layer.

A tool that wants the touch (RVT70HSMNWC00) has it on a free branch of the sensors' I2C, its RST and
INT on two free 3.3 V pins, P1_48 and P1_50, not waking the module; drawn then.

## The heads' port

The head's raw data come into the RK3576's **FlexBUS1 in its slave mode: sixteen lines on the head's
own clock, 18.432 MHz, the packets in bursts under RTS and CTS** (*The module*, FlexBUS1;
[`WHY.md`](WHY.md), [`../netopyr/WHY.md`](../netopyr/WHY.md)). Ucho is the head on it: two RP2354B,
each sending its packets on a byte of its own, each on a UART of its own. A head of eight lines
takes D0–D7 and the first UART. **Every signal at 1.8 V,** straight between the module's pins and
the head's. The power is 3.3 V.

**J5, the cable to the head:** a flat cable of 40 wires, 0.5 mm apart, a ground after every four
data lines, the clock between two, at most 27 cm long for Ucho's 3.3 V
([`calc/power.out`](calc/power.out)). The connector **JUSHUO AFC01-S40FCA-00**, LCSC C262674: 0.5 A
a contact, 50 V (its sheet, *Ratings*). The 3.3 V comes in two branches of two contacts, each behind
a fuse of 0.5 A, U44 and U45; Ucho takes ~0.1 A of the first and ~0.06 A of the second.

**The cable of every such connector here** has its bare contacts on opposite faces at its two ends:
with the same connector at both, its contacts below and contact 1 on the left, seen from above with
its opening towards you (its drawing), it joins each contact to its own number, however the two
boards lie.

| J5 | signal | the Báze's pin | GPIO — function | dir |
|---|---|---|---|---|
| 1, 6, 11, 13, 18, 23, 27, 36 | GND | — | — | — |
| 2–5, 7–10 | D0–D3, D4–D7, the first byte | P2_21, P2_19, P4_26, P2_79; P2_77, P2_73, P2_69, P2_31 | GPIO3_D5, D4, D3, D0, C7, C6, C5, C4 — FlexBUS1 D0–D7 | ← |
| 12 | the head's clock | P2_51 | GPIO3_D6 — FlexBUS1 CLK | ← |
| 14–17, 19–22 | D8–D11, D12–D15, the second byte | P2_33, P4_45, P4_43, P4_57; P2_45, P2_37, P2_41, P4_24 | GPIO3_C1, C0, B7, A4, D7, GPIO4_A1, A0, GPIO3_D2 — FlexBUS1 D8–D15 | ← |
| 24 | RTS: the head has a burst | P4_30 | GPIO3_B2, pulled down; its interrupt also to the BUS_MCU | ← |
| 25 | CTS: the Báze is ready | P4_28 | GPIO3_B1, pulled down | → |
| 26 | the strobe | P4_47 | GPIO3_A5 — PWM1 CH1 M3, in step with the small ports' strobe | → |
| 28, 29 | the first UART: TX, RX | P3_35, P3_33 | GPIO1_C0, C1 — UART3 M2 | →, ← |
| 30, 31 | the second UART: TX, RX | P3_28, P3_30 | GPIO1_C4, C5 — UART4 M1 | →, ← |
| 32 | the reset, one for the head | P4_14 | GPIO3_B4 | → |
| 33 | SWCLK, one for the head | P4_16 | GPIO3_B5 | → |
| 34, 35 | SWDIO of the first, of the second | P4_18, P4_20 | GPIO3_B3, B6 | ↔ |
| 37, 38 | 3.3 V, the first branch, from U44 | — | — | → |
| 39, 40 | 3.3 V, the second branch, from U45 | — | — | → |

TX and RX are the Báze's. The order may still move by a place when the board is drawn, so that the
tracks do not cross; the counts stay.

**The packet, 1 032 bytes,** each from one of the two RP2354B, on that chip's byte of the bus: the
header, 512 reads of its sixteen lines (the microphones' bits as read) and a CRC-16, which the DMA's
sniffer works out as the bytes go (RP2350 datasheet, 12.6):

| byte | size | field | meaning |
|---|---|---|---|
| 0 | 1 | half | 0 = the first chip's sixteen lines, 1 = the second's |
| 1 | 1 | reserved | 0 |
| 2–5 | 4 | packet number | from the start, both chips counting from the same edge of the microphones' clock, so one number is one time in both; its first read is the number × 512; little-endian; wraps after 2³², ~99 hours at 12 000 packets a second |
| 6–1029 | 1 024 | the reads | 512 × 16 bits, little-endian |
| 1030–1031 | 2 | CRC-16 | CCITT (x¹⁶ + x¹² + x⁵ + 1, initial 0xFFFF) over bytes 0–1029 |

In the Báze's memory the two chips' bytes lie in turn; the Báze parts them, then checks each CRC.
Which of the two comes first the TRM does not say; it is fixed, and byte 0 shows it.

The head's kind is told once on its UART at the start; a lost packet shows in the numbers. **A
head keeps its own calibration** in a reserved part of its flash; which part, to choose.

**Loading the head:** a blank chip by the Báze itself, over SWD: one clock for both chips and a
data line for each, for both answer to the same number until their software sets another (RP2350
datasheet, DP_INSTID). A new firmware afterwards by the UART: the flash holds two versions, and the
chip goes back to the older when the new one does not start (5.1.7, 5.1.17).

**Open:** what is asked of Forlinx and Rockchip (*The module*, FlexBUS1); the cable's length; the
SWD from the module's own pins: OpenOCD does it on Linux (its `linuxgpiod` driver), its file for the
RP2350 is in Raspberry Pi's version; to try on the first head.

## The small ports — A to D

For a head that needs no parallel lines, and for a small unit beside a head. Every signal at 3.3 V,
straight between the module's pins and the unit's. **Each port gives the cell's rail and 3.3 V,
each through a fuse of its own,** so a fault in one unit leaves the rest running.

**J15–J18, ports A–D: a flat cable of 24 wires,** 0.5 mm apart, the same on all four, 10–20 cm,
sold ready-made. The connector **JUSHUO AFC01-S24FCA-00**, LCSC C262669, the heads' port's kind:
16.4 × 6.1 mm, 2.0 mm high; 0.5 A a contact, 50 V (its sheet, *Ratings* and the drawing).

| contact | signal | dir |
|---|---|---|
| 1–4 | the cell's rail, up to 1.2 A | → |
| 7, 8 | 3.3 V, up to 0.5 A | → |
| 5, 6, 9, 11, 16, 18, 23, 24 | GND | — |
| 10 | the strobe, through 330 Ω | → |
| 12, 13 | the UART: TX, RX | →, ← |
| 14 | the reset | → |
| 15 | BOOT, through 1 kΩ | → |
| 17, 19, 20, 21 | on port B alone, SPI: CLK, MOSI, MISO, CS | →, →, ←, → |
| 22 | on port B alone, the unit's data ready | ← |

TX and RX are the Báze's. **Ground stands on both sides of the 3.3 V and beside the rail:** a cable
pushed in askew, or one with its contacts turned round, shorts them to ground and trips the fuse.

| port | lines | who takes it |
|---|---|---|
| **A** | UART | Iljič on Netopýr; Ariadné's head; Jezevec's; Popov on Iskra |
| **B** | UART and SPI | Rys's head: its reports, ~5.6 Mbit/s, are more than a UART carries at 4; its power by J6, below |
| **C** | UART | Předseda's head on Iskra |
| **D** | UART1, which also wakes the RK3576 from its sleep (TRM Part 1 Rev 1.2, 6.3.4) | the radio, on any tool |

**The fuses, U60–U67: two TI TPS2553DBVR-1 a port** (SLVS841G; SOT-23-6; LCSC C111738), one from
SYS, one from U23's 3.3 V, each with 0.1 µF at its input: 2.5–6.5 V, 85 mΩ, 1.2 A on end. On an
overload a fuse holds the current at its limit, after ~7.5 ms switches off, and stays off until its
enable goes low and high again. The limit by R_ILIM: the rail's **19.1 kΩ**, 1.26–1.44 A; the 3.3
V's **47.5 kΩ**, 0.50–0.61 A. Each has an enable of its own, high from 1.1 V, 10 kΩ to GND: the rail
is on only for a unit that wants it, and Popov's amplifier goes off by its fuse alone. The fault
flags of all eight, of U48 and of the heads' port's two, open drain, on one line to P2_39, on the
pin's own pull-up: the port that stops answering is the one. The most a unit takes: Předseda's head,
1.0 A of the rail from an empty cell, where the fuse and the cable lose ~0.24 V
([`calc/power.out`](calc/power.out)).

**J6, the cell's rail for a large head, beside port B:** a flat cable of 30 wires, 0.5 mm apart, for
a head that takes more than a small port gives: Rys, whose data go by port B and which makes what it
needs on the spot. The connector **JUSHUO AFC01-S30FCA-00**, LCSC C262671, the same kind: 19.4 × 6.1
mm, 2.0 mm high. No other cable of the board has 30 wires, so none fits by mistake.

| contact | net |
|---|---|
| 1–7 | GND |
| 8–23 | the cell's rail from U48, up to 3.5 A |
| 24–30 | GND |

**The same from both ends:** a cable with its contacts turned round changes nothing, and the rail
and the ground cannot change places; one pushed in askew shorts the rail to ground, and U48 holds
it. At the most U48 lets through, 4.12 A, a contact carries 0.29 A of its 0.5, under the 70 % that
Hirose allows its own such connector when every contact is loaded (the FH12's catalogue, note 1).
The fuse and the cable lose 0.16 V at Rys's 2.2 A; at 3.5 A the head still gets 2.75 V from an empty
cell, against the 2.5 V its converter needs ([`calc/power.out`](calc/power.out)).

**The order:** a port is switched on with its lines low, the 3.3 V first, then the rail, then its
reset is raised; off the other way round. The strobe and BOOT are common to all four: each port has
its own resistor in them, so that little flows into a unit without power.

## The lights — the display's backlight and the scene's four LEDs

One part for both, its own switching stage and inductor, the current held as DC; the backlight's is
dimmed by a PWM the chip turns into a DC level — no chopped LED current, nothing to sing. **TI
TPS61169DCKR**, LCSC **C71045** (SC-70-5; a boost LED driver, 2.7–5.5 V in, a 40 V 1.8 A switch FET
with a 1.2 A minimum current limit, 1.2 MHz; its 204 mV reference chopped by the CTRL pin's PWM and
filtered — analog dimming, SNVSA40B: "eliminates the audible noise"; CTRL low = off). **Two of
them:**

| ref | job | nets |
|---|---|---|
| U30 | **the display's backlight** — the Riverdi's string, 9.0–10.2 V, 270 mA typical, 315 mA at most (its datasheet Rev 1.0) | VIN **SYS**; **R_FB 0.75 Ω** (204 mV / 0.75 Ω = 272 mA); CTRL from P1_68, PWM2 CH0 M1 (a 3.3 V pin; CTRL is high from 1.2 V and takes 7 V, SNVSA40B), 100 kΩ to GND |
| U31 | **the scene: four white LEDs in series** (below), ~11 V, around the camera in the strip, by J13 | VIN **SYS**; **R_FB 1.37 Ω**, 1 %, LCSC C422988: 149 mA, 136–162 mA by the reference's 188–220 mV (SNVSA40B), 1.6 W; CTRL from P1_52 (a 3.3 V pin, as U30's), **on or off**, 100 kΩ to GND |

**The switches' peaks** ([`calc/power.out`](calc/power.out)), against their limit, 1.2 A at the
least (SNVSA40B): the backlight's 1.0–1.1 A at SYS 3.5–3.3 V, but 1.2 A at the cell's end, 3.0 V,
with the string's highest voltage; so **below 10 % of the cell the backlight runs at half at the
most,** 0.66 A. The scene's at most 0.95 A. Around each, from TI's sheet (§7.2.2: L 4.7–10 µH, C_IN
≥ 1 µF, C_OUT 1–10 µF; OVP 36–39 V):
- **L: Sunlord SWPA4030S100MT**, 10 µH, I_sat 2.4 A, 1.5 A rated, DCR 130 mΩ, 4 × 4 × 3 mm,
  shielded — LCSC C38117, extended.
- **D: SS210**, 100 V 2 A Schottky, SMA — LCSC C14996, basic (0.85 V at 2 A); the sheet asks its
  reverse voltage above the open-LED protection (39 V).
- **C_OUT: 2 × 10 µF 50 V X5R 1206, Samsung CL31A106KBHNNNE** — LCSC C13585, basic; ~3.7 µF each
  at 12 V by Samsung's DC-bias curve, within the sheet's 1–10 µF. No polymer here: the sheet allows
  10 µF at most for the loop, and the LED current is DC.
- **C_IN: 10 µF 50 V (C13585)** at the VIN pin, and the C_P at SYS's branch end.
- **No choke on the output** (it would sit inside the current loop): a ferrite bead and 100 nF at
  the display's connector for the cable's edges.
- **The scene's LEDs stand on the strip's board,** LED+ and LED− on J13's cable (*The strip's
  board*): its connector bears 50 V, above the 39 V U31 may reach with the string open.

**The backlight's PWM at 100 kHz**, the top of TI's 5–100 kHz, above the band; only a logic level,
the LED current itself DC.

**The four LEDs: ams OSRAM OSLON SSL 80, GW CS8PM1.PM-LRLT-A434-1** (its sheet, version 1.5; LCSC
C2899115, 280 pcs; every type of the sheet fits the same pads). White, 4500 K, 3 × 3 mm, 2.2 mm
high, a beam of 80° over the camera's ~56°; 130–164 lm at 350 mA and 0.46 of it at 149 mA, so
~240–300 lm from the four. **On or off, not dimmed:** "Do not use below 100 mA", says the sheet.

## The communication module

No microSD (the records in the module's eMMC; the box has no slot). No wired headphones and no mains
antenna: headphones by Bluetooth through the communication module, the mains' period from the
discharges themselves.

| block | part | nets |
|---|---|---|
| **the communication module** — Wi-Fi to a phone, Bluetooth headphones | **Espressif ESP32-S31-WROOM-1U or -1,** N16R16V (datasheet pre-release v0.5): Wi-Fi 6 2.4 GHz, classic Bluetooth (A2DP) and LE Audio; 3.0–3.6 V. **The -1U takes the antenna's cable** (a first-generation socket: U.FL, MHF I; 10.2), 18.0 × 20.5 mm; the -1 has an antenna of its own and is 5 mm longer. **Their pads are the same** (figures 11-1, 11-2), so the board takes either: the module at the board's edge, its head over the edge, with no copper under it; the -1U's three pads more, for its pin ANT2 (62–64), left out | **USB 2.0, the RK3576's OTG1:** DP P1_92, DM P1_94 to its pins 55 and 54, 90 Ω differential; EN P1_80 (10 kΩ to GND); its BOOT, GPIO61, from P1_82 (open drain); its console, UART0, on test pads beside it, with GND; 3.3 V from U23 with a C_P |

**On Linux it is a network card and a Bluetooth adapter,** by Espressif's
[ESP-Hosted](https://github.com/espressif/esp-hosted-linux), whose driver names the S31 on USB at
High Speed; the Bluetooth's upper half runs on the RK3576. **OTG1 is a host at USB 2.0 alone:** its
ID (P1_98) open, its VBUSDET (P1_100) by 4.7 kΩ to 3.3 V (Radxa's NX4, schematic v1.11).

**The antenna lies inside, flat on the plastic wall:** ZIISOR TX2400-FPC-5015 (LCSC C454912),
2.4–2.5 GHz, 3 dBi, 50 × 15 mm, 120 mm of cable with an IPEX-1 plug, −40…+85 °C (its sheet). Its
place, and the radio's: `konstrukce/valenki.md`, *The rugged box*.

**The S31's strapping pins** (the chip's datasheet, pre-release v0.6, tables 3-1 and 3-3):
GPIO36, GPIO37 floating by default; GPIO60, GPIO61 weak pull-ups. GPIO61 low at reset, GPIO60
high, is the Joint Download Boot (by UART, USB or SPI); both low is not allowed. **BOOT is
GPIO61,** GPIO60 left on its pull-up; its UART0 is TX GPIO58, RX GPIO59 (ibid., the IO MUX
table). No other line on a strapping pin.

**The module is loaded from the Báze** ([`WHY.md`](WHY.md)): BOOT low, EN low and high, then the
loader in its ROM, over the same USB (the module's datasheet, 4.1). Its later versions may also go
by ESP-Hosted's own update (Espressif's `host_performs_slave_ota` example; for a Linux host and the
S31 to confirm).

## The buttons and the power key

- **Two key boards, one on each side of the display, right under the front foil.** The main board
  lies behind the display, 5.7 mm thick, and its pane, so its face is nearly a centimetre under the
  foil, out of a finger's reach. Each key board is about 35 × 100 mm, of two layers, joined to the
  main board by a flat cable of 10 wires: **J19** and **J20,** JUSHUO AFC01-S10FCA-00, LCSC C262659,
  the heads' port's kind, 9.4 × 6.1 mm, 2.0 mm high, the same at both ends.

  | contact | J19, the arrows' board | J20, the functions' board |
  |---|---|---|
  | 1, 7 | GND | GND |
  | 2, 3, 4, 5 | ▲, ▼, ◄, ► | OK, ESC, MENU, the trigger |
  | 6 | GND | the power key |
  | 8 | the labels' light, its cathodes, to Q11 | the same |
  | 9 | 3.3 V for the lights | 3.3 V for the lights |
  | 10 | open | the status LED |

- **Eight buttons**, each with a short and a long press (`SETTINGS.md`, *The buttons*): ▲ ▼ ◄ ►
  the four on one side of the display; OK, ESC, MENU and the trigger the four on the other
  (`README.md`, the box). **A snap dome under each:** a round pad and a ring around it in the key
  board's copper, the dome stuck over them, its press joining the two — a contact to ground, with a
  click. **Over them the front foil,** glued round a cut-out in the wall and sealing it; gloves and
  water do not matter. **Each on a module's pin at 1.8 V,**
  pulled up by the pin's own pull-up: ▲ ▼ ◄ ► on P3_39, P3_41, P3_45, P3_47; OK, ESC, MENU and
  the trigger on P3_40, P3_51, P3_53, P3_42. **100 nF at each, to GND** (X7R, 0402, by the dome's
  pad): with the pin's own pull-up, 10–50 kΩ (the RK3576 datasheet Rev 1.6, table 3-3; its current,
  20–180 µA at 0 V, table 3-4, gives 10–90 kΩ), τ is 1–9 ms. A press pulls the pin down at once; a
  release reaches 0.7 × DVDD after 1.2 τ, 1.2–11 ms. Bounces and spikes shorter than that are
  swallowed; the pins set as Schmitt inputs (hysteresis at least 0.1 × DVDD, table 3-4) keep the
  slow edge clean, and the firmware still debounces. The processor times the press and tells the
  short from the long.
- **Static:** the foil insulates and is glued all round, so no spark reaches a dome. What creeps in
  meets the 100 nF and **1 kΩ in each of the eight lines,** at the module's pin: 15 kV from a body's
  150 pF (IEC 61000-4-2) lift the 100 nF to ~22 V, and the resistor lets ~20 mA into the pin. A
  pressed line stands at 0.18 V at the most (the pull-up's 180 µA), under 0.3 × DVDD, 0.54 V. The
  same resistors stand between the pins and the lights' 3.3 V, should a cable be put in askew.
- **The labels lit from behind:** a yellow LED by each dome, nine in all, **Everlight
  19-213/Y2C-CQ2R2L** (0603, 591 nm, 1.7–2.3 V; LCSC C2986025), each with 1 kΩ from 3.3 V, ~1 mA;
  the resistor's value to match the foil. Their cathodes on **Q11,** MMBT3904 (LCSC C20526), its
  base through 1 kΩ from P3_48 (1.8 V), 100 kΩ to GND. Lit and dark with the display, or off by the
  settings; never chopped, so nothing radiates from the cables.
- **The status LED** by the power key, yellow-green, Everlight 19-213SYGC/S530-E2 (0603, 2 V; LCSC
  C2986027), 1 kΩ, from P1_46: lit while the display is dark and the tool is not off, so that a
  sleeping tool is told from one switched off; blinking while an otherwise dark tool charges. That
  the pin keeps its level through the RK3576's sleep, to check in Forlinx's BSP.
- **The power key, the tool's one main button,** on the functions' board, as a phone's: held ~2 s it
  switches the tool on, pressed while it sleeps it wakes it, held long it switches it off, held
  12–18 s it restarts it. A dome like the others, under the same foil, straight on the BQ25895's
  **QON** (its own 200 kΩ pull-up to the cell; SLUSC88C 7.5, 7.6, 8.2.10): held 1.25–2.25 s it ends
  the shipping mode, held 12–18 s with no adapter in it restarts SYS. **Through a diode each,** a
  common-cathode Schottky pair, **D52, Diodes BAT54C-7-F** (DS11005 Rev. 35-2; SOT-23, pins 1 and 2
  the anodes, 3 the common cathode on QON), the same press reaches **P3_52** (GPIO0_B0, 1.8 V, its
  pull-up, a wake-up), where the processor reads it and wakes by it, and the module's **PWRON_L**
  (P3_88, "power-on control", low active; Forlinx's manual V1.6, 2.6.2), for a forced off by the
  module's power chip: what that chip does with a short and a long press, asked of Forlinx. The
  diodes keep the cell's voltage on QON off the module's pins. Pressed, P3_52 sits at the diode's
  VF, at most 240–320 mV at 0.1–1 mA (DS11005, the electrical characteristics; the pin's pull-up
  gives at most 180 µA), ~0.35 V at −40 °C (its Figure 1): under 0.3 × 1.8 V = 0.54 V, the strictest
  VIL of the RK3576's 1.8 V pins (table 3-3); PWRON_L's threshold is Forlinx's. Released, each diode
  holds back the cell's voltage less the pin's: ~0.1 µA at 25 °C, ~2.5 µA at 75 °C (its Figure 2),
  into the pins' pull-ups, and from the cell in the shipping mode. 100 nF on QON as on the other
  buttons: it only slows a release, which the charger times in seconds.

## The Báze's own sensors

| ref | part | nets |
|---|---|---|
| U40 | **SHT45 in a probe on a cable** — a threaded probe body (M8 or M12 **(m)**) through the case's wall, the sensor out in the air; the SHT45-AD1F (its PTFE membrane) **(m)**; ±0.1 °C, ±1 % RH; I2C address 0x44 (SHT4x V7.3) | **J9**, JST SH, SM04B-SRSS-TB, LCSC C160404, in the order of the ready-made sensor cables (Qwiic, STEMMA QT): GND, 3V3, SDA, SCL → branch 3 of the sensors' I2C, a cable up to ~1 m. **The one part outside the case, so guarded:** its 3.3 V through a resettable fuse, BHFUSE BSMD0603-005-33V (LCSC C883087: 50 mA held, 150 mA trips, 3.8–30 Ω), so a dead short takes 0.87 A for a moment, which U23 carries beside the fullest tool's 1.78 A (3.2 A in its coil at SYS 3.0 V, 3.5 A its limit's minimum, SLVS916I), and then ~0.15 A; the sensor's heater at its "20 mW" at the most, 10 mA (SHT4x V7.3), under the fuse's 50 mA; ST USBLC6-2SC6 (LCSC C7519) at J9 on SDA, SCL and the 3.3 V against static; for the air's absorption of ultrasound (`../netopyr/calc/air.py`) |
| U41 | **Meskernel LDL-S** — a visible red laser, 650–660 nm, class II, < 1 mW; 0.03–80 m, ±(1 mm + D/10 000); measuring on its own, 5 Hz, or 30 Hz to 10 m; 3.5–4.2 V (4.0 V recommended), < 80 mA measuring, < 35 mA with the laser on, < 15 mA standing by, < 8 µA shut down; 16.57 × 17.03 × 7.01 mm, 2 g; −10 to 50 °C (Meskernel's parameter table). Its UART TTL at 3.3 V, 115 200 baud; a frame of 9 bytes, 0x59 0x59, the distance in mm little-endian, the sum of bytes 0–7 its check, sent continuously by default (Meskernel's LDL-S article, meskernel.net). Its five lines (Meskernel's LDL-S integration article): VCC, GND, TXD, RXD and **PWREN, high (≥ 2.0 V) to run**; 8N1, 4 800–115 200 baud; single and continuous measuring by command, the commands' bytes not given. The order of its pins as the LDL-T's (its manual's Figure 4-1, 8 pins: 1 VCC, 2 PWREN, 3 GND, 4 TXD, 5 nRST, 6 RXD, 7–8 none; 10 kΩ pull-ups on TXD and RXD), not confirmed for the LDL-S; its connector, its kind and pitch, not found | on the strip's board, by J13 (*The strip's board*): UART7 M0 (*The FET3576-C's pins*); 4.0 V from U46; **PWREN from P1_58** (10 kΩ to GND), raised after U46 is on and dropped before it goes off, so the module is never fed through it |
| U42 | **ST LSM6DSV16XTR** (DS13510 Rev 4; LCSC C5267406) — accelerometer and gyroscope, its own orientation (SFLP), finite-state machine and machine-learning core; on I2C alone, its interrupts not wired; on U23's 3.3 V; rigid on the board near its middle | the sensors' I2C itself, before the switch, for it is on the board and never off; SDO/SA0 to GND: **address 0x6A** (5.1.2) |
| U43 | **InfiRay Tiny1-C, Gradusnik** — a thermal camera core, 256 × 192, ~25 frames/s, a lens of ~56° to match the camera; in the cameras' strip under the camera, its axis parallel to the camera's, behind a germanium window or an open hole. Its interface by InfiRay's hardware interface table V1.1 (`TINY1C项目_硬件接口资料_V1.1.xlsx`, in Dan Julio's iCam, github.com/danjulio/icam): a JAE WP7B-S040VA1, 40 pins, 0.4 mm; the picture on SPI or an 8-bit DVP, the commands on I2C, both at 3.3 V, no CSI and no USB; VDD33 3.15–3.45 V, 200–250 mA, 350 mA while the shutter moves; VDD50 4.5–5.5 V, ≤ 23 mA, its noise ≤ 200 µV from 1 Hz to 50 kHz; imaging from −40 to +80 °C, 240 mW typical, 600 mW while the shutter moves (InfiRay's product page); RS_nRST low active, 24.9 kΩ up inside; its programming pins (RS_SPI_*) left open | **SPI0 M0**, its CS a GPIO (P4_1), mode 3, 26.67 MHz as iCam runs it (`main/system_config.h`); branch 2 of the sensors' I2C, at 0x3C (the SDK's 0x78, iCam `components/tiny1c/data_rw.h`); RS_nRST from P4_2; VDD33 from U23 through U47; VDD50 4.7 V from U49 (*Power*) beside it, running with U47; all by J12 (*The strip's board*) |

**The sensors' I2C — I2C5 M2, SCL P4_44, SDA P4_42, with a switch, U26:** TI TCA9548APWR (SCPS207H;
TSSOP-24; LCSC C130026, 14 947 pcs), 3.3 V, address 0x70. It joins one branch at a time to the bus
and parts the others from it, so a part switched off, or one whose cable is broken, holds down
nobody else, and two cameras may share one address. It starts with all of them parted; a branch
that hangs is let go by its RESET, **P4_40,** 10 kΩ to 3.3 V. Linux knows the chip and makes a bus
of each branch.

| branch | part | address | its 2.2 kΩ pull-ups to |
|---|---|---|---|
| — | U42, the IMU, before the switch | 0x6A | U23's 3.3 V |
| 0 | the strip's camera, J7 | 0x36 | U23's 3.3 V |
| 1 | Netopýr's own camera, J14 | 0x36 | U23's 3.3 V |
| 2 | the thermal camera, J12 | 0x3C | its own 3.3 V behind U47, off with it |
| 3 | the air probe, J9 | 0x44 | its own 3.3 V behind the fuse |
| 4–7 | free, on pads | | |

Each branch is parted again after its message (Linux's `i2c-mux-idle-disconnect`). The bus runs at
100 kHz for the probe's cable: five registers of a camera's exposure take ~4 ms with the switching.

- **The rangefinder's optics** (`konstrukce/valenki.md`): two openings in the mask before its two
  lenses, a baffle between them, or no glass at all; its axis parallel to the camera's and close
  to it; the dot seen in the picture calibrates the offset once.
- **The thermal picture is laid on the camera's**, the parallax of a few cm taken out by the
  rangefinder's distance; on Linux by a driver of ours for the SPI stream and the I2C commands,
  iCam's `components/tiny1c` (for the ESP32) the example.
- **The thermal camera's own connector,** on the strip's board: by InfiRay's table a JAE
  WP7B-S040VA1 (0.4 mm, two rows of 20; LCSC C3641249, Digi-Key marks its R8000 version not
  recommended for new designs) or its plug, the WP7B-P040VA1, whichever the camera's flex does not
  carry. The flex's length and its half of the pair are asked of InfiRay.

## The audio microphone

One audio microphone for every tool, into the RK3576's PDM interface. **It stands in the cameras'
strip,** on its board with the LEDs, so it hears what the tool is aimed at: a knock, water, a
machine. It is proof against dust and water by itself, IP57, so it needs a hole in the front and a
gasket, no membrane.

| ref | part | nets |
|---|---|---|
| MK1 | **Infineon IM72D128V01XTMA1** (its product brief v02_00: PDM; from 20 Hz; 72 dB(A) signal to noise; −36 dBFS at 94 dB SPL, 128 dB SPL at 10 % distortion; 1.62–3.6 V, 980 µA at 3.072 MHz; 4 × 3 × 1.2 mm, its port in the bottom); LCSC C5119248, 2 195 pcs; by J13 (*The strip's board*), 33 Ω in the clock at the Báze's end | CLOCK ← **PDM0 CLK1 M3** (P1_76), DATA → **PDM0 SDI1 M3** (P1_78), SELECT to GND, VDD 3.3 V from U23 through 100 Ω, 0.1 µF at it |

Its clock 3.072 MHz, the brief's own figure, from the RK3576 (`KURANTY.md`).

## The beeper

| ref | part | nets |
|---|---|---|
| BZ1 | **Murata PKLCS1212E40A1-R1,** a passive piezo sounder (JGB40-1585B: 12 × 12 × 3 mm; 75 dB at the least at 10 cm from 3 V peak to peak at 4 kHz; to 25 V peak to peak, never DC; −40 to +85 °C; it may not be washed); LCSC C441747, 1 749 pcs; its tone from our PWM, so the patterns, the pitch and the volume are the firmware's (`SETTINGS.md`, *Sounds*) | from U22's 5.2 V through Q10; 1 kΩ across it, which empties it at each half of the period and takes what a fall makes it give |
| Q10, R | an NPN, MMBT3904, LCSC C20526; 1 kΩ into its base, 100 kΩ base to GND | base from **P2_65, PWM2 CH5 M0** (1.8 V) |

**How loud:** 5.2 V in place of the sheet's 3 gives 80 dB at 10 cm, 68 dB at 40 cm, at 4 kHz, less
elsewhere. **The box is watertight, so it sounds through a hole of its own,** close before it,
under a stick-on waterproof acoustic membrane (`konstrukce/valenki.md`, *The rugged box*). Such a
membrane takes under 2 dB at 1 kHz from a microphone (Gore GAW334, its datasheet); what it takes
from a sounder at 4 kHz, to try on the bench.

**Matjugalnik, the tool's one sound,** is this beeper and the Bluetooth headphones, one unit: no
head has a speaker or a beeper. The headphones' sound goes to the communication module as Bluetooth
data on its USB (*The communication module*). Where a head asks for it, the pitch and the rhythm
follow its signal, a tone that follows the hand. No beep while Netopýr's head measures: its
harmonics would reach the map. A head that listens to magnetic fields is not disturbed — the beeper
has no magnet and no coil, and its wires' loop lies 9–15 dB under Jezevec's noise at 1 m even on a
measured tone (`calc/speaker.py`, rough).

## The knocker's output — J8

Datel's knock stands on the Báze: J8 with Q50, D50, R50, R51, C50 and D51, fed from the cell's rail
behind U48, so a short in the coil trips nothing else; the gate from P2_13 (PWM0 CH0 M0). The parts
and their reasons: `../netopyr/HARDWARE.md`, *Datel — the knock*.

## The radio — on port D

An optional sub-GHz radio (869.4–869.65 MHz, LoRa): **a RAKwireless RAK3172-T-8-SM-I,** a module
with a UART and a socket for the antenna's cable (IPEX), on a small board of its own with port D's
connector. **Its antenna lies inside, flat on the plastic wall:** Molex 211140-0100, 38 × 10 mm, 100
mm of cable with an MHF plug, 0.3 dBi and over 55 % of the power out at 868 MHz (its specification
AS-2111400100). The firmware asks for it at the start and uses it if fitted. It lives on the port's
3.3 V; the port's reset goes to its RST and BOOT to its BOOT0, so the processor resets it and loads
its firmware over the same UART.

**The RAK3172-T** (an STM32WLE5 with a TCXO; RAKwireless's *RAK3172 WisDuo LoRaWAN Module
Datasheet*, its *RUI3 AT Command Manual* and its *Low-Level Development* guide, pages of
docs.rakwireless.com):

- **The frames:** its LoRa P2P mode, by AT commands on the UART — the frequency 150–960 MHz to
  the hertz, the spreading factor 5–12, the bandwidth 125, 250 or 500 kHz, the code rate, the
  preamble, the sync word; up to 256 bytes a frame. It listens all the time and may send
  (`AT+PRECV=65533`).
- **The power:** 5–22 dBm, set by a command; **sent at 20 dBm**, the level its datasheet gives the
  current for (87 mA), within the band's 500 mW e.r.p.
- **The supply:** 2.0–3.6 V; 87 mA sending at 20 dBm, 5.22 mA listening, 1.69 µA asleep.
- **It works** from −40 to +85 °C; with the CE mark.
- **Its lines** (the datasheet's pin table): UART2, pin 1 RX and pin 2 TX, for the commands and
  for loading its firmware; RST pin 22; BOOT0 pin 21, high for the loader. The loader is the
  STM32WL's own on UART2, BOOT0 high at the reset (the *Low-Level Development* guide, *Uploading
  the FW Generated Using STM32CubeProgrammer*); from Linux `stm32flash`, which knows the STM32WLE5
  (its `dev_table.c`, 0x497).

## Switching the power — sleep, self-off, off

What is not needed is not switched on; each part goes off after its own time; what is on sleeps
in its own low-power mode, set up and ready; after a while the tool switches itself off whole. On
again by the power key held ~2 s. Every time and level is a row of the settings table
(`SETTINGS.md`, *Power*).

| what | how it is switched | pin |
|---|---|---|
| **U23**, the Báze's 3.3 V | its EN from the module's CARRIER_BOARD_EN, high once the module runs (3.3 V, 10 kΩ up; Forlinx's manual V1.6, 3.5.1), so U23 starts and falls with it | P3_87 |
| **U22**, the 5 V | EN to SYS: on while the battery switch is closed | — |
| the heads' port's 3.3 V, its two branches | **U44, U45,** the small ports' 3.3 V fuse: TPS2553DBVR-1 with 47.5 kΩ, 0.50–0.61 A, latching off; 10 kΩ to GND | P4_10, P4_12 (1.8 V) |
| the rangefinder | **U46**, its LDO (*Power*), by its EN; 10 kΩ to GND | P1_54 (3.3 V) |
| the thermal camera's 3.3 V, and its 4.7 V | **U47, TI TPS22918DBVR** (SLVSD76C; SOT-23-6; LCSC C131941): 71 mΩ at most, ON high from 1 V, 10 kΩ to GND; 1 nF at CT (LCSC C1588), so that its output rises in ~1.7 ms and the 47 µF behind it take less than 0.1 A; QOD to its output, which empties them when it goes off; U49 (*Power*) runs with it | P4_5 (3.3 V) |
| the small ports, each its cell's rail and its 3.3 V | **U60–U67**, a fuse for each (*The small ports*); 10 kΩ to GND | ports D, B, C, A: the 3.3 V P2_35, P2_53, P2_59, P2_67; the rail P2_43, P2_55, P2_61, P2_75 (1.8 V) |
| the cell's rail for a large head on J6 and for the knocker on J8 | **U48, TI TPS2557DRBR**, a fuse from SYS (SLVS931B; VSON-8, 3 × 3 mm; LCSC C130056): 2.5–6.5 V, 22 mΩ, EN high from 1.1 V; the limit by R_ILIM **28.7 kΩ**, 3.52–4.12 A; Rys takes ~2.2 A from an empty cell, its motor not counted yet. It does not latch: it holds the current at its limit, raises its flag after 6–13 ms, and the processor drops its enable. With J6 shorted and every other peak at once the cell gives 8.8 A, under the 9 A at which the BQ25895 opens its switch ([`calc/power.out`](calc/power.out)); 10 kΩ to GND | P4_32 (1.8 V) |
| the fault flags of U44, U45, U48 and U60–U67 | open drain, one line, on the pin's own pull-up | P2_39 (1.8 V) |
| the communication module | its EN, 10 kΩ to GND; BOOT left to its own pull-up | P1_80; BOOT P1_82 |
| the strip's camera, Netopýr's own | their enables, 10 kΩ to GND each | P4_38, P4_46 |
| the backlight, the scene's LEDs | U30's and U31's CTRL, 100 kΩ to GND each | P1_68, P1_52 (3.3 V) |
| the buttons' labels | Q11, 100 kΩ from its base to GND | P3_48 (1.8 V) |
| **the whole tool** | **the BQ25895's shipping mode** by I2C (BATFET_DIS): its battery switch opens and nothing else — the chip sleeps on the cell with its settings kept, so SYS and with it U22, U23, the lights' drivers and the knocker are without voltage; on the cell stay the charger (12–23 µA), the gauge (7 µA, 12 at most, in its hibernate mode — 19-8726 Rev 0, the electrical characteristics; that it goes there by itself to confirm) and the RTC, U25, on its backup supply (230 nA, its Application Manual Rev 1.3, 4.2.3). Left by the power key (QON) or by the charging cable; with the cable on, SYS is fed from it (*off, on the cable*, below) | the main I2C |

| state | what happens | after (settable in the menu) |
|---|---|---|
| **on** | everything the tool needs up; a head not plugged, or a part not wanted, never switched on | — |
| **asleep** | the display and its backlight off (they go off sooner by their own times), the lights off; the camera, the head, the module in their own sleep or standby, under voltage, the IMU in its power-down by I2C; the rangefinder and the Tiny1-C off at their supplies (U46; U47 and U49); the RK3576 in its sleep, its RAM kept | **T1** without a button — 2 min by default |
| **woken** | the power key — back to **on** in moments, nothing set again | — |
| **off** | the RTC's alarm wakes the processor from its sleep (on GPIO0, TRM Part 1 Rev 1.2, 6.3.4), it finds the time is up, saves what is open and puts the BQ25895 into shipping mode; the cell's drain ~19–35 µA with the gauge and the RTC | **T2**, counted from the last button — 20 min by default (1–60 min) |
| **on again** | the power key held ~2 s (QON low for tSHIPMODE, 1.25–2.25 s, SLUSC88C 7.6) | — |
| **off, on the cable** | the cable starts a tool that was off, for the charger closes its switch by itself (8.2.10.2); the processor finds the cable on and the key not pressed, and only charges: the display, the lights and the heads stay off, the module idles, the status LED blinks and stays lit when the cell is full (Linux's LED trigger `charging-blink-full-solid`). Switched off with the cable on, the tool goes into the same state. The power key switches it on; the cable pulled (the charger's INT), it goes into the shipping mode | — |
| **off by the key** | the power key held long: the processor reads the long press on P3_52, saves and puts the BQ25895 into shipping mode | — |
| **a hung tool** | **off:** the module's power chip on PWRON_L may switch the module off by itself after a long press, as a phone's does — not in Forlinx's manual, asked of them; the charger cannot, its shipping mode being set by I2C alone (SLUSC88C 8.2.10.1). **Restart:** held past 12–18 s (tQON_RST) with no adapter in, the BQ25895 itself opens its switch for 350–550 ms and closes it again, and the module starts anew (8.2.10.3) | — |

**The rules of switching:**
- **While the processor is in reset every pin is an input**, so every switch and enable above has
  its resting level by a resistor: off. Only U23 comes up by itself, with the module's
  CARRIER_BOARD_EN.
- **Before a rail is switched off, the lines into it go low or open** (a UART's idle-high TX, a chip
  select, a reset's pull-up) — else the part is fed through its pins.
- **Going to sleep, the heads first:** the Báze says "sleep" on the UART, the head stops the
  microphones' clock and its sending and answers; only then the Báze sleeps. Waking: a byte on
  the UART.
- **The tool's empty is the gauge's 0 %** (VE ~3.0 V, the cell's cut-off under load): the
  processor saves and puts the tool into shipping mode; below 10 % the load is shed. A start with
  no cable and the cell at its empty goes straight back to shipping mode (a cell rebounds when its
  load is cut). The voltage alert, filtered, and the charger's own cut-off lie below, the guards.

## The FET3576-C's pins

The Báze's signals on the module's four connectors, P1–P4, by Forlinx's pin table (its manual V1.6,
2.6.2); each function checked against the ball's list in the RK3576 datasheet Rev 1.6, table 2-1, by
a script: 103 pins, none twice, no controller on two pin sets.

- **By the module's two long edges:** P1 and P3 lie along one, P2 and P4 along the other (the
  module's photographs in Forlinx's manual, 2.1). Each unit's lines leave by one edge, side by
  side: by P2 and P4 the heads' port, the small ports, the cameras with the sensors' I2C and the
  thermal camera; by P1 and P3 the display, the buttons, the main I2C with its chips' interrupts,
  the communication module, and what J13 takes to the strip: the lights, the audio microphone, the
  rangefinder. J13 stands at that edge and its flat cable goes round, not the tracks. **Under the
  module only the head's two UARTs cross,** four slow lines together, from P3 straight to the other
  edge.
- **Four pins come through a converter on the module, and nothing is on them:** P4_29 and P4_31,
  CAN0 in Forlinx's table, through "a level-shifting chip" with pull-ups of 10 kΩ and 1.5 kΩ
  (3.5.12); P2_29 and P2_71 by their level, 1.8 V, for the rest of their groups, GPIO0_B4–D5 and
  GPIO4_C, stands at 3.3 V ([`WHY.md`](WHY.md#the-pins-and-the-links)).
- **The levels:** at 1.8 V the heads' port, the buttons, the open-drain flags of the gauge, the
  clock and the fuses (on the pins' own pull-ups), the labels' light, the beeper; everything else at
  3.3 V, the charger's INT with it. An enable stands on either: the load switch is high from 1.0 V
  (SLVSD76C), the fuses from 1.1 V (SLVS841G, SLVS931B), the rangefinder's LDO from 0.9 V
  (*Power*), and each takes 3.3 V. **No translator:** every line goes to a pin of its own level, the
  strobe to two ([`WHY.md`](WHY.md#the-pins-and-the-links)). A part of another voltage added later
  gets a translator of its own on a free 1.8 V pin.
- **The strobe on two pins,** 1.8 V for the heads' port and 3.3 V for the small ones: two channels
  of PWM1, set alike and started by one write to their common start (TRM Part 1 Rev 1.2, 34.6.5).
- **The wake-ups on GPIO0:** the RK3576's deepest sleep, power mode 0, "can be waked up by GPIO
  interrupt triggered by PMUIO" alone; power mode 1 also by GPIO0, UART1, the USB's detect, the
  PMU's timer and others (TRM Part 1 Rev 1.2, 6.3.4 and PMU_WAKEUP_INT_CON). So the power key, the
  charger, the gauge and the clock stand on GPIO0, and the radio, on port D, on UART1.
- **While the processor is in reset** every switch rests off by its resistor and BOOT rests at
  run by its 10 kΩ. The 3.3 V reset lines start on the pins' own pull-downs (`_d` in the
  datasheet's table 2-1), against the units' pull-ups: a unit may wait in its reset until the
  firmware raises its line.

**By P2 and P4:**

| signal | pin | GPIO — function | V | to |
|---|---|---|---|---|
| the head's lines D0–D7 | P2_21, P2_19, P4_26, P2_79, P2_77, P2_73, P2_69, P2_31 | FlexBUS1 D0–D7 (*The module*) | 1.8 | the heads' port |
| the head's lines D8–D15 | P2_33, P4_45, P4_43, P4_57, P2_45, P2_37, P2_41, P4_24 | FlexBUS1 D8–D15 (*The module*) | 1.8 | the heads' port |
| the head's clock | P2_51 | FlexBUS1 CLK (*The module*) | 1.8 | the heads' port |
| the heads' port's 3.3 V, two branches | P4_10, P4_12 | GPIO3_C2, C3 (10 kΩ to GND) | 1.8 | U44, U45 EN |
| the head's reset | P4_14 | GPIO3_B4 (pulled down: in reset until the firmware raises it) | 1.8 | the heads' port |
| the head's SWCLK; its two SWDIO | P4_16; P4_18, P4_20 | GPIO3_B5; B3, B6 | 1.8 | the heads' port |
| CTS, the Báze → the head | P4_28 | GPIO3_B1 (pulled down: low, not ready, while the module starts) | 1.8 | the heads' port |
| RTS, the head → the Báze | P4_30 | GPIO3_B2 (pulled down: low while the head is off); its interrupt also to the BUS_MCU (GPIO3_EXP3) | 1.8 | the heads' port |
| the cell's rail to J6 and J8 | P4_32 | GPIO3_A7 (10 kΩ to GND) | 1.8 | U48 EN |
| FlexBUS1's CSN | P4_34 | GPIO3_D1 — FLEXBUS1_CSN_M2 | 1.8 | a test point (*The module*) |
| the heads' port's strobe | P4_47 | GPIO3_A5 — PWM1 CH1 M3 | 1.8 | the heads' port |
| the small ports' strobe | P4_62 | GPIO2_C2 — PWM1 CH2 M2 | 3.3 | ports A–D |
| BOOT, one for the small ports | P4_39 | GPIO0_C6 (10 kΩ to GND: run) | 3.3 | ports A–D |
| port A: TX, RX; reset | P4_56, P4_60; P4_58 | GPIO2_D2, D3 — UART6 M1; GPIO2_D1 | 3.3 | port A |
| port B: TX, RX; reset | P4_11, P4_15; P4_33 | GPIO0_C1, C2 — UART8 M2; GPIO0_B6 | 3.3 | port B |
| port B: SPI CLK, MOSI, MISO, CS; data ready | P4_19, P4_23, P4_17, P4_21; P4_35 | GPIO4_C7, C5, C6, C4 — SPI4 M0; GPIO2_D6 | 3.3 | port B |
| port C: TX, RX; reset | P4_52, P4_54; P4_48 | GPIO2_C1, C0 — UART9 M0; GPIO2_C5 | 3.3 | port C |
| port D: TX, RX; reset | P2_11, P2_1; P2_3 | GPIO0_B7, C0 — UART1 M0; GPIO0_C3 | 3.3 | port D |
| the 3.3 V of ports D, B, C, A | P2_35, P2_53, P2_59, P2_67 | GPIO4_B5, A5, B3; GPIO0_A0 (10 kΩ to GND) | 1.8 | four of U60–U67, EN |
| the rail of ports D, B, C, A | P2_43, P2_55, P2_61, P2_75 | GPIO4_B4, A3, B1; GPIO0_A5 (10 kΩ to GND) | 1.8 | the other four, EN |
| the fuses' fault flags | P2_39 | GPIO4_B0 (open drain, its pull-up) | 1.8 | U44, U45, U48, U60–U67 |
| the strip's camera's enable | P4_38 | GPIO2_C4 (10 kΩ to GND) | 3.3 | J7 CAM_IO0 |
| the sensors' switch's RESET | P4_40 | GPIO2_C3 (10 kΩ to 3.3 V) | 3.3 | U26 |
| the sensors' I2C SDA, SCL | P4_42, P4_44 | GPIO2_C7, C6 — I2C5 M2 | 3.3 | U42 0x6A, the switch U26 0x70 and its branches |
| Netopýr's own camera's enable | P4_46 | GPIO2_D0 (10 kΩ to GND) | 3.3 | J14 CAM_IO0 |
| the cameras' data | P4 | MIPI CSI1 and CSI3, two lanes and the clock each (*The cameras*) | — | J7, J14 |
| the Tiny1-C's SPI CLK, MOSI, MISO, CS | P4_3, P4_9, P4_4, P4_1 | GPIO0_C7, D0, D1 — SPI0 M0; CS a GPIO, C5 | 3.3 | U43 |
| the Tiny1-C's reset; its supply | P4_2; P4_5 | GPIO0_B5; GPIO2_D5 (10 kΩ to GND) | 3.3 | U43 RS_nRST; U47 ON |
| the beeper | P2_65 | GPIO4_A2 — PWM2 CH5 M0 (100 kΩ to GND) | 1.8 | Q10, BZ1 |
| the knock | P2_13 | GPIO0_C4 — PWM0 CH0 M0 (100 kΩ to GND) | 3.3 | J8's gate |
| the console | P2_7, P2_9 | GPIO0_D4, D5 — UART0 M0, Rockchip's debug UART | 3.3 | test pads |

**By P1 and P3:**

| signal | pin | GPIO — function | V | to |
|---|---|---|---|---|
| the head's first UART: TX, RX | P3_35, P3_33 | GPIO1_C0, C1 — UART3 M2 | 1.8 | the heads' port |
| the head's second UART: TX, RX | P3_28, P3_30 | GPIO1_C4, C5 — UART4 M1 | 1.8 | the heads' port |
| the display | P3 | MIPI DSI, four lanes and the clock | — | J4, the Riverdi |
| the panel's RESET, STBYB | P1_64, P1_66 | GPIO2_B4, GPIO3_A2 | 3.3 | the Riverdi (VIH 0.7 × VDD) |
| the backlight | P1_68 | GPIO4_C2 — PWM2 CH0 M1 (100 kΩ to GND) | 3.3 | U30 CTRL |
| the main I2C SCL, SDA | P1_70, P1_72 | GPIO3_A0, A1 — I2C7 M1 | 3.3 | BQ25895 0x6A, MAX17055 0x36, the RTC 0x51: the board's own, never off |
| the charger's INT | P1_74 | GPIO0_D2 (open drain, its pull-up, a wake-up) | 3.3 | BQ25895 INT |
| the gauge's ALRT | P3_54 | GPIO0_B1 (open drain, its pull-up, a wake-up) | 1.8 | MAX17055 ALRT |
| the RTC's alarm | P3_90 | GPIO0_A7 (open drain, its pull-up, a wake-up) | 1.8 | U25's INT |
| the scene's LEDs | P1_52 | GPIO4_C0 (100 kΩ to GND) | 3.3 | U31 CTRL |
| the rangefinder's supply | P1_54 | GPIO3_A3 (10 kΩ to GND) | 3.3 | U46 EN |
| the rangefinder's TX, RX | P1_56, P1_60 | GPIO2_B6, B7 — UART7 M0 | 3.3 | U41's RX, TX |
| the rangefinder's PWREN | P1_58 | GPIO4_C3 (10 kΩ to GND) | 3.3 | U41's PWREN |
| the microphone's CLK, DATA | P1_76, P1_78 | GPIO2_B3, B2 — PDM0 M3 CLK1, SDI1 | 3.3 | MK1 |
| the S31's EN | P1_80 | GPIO2_B1 (10 kΩ to GND) | 3.3 | the S31's CHIP_PU |
| the S31's BOOT | P1_82 | GPIO2_A6, open drain | 3.3 | its GPIO61 |
| the buttons ▲ ▼ ◄ ► | P3_39, P3_41, P3_45, P3_47 | GPIO1_B7, B6, D0, D1 (their pull-ups) | 1.8 | the domes |
| OK, the trigger, ESC, MENU | P3_40, P3_42, P3_51, P3_53 | GPIO1_C6, C7, D2, D3 (their pull-ups) | 1.8 | the domes |
| the power key | P3_52 | GPIO0_B0 (a wake-up, its pull-up), through a diode | 1.8 | the power key's dome, on QON |
| the labels' light | P3_48 | GPIO1_D5 (100 kΩ to GND) | 1.8 | Q11 |
| the status LED | P1_46 | GPIO2_B0 | 3.3 | J20 |

**The module's own pins** (Forlinx's manual V1.6, 2.7 and 3.5):

| pin | signal | on the Báze |
|---|---|---|
| P3_91, 93, 95, 97, 98, 99, 100 | VCC_DCIN, 5–13 V | U22's 5.2 V |
| P3_87 | CARRIER_BOARD_EN, high once the module runs (3.3 V, 10 kΩ pull-up) | U23's EN |
| P3_10 | PMIC_VDC: open, the module starts on power | open |
| P3_88 | PWRON_L, the on/off input, low active | the power key through a diode |
| P2_100 | RESET_L, low active | a small button to GND, inside |
| P1_28 | SARADC_VIN0_BOOT: the module's 10 kΩ pull-up boots eMMC then USB; low at power-on is Maskrom, loading over USB | a small button to GND, inside: ESD, 100 Ω, 1 nF at the pin (3.5.3) |
| P1_30 | SARADC_VIN1, RECOVERY: low at power-on (the module's 10 kΩ to 1.8 V) | a pad to GND |
| P3_14, 16, 18, 20 | USB2 OTG0 ID, VBUSDET, DM, DP | J3; ID open, VBUSDET by its divider |
| P1_92, 94, 98, 100 | USB2 OTG1 DP, DM, ID, VBUSDET | the S31's USB; ID open, VBUSDET by 4.7 kΩ to 3.3 V |

**The SD group** (P1_3–P1_13, the RK3576's VCCIO1) is left unused, so nothing hangs on its supply;
P3_90 high at power-on gives it to JTAG (Forlinx, 3.5.4), TMS on P1_11 and TCK on P1_13, for the
bench.

**Free** ([`pins.svg`](pins.svg)): the SD group, P1_3–P1_13, left to JTAG (above); four at 3.3 V,
P1_48 and P1_50 (GPIO2_A7, B5), P4_7 and P4_37 (GPIO2_D4, D7); eight at 1.8 V, a whole I2C9 M1 on
P3_27 and P3_29 and a whole I2C6 M1 on P3_34 and P3_36 among them, the rest P2_49, P3_92, P4_49 and
P4_61 (GPIO4_A7, B2; GPIO3_A6, B0). GPIO1_D4 (P3_46) is not counted until Forlinx says which
ball it is (*The module*); the four behind the module's converters stay empty (above).
P2_5 (GPIO0_B4) is no pin of ours: "Occupied by the SoM and not available" (Forlinx's
table, 2.6.2). GPIO0_A2 (P3_94) is the 32 kHz input and stays alone.

## The board — its shape and layers

One board of four layers, every part on the side of the head. Its plan, seen from the front, is
[`board.svg`](board.svg): [`calc/board.py`](calc/board.py) lays the large parts out by their sheets
and checks that nothing collides; they take 73 of its 161 cm². The exact places are the drawing's;
what binds it is here:

- **In the box:** behind the display, the cell upright beside it at one side of the box, the
  cameras' strip at the other. 147.5 × 103 mm, with an ear at each upper corner, and 16 mm more
  under the strip for J3 and J19. Five M3 screws, all clear of the display's outline.
- **The depth behind the display, ~13.5 mm:** 3 mm free, the board, and J1 the highest on it, 8.8
  mm. The head's boards and cables come in front of that.
- **The display's flex through a slot** of 23.3 × 3.5 mm in the board, turned round the slot's edge
  and down into J4: 78 of its 80 mm. The 3 mm behind the display are for the flex's own parts, up to
  2.6 mm thick (Riverdi's drawing), and for the pins of J1 and J8.
- **The module upright beside the strip,** P4 and P2 toward it, P3 and P1 toward the middle, P4 and
  P3 up. So the cameras' lanes are short, the display's pairs reach J4 in their order, the clock and
  D2 crossing once, and the 5.2 V pins lie by U22.
- **The heads' connectors along the upper edge,** opening downward, their fuses under their cables:
  nothing over 1.3 mm high within 8 mm of an opening.
- **The top wall is the antennas'** (`konstrukce/valenki.md`, *The rugged box*): the board's upper
  edge stays 12 mm from it, the communication module at that edge.
- **The heat:** an aluminium sheet over the module, 99 × 70 × 1.5 mm, painted, on posts of its own,
  with a thermal pad of 1 mm on the processor; Forlinx's own board has holes for a heat sink too
  (3.2). At work, the backlight full, the processor is ~50 K over the air outside, without the sheet
  ~71 K; the cell 13 K, the display 36 K ([`calc/heat.out`](calc/heat.out), a rough estimate). The
  processor's junction takes 125 °C at the most.
- **The layers:** four, as Forlinx's own carrier board has (3.2): JLCPCB's JLC04161H-3313, the
  second all ground, the third ground under every fast line of the fourth. **50 Ω: 0.15 mm wide;
  90 Ω, USB: 0.14 mm with 0.15 between; 100 Ω, MIPI: 0.12 mm with 0.20 between**
  ([`calc/traces.out`](calc/traces.out)), set again in JLCPCB's calculator at the order. Vias of
  0.2 mm in a pad of 0.45 mm, the smallest at no extra price (JLCPCB's capabilities).

## Open before drawing

- **The places of the module's four sockets** against its screw holes: the drawing of its underside
  in Forlinx's manual (V1.6, 2.3) is an empty picture. Asked of Forlinx, its DXF; the board cannot
  be drawn to its end without it. With it the FET3576J-C's price and delivery.
- **The module's own resistors:** whether any other pin of ours carries a part on the module, asked
  of Forlinx and to measure on the module. P4_11 and P4_15, its I2C0, carry port B's UART: a
  pull-up there would feed a unit that is switched off, and the UART would go to P4_38 and P4_48
  (UART11 M1), what stands on them to the free P4_7 and P4_37.
- **The BQ25895 on the first board:** that its registers outlast the shipping mode (the sheet
  resets them only at a power-on reset, without saying it in words); that it runs steady with the
  polymer on SYS.
- **The cell:** its maker and type, by its sheet: 10 Ah in the bay, its protection, its thermistor.
- **USB2_OTG0_VBUSDET:** that the module adds nothing of its own to the pin, by Forlinx's carrier
  board's schematic.
- **The S31 on USB,** to try on the first board: the network and the music to the headphones by
  ESP-Hosted on the FET3576-C's Linux; what the link takes from the cell. Which of the two modules
  is fitted: as they can be bought.
- **Two copies of the system:** that the FET3576-C's Linux starts one of two and goes back by
  itself, as Rockchip's *Linux A/B System* guide (V1.2.0) has it, to confirm for the RK3576.
- **PREEMPT_RT,** wanted only if the kernel's driver answers the head in the BUS_MCU's place:
  Rockchip's 6.1 does not offer it on arm64 (`arch/arm64/Kconfig`), so it needs the real-time patch;
  whether Forlinx's kernel has it.
- **The kernel:** that Forlinx's kernel for the module is the 6.1 too; that ESP-Hosted builds into
  it.
- **The radio's module:** a LoRa module with a UART for 869.4–869.65 MHz, up to 500 mW e.r.p., that
  sends and receives raw LoRa frames with the spreading factor set by us (`../popov/README.md`): the
  RAK3172-T ([`WHY.md`](WHY.md)). Open: its small board. To try on the bench: that its frame
  is a plain LoRa frame, heard by another maker's radio.
- **The buttons:** the domes — their size, force and maker — and the pads' pattern by the
  maker's drawing; the front foil and its cut-out, drawn with the box, and with them the key boards'
  outline and the labels' resistors.
- **The IM72D128's datasheet:** only its product brief is read; the clock's limits from the sheet.
- **The Tiny1-C's flex:** its length and which half of the WP7B pair it carries, asked of InfiRay,
  for its connector on the strip's board. Its frame rate on the bench.
- **The flat cables of J5, J6, J12, J13 and the small ports:** their length, with the boards at
  their far ends.
- **The LDL-S, asked of Meskernel:** its manual — the order of its pins, its connector's kind and
  pitch, for the strip's board; its drawing, its commands. Its supply:
  3.5–4.2 V in its parameter table, "< 80 mA at 3.3 V" in Meskernel's catalogue.
- **The rangefinder in the cold:** the LDL-S's table ends at −10 °C; Meskernel's article on low
  temperatures gives an LDL-S for −20 to +60 °C, seemingly another version (5 V, 0.2–50 m):
  whether a low-temperature LDL-S exists, asked of Meskernel; below −10 °C, to try on the bench.
- **Forlinx's BSP:** its kernel configured by us with the heads' driver ([`DRIVER.md`](DRIVER.md))
  and the RTC's (`rtc-rv3032`). Forlinx's table gives P2_19's ball as 1E21 and P4_23's as "ALK1";
  by their signals they are 1E12 and AK1 (the RK3576 datasheet Rev 1.6, table 2-1).
- **The strip's board,** drawn with the box, when Meskernel and InfiRay have answered, the light
  kept apart from the thermal camera and the lenses (*The strip's board*). The beeper's loudness
  through its membrane.
