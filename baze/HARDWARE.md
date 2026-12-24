<div align="center">

# Báze: hardware

**The main board every tool plugs into, as a netlist.**

↑ [Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

Written as nets, to be drawn in KiCad. Calculations in `calc/`; every clock of the Báze and its
heads in `KURANTY.md`. Parts marked **(m)** are chosen from memory, their sheets still to read.

**The Báze** carries Forlinx's **FET3576-C** (the Rockchip RK3576) on four 100-pin
board-to-board sockets, 0.4 mm, which take the module's P1–P4. A pin written "P2_19" is the
module's own numbering (Forlinx's manual V1.6, 2.6.2). Around the module: the power from
one cell, the USB-C, the display, the cameras, the card, the communication module, the buttons,
the lights, its own sensors — and **the heads' port**. A tool is the Báze and a head behind its
front mask: Netopýr's microphones (`../netopyr/`), later others.

## The module — Forlinx's FET3576-C

**The module is Forlinx's FET3576-C** (Rockchip RK3576, 68 × 50 mm; [`WHY.md`](WHY.md)).
What is settled for it is here, its pins in *The FET3576-C's pins*. Its figures from Forlinx's
*OK3576-C User's Hardware Manual* V1.6: the pins from its section 2.6.2, the power from its
chapter 6.

- **The heads' data:** FlexBUS1 only, eight data lines (FLEXBUS_RX_CTL.rx_dfs = 2) and the
  head's clock, at 1.8 V. On the module FlexBUS1's nine pins are 1.8 V only (Forlinx's
  table, 2.6.2), eight on P2 and D2 alone on P4; the GPIO of each line from the RK3576
  datasheet Rev 1.6, table 2-1. They take UART8 (M0), I2C5 (M3) and GMAC0 with them, which
  the Báze does not use:

  | line | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | clock |
  |---|---|---|---|---|---|---|---|---|---|
  | GPIO | GPIO3_D5 | GPIO3_D4 | GPIO3_D3 | GPIO3_D0 | GPIO3_C7 | GPIO3_C6 | GPIO3_C5 | GPIO3_C4 | GPIO3_D6 |
  | pin | P2_21 | P2_19 | P4_26 | P2_79 | P2_77 | P2_73 | P2_69 | P2_31 | P2_51 |

  Forlinx gives P2_19 the ball 1E21, which is GPIO1_D4's and P3_46's; the datasheet puts
  GPIO3_D4 on 1E12. The signal is taken as right, the ball as a slip, to ask Forlinx.
- **The port's rule:** the control lines and the power at 3.3 V for every head, the parallel lines
  at 1.8 V only. The other heads (Ariadné, Jezevec, Iljič, Iskra's Popov and Předseda) use only
  UART, reset and power and take a small port of the Báze's; Rys may take any bus.
- **The Báze's power:** U22 set to 5.2 V (the module takes 5–13 V); U23's EN from the
  module's CARRIER_BOARD_EN (P3_87); MAX17055's R_S 5 mΩ. The module: 0.82 W idle,
  5.87 W under CPU, GPU, memory and eMMC stress, 3.66 W at the start's peak, 68 × 50 mm
  (Forlinx's manual V1.6, 2.3 and chapter 6).
- **USB, two ports:** the RK3576 has two USB controllers (RK3576 datasheet Rev 1.6, 1.2): OTG0 to
  the computer (J3) as now, OTG1 left free (the Tiny1-C has no USB). OTG1
  needs the PCIe1/SATA1 combo in USB mode ("USB2.0 port is disabled also when USB3.2 Gen1x1 is
  disabled"); the Báze uses neither. A third device would need a hub.
- **The cameras** on MIPI CSI (the module brings out five), the OV5647 as now, and a second
  connector alike, its I2C and enable drawn, without a camera of its own. Not known: an ISP
  tuning file for the OV5647 on the RK3576.
- **The display:** the Riverdi on the DSI's four lanes; its U/D and L/R left to the panel's own
  pulls (U/D down, L/R up: Riverdi's sheet Rev 1.0, note 2), the picture turned by the RGA.
- **Loading** ([`WHY.md`](WHY.md)): the module over the USB-C, OTG0, by Rockchip's tools; a sunk
  button pulls SARADC_VIN0_BOOT (P1_28) low at power-on for the Maskrom, the boot ROM waiting
  on USB whatever the eMMC holds, and one pulls RESET_L (P2_100) (Forlinx's manual V1.6, 2.7.4 and
  3.5.3). The S31, the radio, the head and the small ports' units are loaded from the module
  through their loaders' UARTs (*The FET3576-C's pins*).
- **The other parts** (the ESP32-S31 on SPI, SHT45 and LSM6DSV16X on I2C, the rangefinder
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
  - *Bursts* ([`WHY.md`](WHY.md)): the head sends its packets in bursts of 64,
    66 048 bytes (64 × 1 032, a whole number of the DMA's 64-byte units, FLEXBUS_DMA_DST_LEN0),
    its clock standing between them. FlexBUS1 in its single mode takes FLEXBUS_RX_NUM bytes
    (27 bits), stops and raises its interrupt (37.3.3.1), as Rockchip's own ADC driver reads an
    outside clock, one block at a time (`drivers/iio/adc/rockchip-flexbus-adc.c`,
    `read_block`). A burst is 1.79 ms on the bus and 2.67 ms of sound: 0.87 ms are left each
    time, 375 bursts a second. The FIFO holds 512 words of 32 bits (37.2); a full one raises an
    overflow interrupt (FLEXBUS_RISR bit 3). Into memory FlexBUS keeps 166 MB/s, measured by
    Tronlong with an FPGA, the RK3576J the master at 100 MHz on 16 lines ("RK3576 +
    FPGA并口通信方案", cnblogs.com/Tronlong818).
  - *RTS and CTS,* two lines of their own at 1.8 V beside the data (*The FET3576-C's pins*):
    CTS, the Báze to the head, goes high once the next burst is armed, at once, not waiting for
    RTS; RTS, the head to the Báze, stands high while the head runs its clock and sends; RTS
    low, the burst is out: an interrupt on the Báze, which checks FlexBUS1 and drops CTS. The
    head starts the next burst only after CTS has gone low and high again. Nothing rests on
    timing: a late answer only fills the head's ring of four bursts, 264 kB of the RP2354B's
    520 kB. No empty packets are needed. The strobe keeps its own job, the common time on every
    port.
  - *A lost or extra edge:* with one edge lost FlexBUS1 waits for a last byte; RTS low still
    ends the burst, and the Báze stops FlexBUS1 and drops that burst. With an extra edge it ends
    a byte early and the rest falls on a stopped receiver: that edges while it is off are not
    stored, Rockchip's ADC driver relies on and the TRM does not say. Each packet's CRC shows
    the damage, the frame numbers a burst lost; the next burst starts in step either way.
  - *Who answers:* the RK3576's **BUS_MCU**, the Cortex-M0 open to the user (TRM 8.1, Table
    8-1), its clock up to 400 MHz (`drivers/clk/rockchip/clk-rk3576.c`). FlexBUS's interrupt
    and each GPIO bank's own go straight into its NVIC (FLEXBUS_IRQn 15, GPIO0–4_EXP3_IRQn 0–4;
    Rockchip's HAL for the RK3576, `soc.h`); the HAL drives FlexBUS from it
    (`hal_flexbus_adc.c`); Rockchip ships firmware for it (rkbin, `RK3576_EN.md`); Linux starts
    it by Rockchip's AMP (`arch/arm64/boot/dts/rockchip/rk3576-amp.dtsi`) and only reads the
    finished buffers. The HAL is read from a copy on GitHub (`starwey604/rk3576-hal`), the
    files Rockchip's. If Forlinx's BSP cannot carry it (asked of
    Forlinx), the FlexBUS driver's interrupt in the kernel on a core
    of its own: PREEMPT_RT on the OK3576-C jitters 2.1 µs at most on such a core, 50 µs
    without (Forlinx's post "Real-Time Control on Linux: Preempt-RT + IgH EtherCAT Master on
    OK3576-C", hackaday.io).
  - *The CSN* on a test point (P2_45, FLEXBUS1_CSN_M1): FLEXBUS_CSN_CFG sets it "active low in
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
| BT1 | **one Li-pol cell, ~30 Wh**, an ordinary one for now, the low-temperature kind later in the same package; its size to compute | charged to **4.0–4.1 V**; a 103AT thermistor on it to TS |
| J3 | USB-C, CC1/CC2 5.1 kΩ to GND | charging; its data to the module's USB2 OTG0 (*The FET3576-C's pins*) |
| U20 | **TI BQ25895** (SLUSC88C; WQFN-24, 4 × 4 mm) | a 5 A switching charger with power path: the tool runs from the adapter with the cell flat or out; **its battery switch is the tool's main switch**; in its shipping mode it stays biased from the cell (12–23 µA) and keeps its registers — they return to their defaults only at a power-on reset (§8.2.1) or a watchdog expiry |
| U24, R_S | **ADI MAX17055** (19-8726 Rev 0; TDFN 2 × 2.5 mm), **10 mΩ** sense resistor (±5.1 A) | the cell's charge and voltage (ModelGauge m5 EZ, no learning cycle; 7 µA); its 0 % is the tool's empty. **R_S stands in the cell's minus lead:** CSP, the chip's own ground, on the cell's side of it, CSN on the board's ground; BATT to the cell's plus (19-8726 Rev 0, the pin description) |
| U22 | **TI TPS61022** (SLVSDX7D; VQFN 2 × 2 mm) | **5 V from SYS**: 0.5–5.5 V in, 8 A valley limit, 94.7 % at 3.6 → 5 V and 3 A, the load disconnected when off; EN to SYS (on while the battery switch is closed); **MODE high: forced PWM** (pin 6); feeds the module's VCC5V0_SYS (4.5–14.2 V) straight, and the LDOs U46 and U49 |
| U23 | **TI TPS63020DSJR** (SLVS916I; VSON-14, 3 × 4 mm; LCSC C15483) | **the Báze's 3.3 V**: 2 A at 3.3 V from VIN > 2.5 V; PS/SYNC to VIN: **forced PWM, 2.4 MHz** (pin 13) |
| U25 | **Micro Crystal RV-3032-C7** (Application Manual Rev 1.3; 3.2 × 1.5 mm), the RTC: its 32.768 kHz crystal and its temperature compensation inside, **±2.5 ppm from −40 to +85 °C** (1) | **VDD 3.3 V from U23, VBACKUP straight from the cell** (BAT, before the battery switch; both 1.3–5.5 V, 7.2). **Level switching** (BSM = 10 in its EEPROM PMU, C0h; 4.2.3): on VDD while VDD is above 2.0 V, on the cell when U23 is off — the shipping mode — so the time runs through the off, at 230 nA (4.2.3). Its **trickle charger stays off**, as delivered (C0h): the cell is not charged through it. I2C 0x51 on the main I2C (off on the backup supply); **INT** open drain, active low, to GPIO0_A7 (P3_90) on the pin's pull-up; **CLKOUT** off (NCLKE = 1, the pin then low), not connected; **EVI** to GND (it must not float: the pin list). The time lost shows in its PORF and VLF flags (register 0Dh). Linux's driver `rtc-rv3032` (v6.1, with the alarm) |
| U46 | **TI TPS7A2040PDQNR** (SBVS338H; X2SON 1 × 1 mm) | **the rangefinder's 4.0 V** from U22's 5.2 V: fixed, 300 mA, its figures held from VIN ≥ VOUT + 0.3 V (5.5); EN high from 0.9 V, low below 0.3 V (5.5), 500 kΩ to GND inside while off (the pin functions) — P2_37 switches it; ~0.1 W lost while the rangefinder measures (< 80 mA × 1.2 V), none when off |
| U51 | **TI TPS7A2018PDQNR** (SBVS338H, the 1.8 V version of U46; X2SON 1 × 1 mm) | **1.8 V for U52**, port D's RX (*The FET3576-C's pins*), from U23's 3.3 V, its EN to its VIN: off with U23 |
| U49 | **TI TPS7A9001DSKR** (SBVS324B; WSON-10, 2.5 × 2.5 mm) | **the thermal camera's VDD50, 4.7 V** from U22's 5.2 V: adjustable 0.8–5.7 V, 500 mA, 4.7 µVrms of noise, ±1 %, its figures held from VIN ≥ VOUT + 0.3 V (5.5); **R1 48.7 kΩ, R2 10.0 kΩ, 0.1 %**: 0.8 V × (1 + 48.7/10.0) = 4.70 V (Equation 3), 80 µA through R2 against the 5 µA asked (Equation 4); EN high from 1.1 V, low below 0.4 V, no pull of its own (5.5) — on P2_43 with U47's ON; ~12 mW lost (≤ 23 mA × 0.5 V) |

**Why the converters run in forced PWM:** in power save a converter switches in bursts at kHz to
tens of kHz — inside the microphones' band, as ripple and as coils and capacitors that sing. PWM
costs a few mA at light load and keeps every harmonic at its switching frequency and above. (The
BQ25895 at 1.5 MHz goes to PFM at light load; whether a bit holds it in PWM: to read.)

**U23's loads:** the camera (~0.3 A at a peak), the communication module (375 mA sending),
the thermal camera's 3.3 V, the display's logic, the IMU, the SHT45, the buttons, the audio
microphone, the radio's module when fitted (87 mA sending at 20 dBm) — ~1.0 A at a peak — and
a small head through U44: Ucho, Ariadné, Jezevec, Popov's logic, ~0.1–0.35 A
([`calc/power.py`](calc/power.py)); against the TPS63020's 2 A.

**U20, the BQ25895, pin by pin** (SLUSC88C Table 6-1 and Figure 9-1):

| pin | net |
|---|---|
| 1 VBUS | J3's VBUS, 1 µF |
| 23 PMID | 8.2 µF or more, 25 V (no boost mode used) |
| 19, 20 SW | L → SYS; 47 nF to BTST (21). **L 2.2 µH**, as the sheet's Figure 9-1 (its text names 1 µH once, §9.2.2.3 — checked against TI's EVM when drawn) |
| 15, 16 SYS | **SYS: U22, U23, U30, U31, the knocker**; 2 × 10 µF (≥ 20 µF asked) and a C_P |
| 13, 14 BAT | the cell's plus, 10 µF (R_S is in its minus lead — U24) |
| 22 REGN | 10 µF 50 V (C13585); alive only with the adapter in; the bias of TS |
| 11 TS | the thermistor with 5.23 kΩ to REGN and 30.1 kΩ to GND: **the 0–45 °C window** (§8.2.7.5: 5.21 kΩ, 29.87 kΩ); outside it the charge stops, in hardware |
| 10 ILIM | **130 Ω to GND: 3 A** (390 / R) — the input's ceiling for a USB-C cable at 5 V |
| 9 CE | GND: charging enabled |
| 12 QON | the power key, through a diode (*The buttons and the power key*); its pull-up inside |
| 5 SCL, 6 SDA | the main I2C (I2C0 M1), **address 0x6A** (§8.3.3) |
| 7 INT | P2_67 (GPIO0_A0, a wake-up), open drain, pulled up to 1.8 V by the pin's own pull-up |
| 4 STAT | an LED to REGN: low while charging, open when done, 1 Hz on a fault |
| 8 OTG | GND (no boost mode) |
| 2 D+, 3 D−, 24 DSEL | off J3's data lines: the charger calls every adapter "unknown" and takes 500 mA (Table 8-3) until the processor has written the limit and cleared AUTO_DPDM_EN (§8.2.3.3); whether the three pins may stay open: TI's EVM |
| 17, 18 PGND, pad | GND |

**What the processor writes to the BQ25895 at every start** (the registers outlast the off, and
are written all the same): the watchdog off (its expiry returns nearly all to the defaults); the
charge voltage, 4.0–4.1 V (REG06, 3.840–4.608 V in 16 mV; 4.208 V from reset until written); the
charge current, by the cell; the end of charge; the boost mode off; the two bits that ask
quick-charge adapters for more than 5 V cleared; the input limit, and the adapter's detection off
(AUTO_DPDM_EN), so RILIM stays the ceiling. **At every plug it starts the input current optimizer
(FORCE_ICO, §8.2.4):** the chip finds what the source gives without overloading it. Before
anything is written the tool has 500 mA of the cable, enough to start without the display. A
model for this firmware: Electric Imp's BQ25895 library, v3.0.0, MIT
([github.com/electricimp/BQ25895](https://github.com/electricimp/BQ25895)) — it writes the
cell's voltage and current, switches the watchdog off and reads the ADC; the rest above is ours
to add.

**The MAX17055** on the main I2C beside the charger, its address from its sheet when drawn; ALRT to
P2_75 (GPIO0_A5, a wake-up), open drain, pulled up to 1.8 V by the pin's own pull-up (19-8726 Rev 0,
the pin description). Its start at every power-up (UG6365 Rev 0): the POR bit read; wait until
FSTAT.DNR clears; the EZ model loaded — DesignCap, IchgTerm, VEmpty, ModelCFG — and ModelCFG's
Refresh bit polled until it clears; the POR bit cleared. **The tool's empty is the gauge's 0 %:**
VE, its empty voltage under load (3.3 V from reset; 19-8726 Rev 0, Table 2), is written to the
cell's cut-off, ~3.0 V by its sheet, so the percent shown is what the tool can use. The electronics
hold below it: the module behind U22 never sees the cell, U23 runs from 1.8 V, the lights' drivers
from 2.7 V. At 0 % the processor saves and puts the tool into shipping mode; the voltage alert at
~3.0 V, filtered over a few seconds so that a peak does not trip it, is the guard. Below 10 % the
load is shed (`SETTINGS.md`).

**One polymer and one ceramic for the whole board:** **C_P = Panasonic SP-Cap EEFCT1C470R**,
47 µF 16 V aluminium polymer, 40 mΩ at 100 kHz, 7.3 × 4.3 mm, LCSC C139571, **+ 1 µF 50 V X7R
0805, Samsung CL21B105KBFNNNE, LCSC C28323**. Aluminium, not tantalum: tantalum dislikes current
surges (the cell's connection, SYS). A polymer keeps its 47 µF at the working voltage and does not
sing. **One C_P at each regulator and one at each branch's end** (a long track is an inductance):

| place | the sheet's word | C_P |
|---|---|---|
| SYS (U20's output) | BQ25895 §9.2.2.3: ≥ 20 µF ceramic; no maximum given — the polymer against TI's EVM | 1× |
| U22's output, 5 V | TPS61022: its output capacitors from SLVSDX7D when drawn | 1× |
| U23's output, 3.3 V | TPS63020 (SLVS916I, table 1): 2 × 22 … ≥ 100 µF | 1× |
| the heads' cable, the camera's connector, J8 (branch ends) | U23's or SYS's net | 1× each |
| VBUS, BAT | VBUS up to 18 V; the cell is the bulk | none |

The ceramics the sheets ask for stay beside them: the BQ25895's (VBUS 1 µF, PMID 8.2 µF, SYS
2 × 10 µF, BAT 10 µF, REGN 10 µF, BTST 47 nF) and the converters' own input and output parts.

**The rails against the parts' windows:**

| rail | the part's window | what it gets |
|---|---|---|
| the module's VCC_DCIN | 5–13 V (Forlinx's manual V1.6, 2.6.2) | 5.2 V from U22 |
| the communication module | 3.0–3.6 V (ESP32-S31-WROOM-1U, pre-release v0.5) | 3.3 V from U23 |
| the IMU, the SHT45 | 1.71–3.6 V and I/O 1.08–3.6 V (DS13510 Rev 4); 1.08–3.6 V (SHT4x V7.3) | 3.3 V from U23 |
| the display's logic | 3.3 V only (Riverdi datasheet Rev 1.0) | 3.3 V from U23 |
| the lights' drivers | 2.7–5.5 V (SNVSA40B) | SYS, ~3.0–4.2 V |
| the RTC, U25 | VDD and VBACKUP 1.3–5.5 V (RV-3032-C7 Application Manual Rev 1.3, 7.2) | VDD 3.3 V from U23; VBACKUP the cell, ~3.0–4.1 V |
| the rangefinder, U41 | 3.5–4.2 V, 4.0 V recommended (Meskernel's LDL-S parameter table) | 4.0 V from U46 |
| the thermal camera's VDD33, VDD50 | 3.15–3.45 V; 4.5–5.5 V, its noise ≤ 200 µV from 1 Hz to 50 kHz (InfiRay's interface table V1.1) | 3.3 V from U23 through U47; 4.7 V ± 1 % from U49 |
| the LDOs U46, U49 | VIN 1.6–6.0 V (SBVS338H 5.3); 1.4–6.5 V (SBVS324B 5.3) | 5.2 V from U22 |

## The camera — the OV5647 on J7

**A Raspberry Pi camera module with the OmniVision OV5647:** 5 MP, 2-lane MIPI CSI-2, one 3.3 V
supply (its regulators on the module), I2C address 0x36, VGA binned at up to ~90 fps. The picture
only shows where the sound is. A lens chosen to the array's field of view.

**J7, a 15-pin 1.0 mm FPC connector**, the Pi camera's own, so a stock module and cable plug in.
Its pins from the Raspberry Pi's published pinout (raspberrypi.com, *Camera Module hardware*:
CAM_IO0 "typically an active-high power enable", SCL and SDA pulled up to 3.3 V on the host). A
module draws up to ~300 mA at peak (Arducam's OV5647 figure).

| J7 | net |
|---|---|
| 1, 4, 7, 10 | GND (between the pairs) |
| 2, 3; 5, 6; 8, 9 | the module's MIPI CSI on P4: D0N, D0P; D1N, D1P; CKN, CKP (pin by pin when drawn) |
| 11 | CAM_IO0, the enable — P4_39, 10 kΩ to GND |
| 12 | CAM_IO1 — open |
| 13, 14 | the sensors' I2C, I2C5 M2: SCL P4_44, SDA P4_42; its 2.2 kΩ pull-ups once, at J9 (*The Báze's own sensors*) |
| 15 | VDD_CAM, 3.3 V from U23, with a C_P |

The pairs 100 Ω differential, short on the Báze, ground between them; the flex to the camera a
stock Pi camera cable of the length the case wants (15 cm and longer are sold). The module as
small as is sold, to fit the middle of the propeller. **Open:** Rockchip's ISP wants a tuning file
for the sensor, and none for the OV5647 was found.

## The display — the Riverdi on J4

**Riverdi RVT70HSMNWN00, without touch** (datasheet Rev 1.0): the box is closed and rugged. 7",
1024 × 600, MIPI DSI of four lanes, logic at 3.3 V only, landscape. **J4, its 40-pin FPC
connector.** The DSI's four lanes and clock from the module (P3); RESET and STBYB from P4_7,
P4_5. U/D and L/R left to the panel's own pulls, the picture turned by the RGA (*The module*).
A tool that wants the touch (RVT70HSMNWC00) has it on the main I2C, its RST and INT from two
1.8 V pins through a translator, not waking the module; drawn then. The panel's backlight is bare
LEDs, driven by U30 (*The lights*).

## The heads' port

The head's raw data come into the RK3576's **FlexBUS1 in its slave mode: eight lines on the head's
own clock, 36.864 MHz, the packets in bursts of 64 under RTS and CTS** (*The module*, FlexBUS1;
[`WHY.md`](WHY.md), [`../netopyr/WHY.md`](../netopyr/WHY.md)). One sender on the port: Ucho's
RP2354B, whose PIO reads the microphones and whose DMA sends. The lines go straight, nothing between
them on the Báze; the head's side at 1.8 V. The pins from *The FET3576-C's pins*.

| signal | the Báze's pin | GPIO — function | V | dir |
|---|---|---|---|---|
| D0–D7 | P2_21, P2_19, P4_26, P2_79, P2_77, P2_73, P2_69, P2_31 | GPIO3_D5, D4, D3, D0, C7, C6, C5, C4 — FlexBUS1 D0–D7 | 1.8 | ← |
| the head's clock | P2_51 | GPIO3_D6 — FlexBUS1 CLK | 1.8 | ← |
| RTS | P4_24 | GPIO3_D2, pulled down; its interrupt also to the BUS_MCU | 1.8 | ← |
| CTS | P4_28 | GPIO3_B1, pulled down | 1.8 | → |
| the UART | TX P4_29, RX P4_31 | GPIO4_A4, A6 — UART6 M0 | 3.3 | ↔ |
| the reset | P4_33 | GPIO0_B6 | 3.3 | → |
| the strobe | P4_62 | GPIO2_C2 — PWM1 CH2 M2, the same on every port | 3.3 | → |
| BOOT | P2_53 | GPIO4_A5, through U50 | 3.3 | → |

**The packet, 1 032 bytes:** the header, 512 reads of one of the PIO's two state machines (its
sixteen lines, the microphones' bits as read) and a CRC-16, which the DMA's sniffer works out as
the bytes go (RP2350 datasheet, 12.6):

| byte | size | field | meaning |
|---|---|---|---|
| 0 | 1 | state machine | 0 = the first sixteen lines, 1 = the second |
| 1 | 1 | reserved | 0 |
| 2–5 | 4 | packet number | from the start, both state machines from the same start, so one number is one time in both; its first read is the number × 512; little-endian; wraps after 2³², ~99 hours at 12 000 packets a second |
| 6–1029 | 1 024 | the reads | 512 × 16 bits, little-endian |
| 1030–1031 | 2 | CRC-16 | CCITT (x¹⁶ + x¹² + x⁵ + 1, initial 0xFFFF) over bytes 0–1029 |

The head's kind is told once on its UART at the start; a lost packet shows in the numbers. **A
head keeps its own calibration** in a reserved part of its flash; which part, to choose.

**J5, the cable to the head:** sixteen signals — D0–D7, the head's clock, RTS, CTS, the UART
pair, the reset, the strobe, BOOT — and the power: the head's +3V3 from U44, a second branch's
from U45, the cell's rail from U48, and GND. **A small head lives on U44's 3.3 V; a head that
takes much — Rys, Popov — takes the cell's rail and makes what it needs on the
spot.** A flex with a ground
layer or a 2 × 20 ribbon, to settle.

**Open:** what is asked of Forlinx and Rockchip (*The module*, FlexBUS1).

## The lights — the display's backlight and the scene's four LEDs

One part for both, its own switching stage and inductor, the current held and dimmed by a PWM it
turns into a DC level — no chopped LED current, nothing to sing. **TI TPS61169DCKR**, LCSC
**C71045** (SC-70-5; a boost LED driver, 2.7–5.5 V in, a 40 V 1.8 A switch FET with a 1.2 A
minimum current limit, 1.2 MHz; its 204 mV reference chopped by the CTRL pin's PWM and filtered —
analog dimming, SNVSA40B: "eliminates the audible noise"; CTRL low = off). **Two of them:**

| ref | job | nets |
|---|---|---|
| U30 | **the display's backlight** — the Riverdi's string, 9.0–10.2 V, 270 mA typical, 315 mA at most (its datasheet Rev 1.0) | VIN **SYS**; **R_FB 0.75 Ω** (204 mV / 0.75 Ω = 272 mA); CTRL from P2_55, PWM2 CH4 M1 (a 1.8 V pin: its high 0.75 × DVDD, 1.35 V, or more, the RK3576 datasheet Rev 1.6, 3.3, against CTRL's 1.2 V, SNVSA40B), 100 kΩ to GND |
| U31 | **the scene: four white LEDs in series** (~12 V), **60–90° beam**, around the camera on the front | VIN **SYS**; R_FB for ~100–150 mA (1.36–2.04 Ω, ~1.2–1.8 W at full); CTRL from P2_49, PWM2 CH6 M0 (1.8 V, as U30's), 100 kΩ to GND |

**The peak current:** at 272 mA, 9.6 V and SYS 3.3–3.5 V the backlight's switch peak is ~1.0 A;
the scene's 1.8 W ~0.8 A — both under the 1.2 A minimum limit (SNVSA40B). Around each, from TI's
sheet (§7.2.2: L 4.7–10 µH, C_IN ≥ 1 µF, C_OUT 1–10 µF; OVP 36–39 V):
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

**The PWM at 100 kHz**, the top of TI's 5–100 kHz, above the band; only a logic level, the LED
current itself DC. The four LEDs: **(m)**, a 3030/3535 white with a 60–90° lens, or a 120° part
behind a small reflector — to be found at JLCPCB.

## The communication module

No microSD (the records in the module's eMMC; the box has no slot). No wired headphones and no mains
antenna: headphones by Bluetooth through the communication module, the mains' period from the
discharges themselves.

| block | part | nets |
|---|---|---|
| **the communication module** — Wi-Fi to a phone, Bluetooth headphones | **Espressif ESP32-S31-WROOM-1U** (datasheet pre-release v0.5: the -1U takes an external antenna by its connector or its pin ANT2 — a 2.4 GHz antenna on the box, reaching another Báze through the building, Ariadné's to Iskra's; Wi-Fi 6 2.4 GHz, classic Bluetooth (A2DP) and LE Audio; 3.0–3.6 V) — pads also for an **ESP32-MINI-1** (classic Bluetooth and Wi-Fi 2.4 GHz), one of the two fitted, as stock allows | **ESP-Hosted on SPI alone:** the RK3576's SPI3 M0 — CLK P1_70, MOSI P1_72, MISO P1_66, CS P1_54 — to the S31's SPI2 on its IO_MUX pins IO20 CK, IO21 D, IO22 Q, IO23 CS (module pins 15–18, its Table 3-1); DATA-READY P1_76, HANDSHAKE P1_78; EN P1_80 (10 kΩ to GND); **its UART0** (its loader and console) to UART8 M1 (TX P1_82 to its RX GPIO59, RX P1_48 from its TX GPIO58), its BOOT GPIO61 from P1_52 (open drain); the UART, BOOT and EN on test pads beside it as well, with GND; 3.3 V from U23 with a C_P |

**The S31's strapping pins** (the chip's datasheet, pre-release v0.6, tables 3-1 and 3-3):
GPIO36, GPIO37 floating by default; GPIO60, GPIO61 weak pull-ups. GPIO61 low at reset, GPIO60
high, is the Joint Download Boot (by UART, USB or SPI); both low is not allowed. **BOOT is
GPIO61,** GPIO60 left on its pull-up; its UART0 is TX GPIO58, RX GPIO59 (ibid., the IO MUX
table). No other line on a strapping pin.

**The module is loaded from the Báze** ([`WHY.md`](WHY.md)): BOOT low, EN low and high, then its
loader on UART8; the test pads serve the bench. Its later versions may also go over the SPI
(ESP-Hosted loads the co-processor's firmware through its own transport — Espressif's
`host_performs_slave_ota` example; for a Linux host and the S31 to confirm).

## The buttons and the power key

- **Eight buttons**, each with a short and a long press (`SETTINGS.md`, *The buttons*): ▲ ▼ ◄ ►
  the four on one side of the display; OK, ESC, MENU and the trigger the four on the other
  (`README.md`, the box). **A snap dome on the board under each:** a round pad and a ring around
  it in the copper, the dome stuck over them, its press joining the two — a contact to ground,
  with a click. **Over them the front foil,** printed with the symbols, glued round a cut-out in
  the wall and sealing it; gloves and water do not matter. **Each on a module's pin at 1.8 V,**
  pulled up by the pin's own pull-up: ▲ ▼ ◄ ► on P3_39, P3_41, P3_45, P3_47; OK, ESC, MENU and
  the trigger on P3_40, P3_51, P3_53, P3_54. **100 nF at each, to GND** (X7R, 0402, by the dome's
  pad): with the pin's own pull-up, 10–50 kΩ (the RK3576 datasheet Rev 1.6, table 3-3; its current,
  20–180 µA at 0 V, table 3-4, gives 10–90 kΩ), τ is 1–9 ms. A press pulls the pin down at once; a
  release reaches 0.7 × DVDD after 1.2 τ, 1.2–11 ms. Bounces and spikes shorter than that are
  swallowed; the pins set as Schmitt inputs (hysteresis at least 0.1 × DVDD, table 3-4) keep the
  slow edge clean, and the firmware still debounces. The processor times the press and tells the
  short from the long.
- **The power key, the tool's one main button,** as a phone's: held ~2 s it switches the tool on,
  pressed while it sleeps it wakes it, held long it switches it off, held 12–18 s it restarts it.
  A dome like the others, under the same foil, straight on the BQ25895's **QON** (its own 200 kΩ
  pull-up to the cell; SLUSC88C 7.5, 7.6, 8.2.10): held 1.25–2.25 s it ends the shipping mode,
  held 12–18 s with no adapter in it restarts SYS. **Through a diode each,** a common-cathode
  Schottky pair, **D52, Diodes BAT54C-7-F** (DS11005 Rev. 35-2; SOT-23, pins 1 and 2 the anodes,
  3 the common cathode on QON), the same press reaches **P3_52** (GPIO0_B0, 1.8 V, its
  pull-up, a wake-up), where the processor reads it and wakes by it, and the module's **PWRON_L**
  (P3_88, "power-on control", low active; Forlinx's manual V1.6, 2.6.2), for a forced off by the
  module's power chip: what that chip does with a short and a long press, asked of Forlinx. The
  diodes keep the cell's voltage on QON off the module's pins. Pressed, P3_52 sits at the diode's
  VF, at most 240–320 mV at 0.1–1 mA (DS11005, the electrical characteristics; the pin's pull-up
  gives at most 180 µA), ~0.35 V at −40 °C (its Figure 1): under 0.3 × 1.8 V = 0.54 V, the
  strictest VIL of the RK3576's 1.8 V pins (table 3-3); PWRON_L's threshold is Forlinx's.
  Released, each diode holds back the cell's voltage less the pin's: ~0.1 µA at 25 °C, ~2.5 µA at
  75 °C (its Figure 2), into the pins' pull-ups, and from the cell in the shipping mode. 100 nF on
  QON as on the other buttons: it only slows a release, which the charger times in seconds.

## The Báze's own sensors

| ref | part | nets |
|---|---|---|
| U40 | **SHT45 in a probe on a cable** — a threaded probe body (M8 or M12 **(m)**) through the case's wall, the sensor out in the air; the SHT45-AD1F (its PTFE membrane) **(m)**; ±0.1 °C, ±1 % RH; I2C address 0x44 (SHT4x V7.3) | **J9**, JST SH 4-pin (3V3, GND, SDA, SCL) → the sensors' I2C, I2C5 M2: SCL P4_44, SDA P4_42; 2.2 kΩ pull-ups, 100 kHz (a cable up to ~1 m); for the air's absorption of ultrasound (`../netopyr/calc/air.py`) |
| U41 | **Meskernel LDL-S** — a visible red laser, 650–660 nm, class II, < 1 mW; 0.03–80 m, ±(1 mm + D/10 000); measuring on its own, 5 Hz, or 30 Hz to 10 m; 3.5–4.2 V (4.0 V recommended), < 80 mA measuring, < 35 mA with the laser on, < 15 mA standing by, < 8 µA shut down; 16.57 × 17.03 × 7.01 mm, 2 g; −10 to 50 °C (Meskernel's parameter table). Its UART TTL at 3.3 V, 115 200 baud; a frame of 9 bytes, 0x59 0x59, the distance in mm little-endian, the sum of bytes 0–7 its check, sent continuously by default (Meskernel's LDL-S article, meskernel.net). Its five lines (Meskernel's LDL-S integration article): VCC, GND, TXD, RXD and **PWREN, high (≥ 2.0 V) to run**; 8N1, 4 800–115 200 baud; single and continuous measuring by command, the commands' bytes not given. The order of its pins as the LDL-T's (its manual's Figure 4-1, 8 pins: 1 VCC, 2 PWREN, 3 GND, 4 TXD, 5 nRST, 6 RXD, 7–8 none; 10 kΩ pull-ups on TXD and RXD), not confirmed for the LDL-S; its connector, its kind and pitch, not found | UART7 M0 (*The FET3576-C's pins*); 4.0 V from U46; **PWREN from U50** (its input P2_59, 10 kΩ to GND), raised after U46 is on and dropped before it goes off, so the module is never fed through it |
| U42 | **ST LSM6DSV16X** (DS13510 Rev 4) — accelerometer and gyroscope, its own orientation (SFLP), finite-state machine and machine-learning core; on I2C alone, its interrupts not wired; on U23's 3.3 V; rigid on the board near its middle | the sensors' I2C (I2C5 M2); SDO/SA0 to GND: **address 0x6A** (5.1.2) |
| U43 | **InfiRay Tiny1-C, Gradusnik** — a thermal camera core, 256 × 192, ~25 frames/s, a lens of ~56° to match the camera; above the propeller, its axis parallel to the camera's, behind a germanium window or an open hole. Its interface by InfiRay's hardware interface table V1.1 (`TINY1C项目_硬件接口资料_V1.1.xlsx`, in Dan Julio's iCam, github.com/danjulio/icam): a JAE WP7B-S040VA1, 40 pins, 0.4 mm; the picture on SPI or an 8-bit DVP, the commands on I2C, both at 3.3 V, no CSI and no USB; VDD33 3.15–3.45 V, 200–250 mA, 350 mA while the shutter moves; VDD50 4.5–5.5 V, ≤ 23 mA, its noise ≤ 200 µV from 1 Hz to 50 kHz; imaging from −40 to +80 °C, 240 mW typical, 600 mW while the shutter moves (InfiRay's product page); RS_nRST low active, 24.9 kΩ up inside; its programming pins (RS_SPI_*) left open | **SPI0 M0**, its CS a GPIO (P4_1), mode 3, 26.67 MHz as iCam runs it (`main/system_config.h`); the main I2C at 0x3C (the SDK's 0x78, iCam `components/tiny1c/data_rw.h`); RS_nRST from P4_2; VDD33 from U23 through U47; VDD50 4.7 V from U49 (*Power*), its EN on P2_43 with U47; all through J12 and the camera's extension (below) |

- **The rangefinder's optics** (`konstrukce/valenki.md`): two openings in the mask before its two
  lenses, a baffle between them, or no glass at all; its axis parallel to the camera's and close
  to it; the dot seen in the picture calibrates the offset once.
- **The thermal picture is laid on the camera's**, the parallax of a few cm taken out by the
  rangefinder's distance; on Linux by a driver of ours for the SPI stream and the I2C commands,
  iCam's `components/tiny1c` (for the ESP32) the example.
- **The thermal camera's extension** — the camera 10–20 cm from the Báze — unless
  InfiRay sells the Tiny1-C on a longer flex (asked): a small adapter board at the camera with the
  camera's connector's mate and a 24-pin 0.5 mm FFC connector, and a ready-made 0.5 mm FFC of 100,
  150 or 200 mm to **J12**, the same FFC connector on the Báze. The camera's connector by InfiRay's
  table is a JAE WP7B-S040VA1 (0.4 mm, two rows of 20; LCSC C3641249, Digi-Key marks its R8000
  version not recommended for new designs); whether the adapter carries it or its plug, the
  WP7B-P040VA1, follows from which the camera's flex carries. On the FFC: SPI's four lines
  (26.67 MHz), I2C's two, RS_nRST, VDD33 on two conductors (350 mA while the shutter moves), VDD50
  on one, the rest GND, a ground between each two SPI lines. Open: the FFC connectors' parts and the
  cable's kind (contacts on the same side or opposite), the conductors' order when drawn, and the
  drop on the cable against VDD33's 3.15 V.

## The audio microphone

One audio microphone for every tool, on the Báze, into the RK3576's PDM interface.

| ref | part | nets |
|---|---|---|
| MK1 | **Infineon IM69D130** (PDM; 28 Hz low roll-off, response to 15 kHz in its Table 2; 69 dB(A); sheet v1.0), its hole anywhere in the case | CLOCK ← **PDM0 CLK0 M3** (P1_50), DATA → **PDM0 SDI0 M3** (P1_64), SELECT to GND, VDD 3.3 V from U23 with 0.1 µF |

Its clock 3.072 MHz (≤ 3.3 MHz; its normal mode 2.9–3.3 MHz) from the RK3576 (`KURANTY.md`).

## The beeper

| ref | part | nets |
|---|---|---|
| BZ1 | **a passive piezo transducer (m)**, its tone from our PWM, so the patterns, the pitch and the volume are the firmware's (`SETTINGS.md`, *Sounds*) | from U23's 3.3 V through Q10; 1 kΩ across it **(m)** to empty its capacitance |
| Q10, R | an NPN, MMBT3904 **(m)**; 1 kΩ into its base, 100 kΩ base to GND | base from **P2_65, PWM2 CH5 M0** (1.8 V) |

**Matjugalnik, the tool's one sound,** is this beeper and the Bluetooth headphones, one unit: no
head has a speaker or a beeper. The headphones' sound goes to the communication module as
Bluetooth data on its SPI (with ESP-Hosted the Bluetooth stack runs on the RK3576; for the S31
to confirm). Where a head asks for it, the pitch and the rhythm follow its signal, a tone that
follows the hand. No beep while Netopýr's head measures: its harmonics would reach the map. A
head that listens to magnetic fields is not disturbed — the beeper has no magnet and no coil,
and its wires' loop lies 13–19 dB under Jezevec's noise at 1 m even on a measured tone
(`calc/speaker.py`, rough).

## The knocker's output — J8

Datel's knock stands on the Báze: J8 with Q50, D50, R50, R51, C50 and D51, fed from SYS, the gate
from P2_13 (PWM0 CH0 M0). The parts and their reasons: `../netopyr/HARDWARE.md`,
*Datel — the knock*.

## The radio's port — J11

An optional sub-GHz radio (869.4–869.65 MHz, LoRa): **a RAKwireless RAK3172-T,** a module with
a UART, its antenna on the box; the firmware asks for it at the start and uses it if fitted.

| pin | net |
|---|---|
| TX, RX | UART1 M0: TX P2_11 to the module's RX, RX P2_1 from its TX |
| two lines | P2_5 and P2_3: the module's RST and BOOT0 — the processor resets it and loads its firmware over the same UART |
| the supply | 3.3 V from U23, GND |

All at 3.3 V, no translator.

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
| the heads' +3V3 | **U44, TI TPS22918 (m)**, ON high from 1 V (SLVSD76C); 10 kΩ to GND | P2_33 (1.8 V) |
| a second branch of the cable | **U45, TPS22918 (m)**, the same | P2_35 |
| the rangefinder | **U46**, its LDO (*Power*), by its EN; 10 kΩ to GND | P2_37 |
| the thermal camera's 3.3 V, and its 4.7 V | **U47, TPS22918 (m)**; U49's EN (*Power*) on the same line | P2_43 |
| the cell's rail to the heads' port | **U48, an electronic fuse from SYS (search)** — the pattern TI TPS2553-1 (SLVS841G: 2.5–6.5 V, 1.5 A, the limit 75 mA–1.7 A by a resistor, latched off on an overcurrent, the reverse way blocked, a fault flag; EN high from 1.1 V); the limit for the largest head — Rys ~2.2 A, Popov at 8 W ~3.1 A from an empty cell ([`calc/power.py`](calc/power.py)), so the TPS2553-1 (1.5 A) is only the pattern; 10 kΩ to GND | P2_41 (1.8 V) |
| the communication module | its EN, 10 kΩ to GND; BOOT left to its own pull-up | P1_80; BOOT P1_52 |
| the camera, the second camera | their enables, 10 kΩ to GND each | P4_39, P1_74 |
| the backlight, the scene's LEDs | U30's and U31's CTRL, 100 kΩ to GND each | P2_55, P2_49 (1.8 V) |
| **the whole tool** | **the BQ25895's shipping mode** by I2C (BATFET_DIS): its battery switch opens and nothing else — the chip sleeps on the cell with its settings kept, so SYS and with it U22, U23, the lights' drivers and the knocker are without voltage; on the cell stay the charger (12–23 µA), the gauge (7 µA, 12 at most, in its hibernate mode — 19-8726 Rev 0, the electrical characteristics; that it goes there by itself to confirm) and the RTC, U25, on its backup supply (230 nA, its Application Manual Rev 1.3, 4.2.3). Left by the power key (QON) or the adapter's plug; with the adapter in, SYS is fed from it — the tool cannot be off on the charger | the main I2C |

| state | what happens | after (settable in the menu) |
|---|---|---|
| **on** | everything the tool needs up; a head not plugged, or a part not wanted, never switched on | — |
| **asleep** | the display and its backlight off (they go off sooner by their own times), the lights off; the camera, the head, the module in their own sleep or standby, under voltage, the IMU in its power-down by I2C; the rangefinder and the Tiny1-C off at their supplies (U46; U47 and U49); the RK3576 in its sleep, its RAM kept | **T1** without a button — 2 min by default |
| **woken** | the power key — back to **on** in moments, nothing set again | — |
| **off** | the RTC's alarm wakes the processor from its sleep (on GPIO0, TRM Part 1 Rev 1.2, 6.3.4), it finds the time is up, saves what is open and puts the BQ25895 into shipping mode; the cell's drain ~19–35 µA with the gauge and the RTC | **T2**, counted from the last button — 20 min by default (1–60 min) |
| **on again** | the power key held ~2 s (QON low for tSHIPMODE, 1.25–2.25 s, SLUSC88C 7.6), or the adapter plugged | — |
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
a script: 90 pins, none twice, no controller on two pin sets.

- **The levels:** at 1.8 V, straight, FlexBUS1 with the head's RTS and CTS, the open-drain
  interrupts (on the pins' own pull-ups), the load switches' and the LDOs' enables (high from
  1.0 V, SLVSD76C; 0.9 and 1.1 V, *Power*) and the PWMs into the LED drivers and the beeper; at
  1.8 V through **U50** and **U52** (below), port D (at 3.3 V it would split a UART between two
  connectors, *WHY* 28), BOOT and the rangefinder's PWREN; everything else at 3.3 V. A part of
  another voltage added later gets a translator of its own on a free 1.8 V pin.
- **The wake-ups on GPIO0:** the RK3576's deepest sleep, power mode 0, "can be waked up by GPIO
  interrupt triggered by PMUIO" alone; power mode 1 also by GPIO0, UART1, the USB's detect, the
  PMU's timer and others (TRM Part 1 Rev 1.2, 6.3.4 and PMU_WAKEUP_INT_CON).
- **While the processor is in reset** every switch rests off by its resistor; the resets and
  BOOT rest at run, by the units' own pull-ups and BOOT's 10 kΩ.

| signal | pin | GPIO — function | V | to |
|---|---|---|---|---|
| the head's eight lines and its clock | P2_21, P2_19, P4_26, P2_79, P2_77, P2_73, P2_69, P2_31; P2_51 | FlexBUS1 D0–D7, CLK (*The module*) | 1.8 | the head's port |
| RTS, the head → the Báze | P4_24 | GPIO3_D2 (pulled down: low while the head is off); its interrupt also to the BUS_MCU (GPIO3_EXP3) | 1.8 | the head's port |
| CTS, the Báze → the head | P4_28 | GPIO3_B1 (pulled down: low, not ready, while the module starts) | 1.8 | the head's port |
| FlexBUS1's CSN | P2_45 | GPIO3_D7 — FLEXBUS1_CSN_M1 | 1.8 | a test point (*The module*) |
| the head's TX, RX | P4_29, P4_31 | GPIO4_A4, A6 — UART6 M0 | 3.3 | the head's port |
| the head's reset | P4_33 | GPIO0_B6 | 3.3 | the head's port |
| the strobe | P4_62 | GPIO2_C2 — PWM1 CH2 M2 | 3.3 | the head's port, ports A–D |
| BOOT, one for all | P2_53 | GPIO4_A5 (10 kΩ to GND: run) | 1.8, through U50 | the head's port, ports A–D |
| port A: TX, RX; reset | P4_46, P4_58; P4_60 | UART4 M0; GPIO | 3.3 | port A |
| port B: TX, RX; reset | P4_38, P4_48; P4_35 | UART11 M1; GPIO | 3.3 | port B |
| port B: SPI CLK, MOSI, MISO, CS | P4_19, P4_23, P4_17, P4_21 | SPI4 M0 | 3.3 | port B |
| port C: TX, RX; reset | P4_52, P4_54; P4_56 | UART9 M0; GPIO | 3.3 | port C |
| port D: TX, RX; reset | P2_39, P2_61; P3_34 | GPIO4_B0, B1 — UART5 M1; GPIO1_C2 (its pull-up) | 1.8: TX and reset through U50, RX through U52 | port D |
| the S31's SPI CLK, MOSI, MISO, CS | P1_70, P1_72, P1_66, P1_54 | GPIO3_A0, A1, A2, A3 — SPI3 M0 | 3.3 | the S31's SPI2 |
| the S31's DATA-READY, HANDSHAKE | P1_76, P1_78 | GPIO | 3.3 | the S31 |
| the S31's EN | P1_80 | GPIO (10 kΩ to GND) | 3.3 | the S31's CHIP_PU |
| the S31's loader: TX, RX | P1_82, P1_48 | GPIO2_A6, A7 — UART8 M1 | 3.3 | its UART0: RX GPIO59, TX GPIO58 |
| the S31's BOOT | P1_52 | GPIO, open drain | 3.3 | its GPIO61 |
| the main I2C SCL, SDA | P4_11, P4_15 | GPIO0_C1, C2 — I2C0 M1 | 3.3 | BQ25895 0x6A, MAX17055 0x36, the RTC 0x51, the Tiny1-C 0x3C |
| the sensors' I2C SCL, SDA | P4_44, P4_42 | I2C5 M2 | 3.3 | U42 0x6A, U40 0x44, J7's OV5647 0x36 |
| the camera's enable | P4_39 | GPIO (10 kΩ to GND) | 3.3 | J7 CAM_IO0 |
| the camera's data | P4 | MIPI CSI, two lanes and the clock | — | J7 |
| the second camera's I2C SCL, SDA | P1_68, P1_58 | I2C2 M3 | 3.3 | the second camera connector |
| the second camera's enable | P1_74 | GPIO (10 kΩ to GND) | 3.3 | the second camera connector |
| the display | P3 | MIPI DSI, four lanes and the clock | — | J4, the Riverdi |
| the panel's RESET, STBYB | P4_7, P4_5 | GPIO | 3.3 | the Riverdi (VIH 0.7 × VDD) |
| the microphone's CLK, DATA | P1_50, P1_64 | PDM0 M3 CLK0, SDI0 | 3.3 | MK1 |
| the rangefinder's TX, RX | P1_56, P1_60 | GPIO2_B6, B7 — UART7 M0 | 3.3 | U41's RX, TX |
| the rangefinder's PWREN | P2_59 | GPIO4_B3 (10 kΩ to GND) | 1.8, through U50 | U41's PWREN |
| the radio's TX, RX | P2_11, P2_1 | GPIO0_B7, C0 — UART1 M0 | 3.3 | J11: the module's UART2 RX, TX |
| the radio's RST, BOOT0 | P2_5, P2_3 | GPIO | 3.3 | J11 |
| the knock | P2_13 | GPIO0_C4 — PWM0 CH0 M0 (100 kΩ to GND) | 3.3 | J8's gate |
| the console | P2_7, P2_9 | GPIO0_D4, D5 — UART0 M0, Rockchip's debug UART | 3.3 | test pads |
| the Tiny1-C's SPI CLK, MOSI, MISO, CS | P4_3, P4_9, P4_4, P4_1 | GPIO0_C7, D0, D1 — SPI0 M0; CS a GPIO, C5 | 3.3 | U43 |
| the Tiny1-C's reset | P4_2 | GPIO | 3.3 | U43 RS_nRST |
| the status LED | P1_46 | GPIO2_B0 | 3.3 | the LED |
| the charger's INT, the gauge's ALRT | P2_67, P2_75 | GPIO0_A0, A5 (open drain) | 1.8 | BQ25895 INT, MAX17055 ALRT |
| the buttons ▲ ▼ ◄ ► | P3_39, P3_41, P3_45, P3_47 | GPIO1_B7, B6, D0, D1 (their pull-ups) | 1.8 | the domes |
| OK, ESC, MENU, the trigger | P3_40, P3_51, P3_53, P3_54 | GPIO1_C6, D2, D3; GPIO0_B1 (their pull-ups) | 1.8 | the domes |
| the power key | P3_52 | GPIO0_B0 (a wake-up, its pull-up), through a diode | 1.8 | the power key's dome, on QON |
| wake: the RTC's alarm | P3_90 | GPIO0_A7 (open drain) | 1.8 | U25's INT |
| the heads' +3V3, a second branch | P2_33, P2_35 | GPIO (10 kΩ to GND) | 1.8 | U44, U45 ON |
| the rangefinder's, the Tiny1-C's supply | P2_37, P2_43 | GPIO (10 kΩ to GND) | 1.8 | U46 EN; U47 ON, U49 EN |
| the cell's rail to the head's port | P2_41 | GPIO (10 kΩ to GND) | 1.8 | U48 EN |
| the backlight, the scene's LEDs | P2_55, P2_49 | PWM2 CH4 M1, CH6 M0 (100 kΩ to GND) | 1.8 | U30, U31 CTRL |
| the beeper | P2_65 | PWM2 CH5 M0 (100 kΩ to GND) | 1.8 | Q10, BZ1 |

**The module's own pins** (Forlinx's manual V1.6, 2.7 and 3.5):

| pin | signal | on the Báze |
|---|---|---|
| P3_91, 93, 95, 97, 98, 99, 100 | VCC_DCIN, 5–13 V | U22's 5.2 V |
| P3_87 | CARRIER_BOARD_EN, high once the module runs (3.3 V, 10 kΩ pull-up) | U23's EN |
| P3_10 | PMIC_VDC: open, the module starts on power | open |
| P3_88 | PWRON_L, the on/off input, low active | the power key through a diode |
| P2_100 | RESET_L, low active | a sunk button to GND |
| P1_28 | SARADC_VIN0_BOOT: the module's 10 kΩ pull-up boots eMMC then USB; low at power-on is Maskrom, loading over USB | a sunk button to GND: ESD, 100 Ω, 1 nF at the pin (3.5.3) |
| P1_30 | SARADC_VIN1, RECOVERY: low at power-on (the module's 10 kΩ to 1.8 V) | a pad to GND |
| P3_14, 16, 18, 20 | USB2 OTG0 ID, VBUSDET, DM, DP | J3 |
| P1_92, 94, 98, 100 | USB2 OTG1 DP, DM, ID, VBUSDET | free |

**U50, TI SN74LV4T125** (SCLS749C; TSSOP-14, or VQFN-14 3.5 × 3.5 mm): four buffers on U23's 3.3 V,
their inputs on 1.8 V pins — high from 1.35 V at most at VCC 3–3.6 V (6.5), against the RK3576's VOH
of 0.75 × DVDD, 1.35 V, at its test current (the RK3576 datasheet Rev 1.6, 3.3): no margin on paper,
while a CMOS input taking µA sees the pin near 1.8 V. Its outputs are off while U23 is off (Ioff,
6.5). The four: port D's TX from P2_39 (UART5 M1), port D's reset from P3_34, BOOT from P2_53, the
rangefinder's PWREN from P2_59; its four OE to GND. While the processor is in reset they rest as
they did: BOOT and PWREN low by their 10 kΩ to GND, port D's reset high, at run, by P3_34's own
pull-up (GPIO1_C2_u, table 2-1). **Port D's RX** comes back to P2_61 (UART5 M1) through **U52, TI
SN74LV1T125** (SCLS745D; SOT-23-5), one buffer on 1.8 V: down from 3.3 V to 1.8 V at a 1.8 V VCC
(1), its input to 5.5 V at any VCC from 1.6 V (6.3). Its 1.8 V from **U51** (*Power*), the module
bringing out no 1.8 V rail. **The SD group** (P1_3–P1_13, the RK3576's VCCIO1) is left unused, so
nothing hangs on its supply; P3_90 high at power-on gives it to JTAG (Forlinx, 3.5.4), TMS on P1_11
and TCK on P1_13, for the bench.

**Free** ([`pins.svg`](pins.svg)): the SD group, P1_3–P1_13, left to JTAG (above); P4_37 and P4_40
at 3.3 V (GPIO2_D7, C3); 27 at 1.8 V, GPIO0_D3 (P2_29), a wake-up, among them; GPIO1_D4 (P3_46) not
counted until Forlinx says which ball it is (*The module*). GPIO0_A2 (P3_94) is the 32 kHz input and
stays alone. **To confirm when drawn:** the CSI's and the DSI's pins pin by pin.

## Open before drawing

- **The BQ25895 on the bench:** that its registers outlast the shipping mode (the sheet resets
  them only at a power-on reset, without saying it in words); what BATFET_DIS does with the
  adapter in; the polymer on SYS, REGN's 10 µF and the open D+/D−/DSEL against TI's EVM.
- **The cell:** its size for ~30 Wh; a fuse in its lead if it comes bare.
- **The radio's module:** a LoRa module with a UART for 869.4–869.65 MHz, up to 500 mW e.r.p., that
  sends and receives raw LoRa frames with the spreading factor set by us (`../popov/README.md`): the
  RAK3172-T ([`WHY.md`](WHY.md)). Open: the variant, with the antenna's connector on the module
  or with its RF pin, by the antenna's place; J11's kind; its size, by the drawing. To try on the
  bench: that its frame is a plain LoRa frame, heard by another maker's radio.
- **The buttons:** the domes — their size, force and maker — and the pads' pattern by the
  maker's drawing; the front foil and its cut-out, drawn with the box; the lines' protection
  against static, to weigh.
- **The Tiny1-C's place,** 10–20 cm from the Báze: a longer flex asked of InfiRay, else
  the extension (*The Báze's own sensors*); which half of the WP7B pair the adapter carries, by the
  camera's drawing; its frame rate on the bench.
- **The LDL-S, asked of Meskernel:** its manual — the order of its pins, its connector's kind and
  pitch, its drawing, its commands. **Its PWREN** (high from 2.0 V) from U50 at 3.3 V. Its supply:
  3.5–4.2 V in its parameter table, "< 80 mA at 3.3 V" in Meskernel's catalogue.
- **The rangefinder in the cold:** the LDL-S's table ends at −10 °C; Meskernel's article on low
  temperatures gives an LDL-S for −20 to +60 °C, seemingly another version (5 V, 0.2–50 m):
  whether a low-temperature LDL-S exists, asked of Meskernel; below −10 °C, to try on the bench.
- **The system:** that Forlinx's kernel for the module is the 6.1 too; that ESP-Hosted builds into
  it; that the boot loader starts one of the two copies and goes back by itself.
- **Forlinx's BSP:** its kernel configured by us with the FlexBUS driver and the RTC's
  (`rtc-rv3032`). Forlinx's table gives P2_19's ball as 1E21 and P4_23's as "ALK1"; by their signals
  they are 1E12 and AK1 (the RK3576 datasheet Rev 1.6, table 2-1).
- **Addresses:** the MAX17055's on the main I2C.
- The scene's four LEDs; the beeper's part and its loudness.
