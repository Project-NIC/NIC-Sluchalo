<div align="center">

# Iljič: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Iljič](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

- **Iljič as a part of one head:** set aside for a unit of its own for any head, in two halves
  fitted alone or both: the plate (voltage) and a small ferrite into a differential transimpedance
  input (current). One design wherever it stands; the coil gives the current near the surface on
  heads without Ariadné's rods.
- **A switched feedback or a PGA on the plate:** out; one fixed 47 pF. A switch's own capacitance
  sits across a 1 pF step, so the step cannot be made; the converter and the narrow filter cover the
  range alone: a bone-dry wall a tenth of full swing, a damp one 39 dB
  ([`calc/iljic.out`](calc/iljic.out), to redo for the ADS127L14).
- **The processor's own converter; a T network in the plate's DC path:** set aside for the
  ADS127L14, the plate and the coil each on two of its four channels, averaged, and one real
  resistor of a few GΩ. With a 24-bit converter the plate's floor is no longer the converter but
  its front: at 50 Hz the 0.7 GΩ gives 328 nV/√Hz at the output against the processor's own
  converter's 123 and the ADS's ~24 (rough, from 112 dB at 200 kS/s); 10 GΩ gives 87. Two channels
  on one signal take the converter's noise down ~3 dB at no cost (that TI describes this use:
  unverified).
- **The TLV9062 or the THS4551 on the plate:** set aside for an LMP7721. With a resistor of a few GΩ
  the amplifier's own current noise counts, which the TLV9062's sheet gives only at 1 kHz
  (23 fA/√Hz, SBOS839N); the LMP7721 is made for such an input: 3 fA bias, 10 fA/√Hz and 7 nV/√Hz at
  1 kHz (SNOSAW6E). The THS4551 has a bipolar input, up to 1.73 µA bias and 0.5 pA/√Hz (SBOS778D),
  a hundred times the resistor's 4.9 fA/√Hz.
- **Iljič on Rys, Ariadné or Jezevec:** out; it sits on Netopýr and on Malčik, both halves. Over the
  ground the soil conducts far more than it holds charge at 50 Hz (σ/ωε ≫ 1 in all but bone-dry
  soil; rough, typical values), so it screens a buried cable's charge and a plate hears little
  through it; Ariadné's four rods and Jezevec's ring do the current. On Rys, Malčik's in the hand
  and Netopýr's on the same Báze do it. Netopýr is held to a wall, where the plate finds a live
  cable with no load, as nothing else on it does; Malčik is the hand-held Iljič.
