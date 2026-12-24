<div align="center">

# Báze: Kuranty

**Every clock of the Báze and its heads.**

↑ [Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

Each head samples on its own oscillator and gives the clock its packets go on; the Báze gives
the strobe, the same on every port. No timer, no PPS.

## On Netopýr's head, Ucho (`../netopyr/HARDWARE.md`)

| clock | made from | goes to |
|---|---|---|
| **XIN, 12.288 MHz** | Y1, the head's one oscillator (SiTime SiT8008B) → the XIN of both RP2354B (up to 50 MHz, RP2350 datasheet 8.2) | their PLLs |
| **the system clock, 147.456 MHz** | each chip's PLL ×72 ÷6, the VCO at 884.736 MHz (750–1600 MHz, 8.6) | its cores, its PIO, its DMA |
| **the microphones' 3.072 MHz** | U10's PIO, the system clock ÷ 48; 2.048 MHz, ÷ 72, at every start and after every sleep | U11 and U12 (SN74LVC126A), a star, one gate a petal → the 64 microphones; both RP2354B read it from the wire and latch on both its edges |
| **the bus clock, 18.432 MHz** | U10's PIO, the system clock ÷ 8, half high and half low | both RP2354B, which send on it; the cable → FlexBUS1's CLK on the Báze; it stands between the bursts |

## On the Báze

| clock | where | note |
|---|---|---|
| the head's bus clock | FlexBUS1's CLK (P2_51), in its slave mode | the packets; FlexBUS1's delay line places its sampling |
| **the strobe** | PWM1 CH1 M3 (P4_47) at 1.8 V for the heads' port, CH2 M2 (P4_62) at 3.3 V for the small ports | two channels of one controller, set alike and started by one write: the same on every port |
| **3.072 MHz** to the audio microphone | PDM0 CLK1 M3 (P1_76) | MK1, the IM72D128, by J13 |
| the RK3576's own | on the module (Forlinx) | its cores, its NPU, its buses |
| the ESP's own | on its module | Wi-Fi, Bluetooth |
| the cameras' own | on the Pi camera module and in the Tiny1-C | their pixel clocks |
| UARTs, SPIs | the RK3576's PLLs | asynchronous to the audio — the UARTs within ±2 % of their rates |

## Why it holds together

- **The bus need not run on the sampling clock:** the packets carry their numbers, and a burst, 64
  packets of each RP2354B, 5.33 ms of sound, goes in 3.58 ms on the bus.
- **All 64 on one clock:** the microphones' 3.072 MHz leaves one state machine and reaches every
  petal through one gate of U11 or U12; both RP2354B read it from the same wire and count from its
  first edge, so one packet number is one time in both.
- **The moment of reading** is a set number of cycles after the edge, 6.8 ns a step, inside the
  microphones' valid data, 40 to 165 ns after their edge (SPH0641LU4H-1 Rev B); the two chips' own
  clocks may lie a cycle apart, which the window takes.
- **Nanoseconds between channels do not matter:** 20 ns is 7 µm of sound's path.
- **To see on the bench:** the microphones' clock's edge at the farthest petal; the bit's place
  at each RP2354B; the words' place against the bus clock at the Báze.
