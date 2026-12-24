<div align="center">

# Netopýr: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Netopýr](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## The picture

- **A raw recording kept with the picture:** set aside. The picture is saved, compressed, and
  nothing more; the raw stream stays only as the bench's live link to a PC during the development.
- **ST's MB1854 camera (IMX335, ToF, IMU):** set aside for a Raspberry Pi OV5647 module on a longer
  flex. The picture only has to show where the sound is: the display's 1024 × 600 at 10–15 fps.
- **An OV2640 (ESP32-CAM):** weighed, its own ISP sparing the processor's tuning, and left for the
  long cable the camera needs to the propeller's middle: its parallel bus, eight lines and a clock
  at full swing without grounds between them, would cross-talk and radiate past the microphones;
  CSI-2's low-swing pairs with grounds between run 15–50 cm.

## The microphones

- **32 microphones, or 64 on two half-boards:** set aside for 64, every place fitted, on one round
  board, Ø 18 cm, eight staggered arms: Ucho. It is better than Fluke ii915's 64; the traces run
  straight to each microphone, no empty pads and stubs to reflect on; no halves, no joins between
  them.
- **A square board:** set aside for the disc. The same judge ([`calc/layout.py`](calc/layout.py)),
  64 microphones, 10 m, 25–45 kHz: the disc's eight arms 64 cm, ghost −15.0 dB
  ([`calc/spiral8.out`](calc/spiral8.out)); the arms unwound into an 18 × 18 cm square 56 cm,
  −13.8 dB at best ([`calc/spiral_sq.out`](calc/spiral_sq.out)); scattered over the square 48 cm,
  −13.1 dB ([`calc/scatter_sq.out`](calc/scatter_sq.out)). The square is sharper, the disc's
  ghosts lower, and the ghosts decide: a faint leak beside a loud one.

## Reading the microphones

- **Converters on the head:** set aside; Ucho takes the microphones' bits and the Báze's processor
  turns and filters them. The PCMD3180 records three or four microphones at 192 kHz, not eight
  (SBASA14A 6.3.6, SBAA381C). Weighed: sixteen converters on the linear-phase filter — flat to
  57.6 kHz, not enough; twenty-four converters — too big a head to build; the ADAU7118 — eight at
  192 kHz, flat to about 35 kHz; the PCMD3140 — no gain; an FPGA — a tool of its own to learn;
  seven H723 on their SAI's PDM inputs; the H723's serial inputs — fourteen where sixteen are
  wanted; its DFSDM — four filters. The University of Antwerp reads the same microphone so, a
  microcontroller taking the bits and a processor filtering (arXiv 2509.10029).
- **Two STM32H723 reading a port by a timer and the DMA, sixteen lines:** set aside for the RP2354B
  reading by its PIO. The H723's DMA reaches its ports through the D2-to-D3 bus, whose time no ST
  document gives (AN4891 Rev 7, 2.4.3; RM0468 Rev 3, 2.1), so the moment of each read waited on the
  bus. The STM32H7R/S has no such bridge but no cycle count either (RM0477 Rev 10, 2.1, chapter 12).
  The RP2354B's PIO latches the lines at a set cycle and a FIFO takes up the DMA's wait (RP2350
  datasheet, 11.1, 12.6).
- **One RP2354B for all 64 microphones, eight lines to the Báze:** set aside for two, 32 microphones
  and eight lines each. One chip has 47 of its 48 pins taken; two have sixteen to spare each. The
  sixteen lines carry the same 36.9 MB/s at 18.432 MHz instead of 36.864, so a word stands ~20 ns on
  either side of its edge instead of 13.6; each chip keeps 21 ms of sound for a late answer instead
  of 11; and each stands within its own half, the microphones' lines 2.05 m in all against 2.53. The
  two stay in step by reading both clocks from the same wires.
- **A clock chip for the microphones and the bus:** out; U10's PIO divides both from its own clock,
  half high and half low. TI's CDCEL913 keeps its output's duty within 45–55 % (SCAS849I, odc), the
  microphones ask for 48–52 % above 2.4 MHz (SPH0641LU4H-1 Rev B); and it neither starts them slowly
  nor stops after a burst. **The Báze's clock on the bus:** out; the head gives the bus its clock.
- **An RP2350B with a flash and a working memory beside it:** out; six chips instead of two, for
  sound the head need not keep: the Báze answers within 50 µs (`../baze/HARDWARE.md`, *The module*)
  and the chip's own memory holds 21 ms. The RP2350B has the same pins (RP2350 datasheet, 14.3), so
  a later board can take it with the memories beside.
- **The commands on the chip's USB, or on the memory's pins, where its built-in UART loader stands
  (RP2350 datasheet, 5.8):** out; there are pins enough for a UART apart from both, and a blank chip
  is loaded over SWD.
- **Turning the bits on the head:** dropped. Done in software it gains nothing, and the
  untransposed words spread a burst on the cable over many microphones.
- **A neural-network accelerator (Hailo-10H class):** out. The map is small linear algebra, some
  10⁶ complex products a frame, which the Báze's cores do; a chip made for INT8 convolutions fits it
  badly. A network would earn its place taking the ghosts out or telling a leak from a bearing, and
  both want recorded data to train on first.
- **Equivalent-time sampling, as a sampling oscilloscope builds a fast signal from repeats:** out.
  It needs a signal that repeats and a trigger tied to it; a leak's hiss is turbulence, never the
  same twice. The band is set by the bits' decimation, not by the sampling.
