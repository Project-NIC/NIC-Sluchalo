<div align="center">

# The Báze: Kuranty

**Every clock of the Báze and its heads.**

↑ [The Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

Each head samples on its own oscillator and gives the clock its packets go on; the Báze gives
the strobe, the same on every port. No timer, no PPS.

## On Netopýr's head, Ucho (`../netopyr/HARDWARE.md`)

| clock | made from | goes to |
|---|---|---|
| **XIN, 24.576 MHz** | Y1, the head's one oscillator → the RP2354B's XIN (up to 50 MHz, RP2350 datasheet 8.2) | its PLL |
| **the system clock, 147.456 MHz** | the PLL ×36 ÷6, the VCO at 884.736 MHz (750–1600 MHz, 8.6) | the cores, the PIO, the DMA |
| **the microphones' 3.072 MHz** | a state machine of the PIO, the system clock ÷ 48 | U11 and U12 (SN74LVC126A), a star, one gate a petal → the 64 microphones; the two reading state machines latch on both its edges |
| **the bus clock, 36.864 MHz** | the system clock ÷ 4, half high and half low | the cable → FlexBUS1's CLK on the Báze; it stands between the bursts |

## On the Báze

| clock | where | note |
|---|---|---|
| the head's bus clock | FlexBUS1's CLK (P2_51), in its slave mode | the packets; FlexBUS1's delay line places its sampling |
| **the strobe** | PWM1 CH2 M2 (P4_62) | the same on every port |
| **3.072 MHz** to the audio microphone | PDM0 CLK0 M3 (P1_50) | MK1, the IM69D130 |
| the RK3576's own | on the module (Forlinx) | its cores, its NPU, its buses |
| the ESP's own | on its module | Wi-Fi, Bluetooth |
| the cameras' own | on the Pi camera module and in the Tiny1-C | their pixel clocks |
| UARTs, SPIs | the RK3576's PLLs | asynchronous to the audio — the UARTs within ±2 % of their rates |

## Why it holds together

- **The bus need not run on the sampling clock:** the packets carry their numbers, and a burst of
  64 packets, 2.67 ms of sound, goes in 1.79 ms on the bus.
- **All 64 on one clock:** the microphones' 3.072 MHz leaves one state machine and reaches every
  petal through one gate of U11 or U12; the two reading state machines start on the same clock
  (CTRL.NEXTPREV_SM_ENABLE), so one packet number is one time in both.
- **The moment of reading** is a set cycle of the system clock, 6.8 ns a step, inside the
  microphones' valid data, 40 to 165 ns after their edge (SPH0641LU4H-1 Rev B).
- **Nanoseconds between channels do not matter:** 20 ns is 7 µm of sound's path.
- **To see on the bench:** the microphones' clock's edge at the farthest petal; the bit's place
  at the RP2354B.

## Open

- Y1's part: its jitter, its edge and its level at XIN (the RP2350 datasheet gives none, 8.2).
