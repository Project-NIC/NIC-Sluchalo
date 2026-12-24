<div align="center">

# The parts

**The chief parts of every tool, and where each is chosen.**

↑ [NIC-Sluchalo](README.md)

</div>

---

Each tool names its parts, each with the requirement it meets, on its own page; this table only
gathers the chief ones.

| part | the chief parts | chosen in |
|---|---|---|
| **the Báze** | Forlinx FET3576J-C (Rockchip RK3576J); one Li-pol cell of 10 Ah, 37 Wh, TI BQ25895 charger, MAX17055 gauge; Riverdi RVT70HSMNWN00 7" MIPI DSI display; OV5647 camera and InfiRay Tiny1-C thermal camera; Meskernel LDL-S rangefinder; LSM6DSV16X IMU; SHT45; ESP32-S31-WROOM-1U or -1; a RAK3172-T on a small port, optional | [`baze/HARDWARE.md`](baze/HARDWARE.md) |
| **Rys** | eleven ESP32-C5 receivers in one staggered row, nine of the Mužíci and Předseda's two, each with a dual-band antenna; its head's own ST STM32H723 | [`rys/PARTS.md`](rys/PARTS.md) |
| **Iskra** | Předseda's head: two ESP32-C5 on its own STM32H723 | [`rys/PARTS.md`](rys/PARTS.md) |
| **Netopýr** | Ucho: 64 SPH0641LU4H-1 microphones read by two RP2354B, 32 each | [`netopyr/HARDWARE.md`](netopyr/HARDWARE.md) |
| **Ariadné** | four rods on TI THS4551 transimpedance fronts, a TI ADS127L14, an ST STM32H723 | [`ariadne/PARTS.md`](ariadne/PARTS.md) |
| **Jezevec** | the ring Tlapa, an ADS127L14 on its STM32H723, as every head that hears a field | [`jezevec/PRINCIPLE.md`](jezevec/PRINCIPLE.md) |
| **Iljič** | the plate on a TI LMP7721, the ferrite on a TI THS4551, both on an ADS127L14 | [`iljic/README.md`](iljic/README.md) |
| **Malčik** | ST STM32H723 for Iljič and STM32H7A3 for the rest; Nordic nPM1300; a 3.5" IPS display, Focus LCDs E35RM-I-XS800-N; an OV5640 camera; an SD NAND; ESP32-S31-WROOM-1 | [`malcik/README.md`](malcik/README.md) |
| **Popov** | one amplifier chip, SGMICRO SGM8434-2Q, guarded onto a live line | [`popov/README.md`](popov/README.md) |
