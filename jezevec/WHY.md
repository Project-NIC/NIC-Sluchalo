<div align="center">

# Jezevec: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Jezevec](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

- **Metal as one of Ariadné's finders:** set aside for a head of its own, Jezevec, its end Tlapa, a
  ring on three spokes. A coil's size is free in a head of its own, and its drive up to about a
  megahertz is beyond the converter; Ariadné's ferrite rods inside a coil's field would drift its
  balance with temperature.
- **A field from kilohertz to the megahertz, in decades of 1-3-10:** set aside for 0.5–128 kHz,
  eight tones an octave apart and 500 Hz, at once. The objects asked for answer below ~100 kHz; an
  octave resolves the material's fingerprint finer than 1-3-10; the head's DAC carries ~128 kHz;
  every tone is a whole multiple of 500 Hz, so each falls exactly in a bin of a 2 ms frame, 2048
  samples at 1024 kS/s (512 Hz would fall in none).
- **The processor's own converter:** set aside for the ADS127L14, the converter every head that
  hears a field has; for the metal alone the processor's own was enough
  ([`calc/jezevec.out`](calc/jezevec.out)). With it Jezevec listens too: a mode with the sender
  off, the listening winding alone hearing what is there from 50 Hz — the mains, a tracer, other
  signals in its band — found by the firmware. A large ring hears a cable's current through more
  ground than a plate hears its charge, and the ring is there already: the mode costs a front
  reaching down to 50 Hz and the firmware.
- **Iljič on Jezevec:** out; over the ground the soil screens a buried cable's charge, and the ring
  does the current.
- **A single-ended link over the rod; a reset line through the plug:** set aside. On a long rod
  outdoors, in static, a differential pair, a full-duplex RS-485; the Báze switches the head's power
  anyway, so the ring is reset by switching its power and the reset takes no wire through the plug.
