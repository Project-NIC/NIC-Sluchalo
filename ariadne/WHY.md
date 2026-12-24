<div align="center">

# Ariadné: why not

**The graveyard: what was weighed and set aside, and why.**

↑ [Ariadné](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

## What it finds

- **A knock in Ariadné:** out; Ariadné finds the thread, sparking and heat. A knock suits steel and
  sheets, disbonds and laminates, and is of no use in masonry: a tap carries some 10–20 kHz, a
  wavelength of 10–30 cm in brick and plaster, so microphones above the wall draw no sharper than
  about half of it, where plaster is hollow, never a cable. A pulse sharp enough for a conduit must
  touch the wall and be heard by contact piezos, and plaster damps it within a few centimetres:
  another, dearer instrument. The knock lives on as Netopýr's tap mode, Datel
  ([`../netopyr/`](../netopyr/README.md)).
- **Metal in Ariadné:** out, to a head of its own, Jezevec. A coil's size is free in a head of its
  own, and its drive up to about a megahertz is beyond the converter; ferrite rods inside a coil's
  field would drift their balance with temperature.
- **Voltage, Iljič on Ariadné:** out. Over the ground the soil conducts far more than it holds
  charge at 50 Hz (σ/ωε ≫ 1 in all but bone-dry soil; rough, typical values), so it screens a
  buried cable's charge and a plate hears little through it; the four rods do the current. A cable
  with no load, which carries no current, is not Ariadné's to find.
- **A tool of its own, with its own display, box, core board and battery:** set aside for a head on
  the Báze, as Netopýr and Rys are. One base for every tool, so a head is all that is designed for a
  new tool; heat is Gradusnik, the Báze's camera and thermal camera laid over each other.

## The rods and how it is held

- **A finder swept over the ground at one height:** set aside for the hold of a cable locator: a
  thin rod, two plates, the Talíře, near its foot, three rods on the lower plate and a fourth on the
  upper, the Báze on top. The depth comes from one place, by the fall of the level field with
  height, as the professional locators measure it.
- **The tilt left to the user:** out; the Báze sends the tool's tilt to the head. A tilt moves the
  upright field's zero by the depth × tan(tilt), 5° by 8.7 % of the depth
  ([`calc/ariadne.out`](calc/ariadne.out)); the requirement asks a tenth.
- **A voltage amplifier on each rod with a stage falling as 1/f:** set aside for a virtual short, a
  transimpedance front, the Talíře 25 cm apart. Above R / 2πL the shorted rod's current follows the
  field itself, flat, with no shaped stage; the short damps the coil's resonance; one amplifier a
  rod; ~6 dB more at the low frequencies with the larger rod. 25 cm keeps the depth within 10 % to a
  metre.
- **A PGA in front of the converter:** out; the four rods go on the ADS127L14's four channels
  straight.
- **Two lengths, a wall head (the Talíře ~10 cm apart) and a ground head (a 1 m rod, ~75 cm apart,
  10 × 200 mm rods), the same electronics:** computed, not built. The depth's error grows as the
  depth outruns the spacing: 10 cm keeps a wall's few centimetres within 1.5 %, 75 cm keeps 3 m
  within 5 %. One length is built for now, the Talíře 20–30 cm apart; the build is modular, another
  rod takes the same electronics, and for a wall the small tool Malčik is thought of.

## Reading the field

- **The mains at a fixed frequency, its fundamental alone:** set aside; 50 or 60 Hz told by itself,
  with its harmonics to about 1 kHz, each followed alone. Loads draw different harmonics —
  switching supplies and LEDs the odd ones, rectifiers and drives the 5th and 7th — so following one
  tells cables apart; the software separates them at no cost. The plate hears little of them: the
  mains' voltage is nearly a sine, the harmonics are in the current.
- **Every field read as one current; the place by the peak:** set aside. The lines in the spectrum
  are told by themselves, one current or a pair by a sweep, the depth only for one current, the
  place by the null. A pair's field read as one current errs 55–88 % in depth; the sweep tells them
  apart with no depth known; a peak spreads a metre over a deep cable, the null does not.
- **Sparking on hardware of its own:** out; a second mode of the firmware at the converter's full
  rate, the same four rods, for a joint or a cable sparking: 1024 kS/s, its sinc4 filter at OSR 16
  in max-speed mode, 101 dB (the high-speed mode's 1066.6 kS/s, at OSR 12, gives only 93 dB;
  SBASAM0B Table 6-2), nothing added but a PSRAM on an Octo-SPI for its snippets. A 50 ms snippet of
  four channels at that rate is ~614 kB, over the H723's 564 KB of RAM. What it finds, the trials
  show.
