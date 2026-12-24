<div align="center">

# Báze: the heads' driver

**How a head's data get from the cable to our program, described. Words only, no code.**

↑ [Báze](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

A head sends its data in bursts under RTS and CTS (`HARDWARE.md`, *The module*, FlexBUS1, and *The
heads' port*). Three parts of the RK3576 take them in, each with one job. What is marked **a
proposal** is not settled yet.

| part | its job | never does |
|---|---|---|
| **the BUS_MCU,** the small Cortex-M0 | sets FlexBUS1 for the next burst, answers RTS with CTS | read the data |
| **the driver,** ours, built into the kernel | gives the memory, wakes the program | read or compute the data |
| **the program** | parts the two chips' bytes, checks the CRCs, computes | touch FlexBUS1 or its pins |

FlexBUS1's own DMA writes the data into the memory. Nobody copies them.

## The ring

- **One piece of memory,** taken when the system starts and never given back. It has to be whole,
  for FlexBUS writes to plain addresses (`rk3576.dtsi` gives it no IOMMU), and below 4 GB, for the
  BUS_MCU counts in 32 bits. The kernel's `dma_alloc_pages` gives such a piece.
- **A slot holds one burst:** 132 096 bytes of Ucho's in 33 pages, 135 168 bytes, so every slot
  begins on a page and on FlexBUS's step of 64 bytes.
- **64 slots, a proposal:** 8.65 MB, 0.34 s of sound. So long may the program be late before the
  head has to wait, and the head itself then holds 21.3 ms more.
- **Cached memory.** Uncached, every read of the program's would go out to the DDR. So the driver
  clears a slot from the cache before the program gets it (`dma_sync_single_for_cpu`), and again
  when the slot goes back. The program may only read the ring, so nothing of its own is ever left
  in the cache to fall over a new burst.

## One burst

1. The BUS_MCU writes the next slot's address into FLEXBUS_DMA_DST_ADDR0, in units of 4 bytes, and
   the burst's length into FLEXBUS_DMA_DST_LEN0, in bytes, and FLEXBUS_RX_NUM, in words of the
   bus's width: 66 048 words of 16 bits. It switches the receiver on and raises CTS.
2. The head raises RTS, sends, and lowers RTS. FlexBUS1 raises its interrupt when it has its count.
3. The BUS_MCU has seen both, the interrupt and RTS low, and waits until FlexBUS1's DMA has written
   the last bytes (FLEXBUS_STATUS bit 7). It lowers CTS and switches the receiver off, which also
   empties its FIFO (FLEXBUS_ENR).
4. It adds one to the count of full slots, sends the count to the driver and goes to step 1. All of
   this has 1.75 ms, what is left of each burst's time.
5. The driver clears the slot from the cache and wakes the program.

**A spoilt burst** never reaches the program. RTS low with the count not full, a FIFO overflow
(FLEXBUS_RISR bit 3) or a DMA error: the BUS_MCU switches the receiver off, counts the burst as
dropped and sets the same slot again. In the ring there are only whole bursts, and a gap shows in
the packets' numbers. An extra edge does not show here; the packets' CRC finds it.

**A full ring:** the BUS_MCU leaves CTS low until the program gives a slot back. It never writes
over a slot the program has not given back.

## What the BUS_MCU and the driver say to each other

Two of the RK3576's mailboxes, one each way, each message two numbers of 32 bits
(`rockchip-mailbox.c`; Rockchip pairs mailbox 0 and 3 in `rk3576-amp.dtsi`).

| way | message |
|---|---|
| to the BUS_MCU | the ring's address, the slots' size and count, the burst's length, the settings below; start; stop |
| to the BUS_MCU | how many slots the program has given back since the start |
| to the driver | how many slots are full since the start, how many bursts were dropped |

The counts only grow, so a newer message says all an older one did. When the mailbox is still full,
the sender tries again with the newest count, until it is taken. No other shared memory is needed.

## What the program sees

One device file, opened by one program at a time.

| call | what it does |
|---|---|
| set | the bus's width, 8 or 16 lines; the burst's length, a multiple of 64 bytes and at most a slot; the clock's edge; the delay line's step, 0–127, or off |
| map | the whole ring, for reading only |
| start, stop | the stream; after a start the counts begin at zero |
| next | gives back the slots read, sleeps until there is a full one, and says how many are full and how many were dropped |

- **One call a burst,** 187.5 a second; a program that is late gets several slots by one call.
- **The driver knows no head.** What the packets hold is the program's matter; it reads the head's
  kind on its UART and sets the width and the length by it.
- **Silence:** no burst for 100 ms, a proposal, and *next* returns with that instead of sleeping on,
  so a head pulled out or a stopped BUS_MCU does not hang the program.
- **The program gone,** closed or fallen: the driver stops the stream by itself.
- **The delay line, a proposal:** at a head's first start the program goes through the steps, looks
  at the packets' CRCs and takes the middle of the steps that pass.

## Who holds what

- **The driver** takes FlexBUS's place in the device tree instead of Rockchip's
  (`rockchip-flexbus.c`). It switches on FlexBUS's four clocks and its power domain, sets the pins,
  and keeps them on while the stream runs.
- **The BUS_MCU** alone writes FlexBUS's registers, reads RTS and drives CTS. Linux leaves those
  two pins alone. The rest of their bank, GPIO3, is Linux's; each bank has interrupts of its own for
  the BUS_MCU (`HARDWARE.md`, *Who answers*).
- **The BUS_MCU's firmware** is ours, on Rockchip's HAL (`hal_flexbus_adc.c`, single mode). U-Boot
  loads it and starts it before Linux (`drivers/cpu/rockchip_amp.c`, `fit_standalone_ext_release`,
  in Rockchip's U-Boot); Linux only keeps its clocks on (`rk3576-amp.dtsi`). It waits, touching
  nothing, until the driver tells it to start. It lies beside the kernel in both copies of the
  system, so the two always fit each other.

## Without the BUS_MCU

If Forlinx's system cannot carry it, the driver does the BUS_MCU's steps itself, in the interrupts
of FlexBUS and of RTS, on a core of its own. The ring, the calls and the program stay as they are.

## Open

- Whether our firmware may run on the BUS_MCU in Forlinx's system, asked of Forlinx.
- Whether FlexBUS1 can be switched off in the middle of a burst and start clean: the TRM says that
  its FIFO is emptied, not what becomes of a DMA write under way.
- GPIO3 shared by the BUS_MCU and Linux: Rockchip's own firmware for the BUS_MCU once made Linux
  lose GPIO interrupts, mended in its v1.04 (rkbin, `RK3576_EN.md`).
- The proposals: the slots' number, the 100 ms, the search for the delay line's step.
