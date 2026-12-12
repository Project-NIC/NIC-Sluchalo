<div align="center">

# Why not

**So that nobody takes it up again without knowing.**

↑ [NIC-Sluchalo](README.md)

</div>

---

What was weighed for Rys and set aside, and why. What was computed for a variant left is in
[`PRINCIPLE.md`](PRINCIPLE.md#computed-and-left), its scripts kept in [`calc/`](calc/). What was
weighed for each part is in its own folder: [the Báze](baze/WHY.md), [Netopýr](netopyr/WHY.md),
[Ariadné](ariadne/WHY.md), [Jezevec](jezevec/WHY.md), [Iljič](iljic/WHY.md),
[Malčik](malcik/WHY.md), [Popov](popov/WHY.md).

## The head

- **A head slid over the wall:** set aside for a head turned about a rod. About its own centre a
  turned head draws only a ring, about a rod off its centre a full disc (`calc/picture.py`); a small
  picture is enough, and turning takes it best.
- **Optical-flow sensors for the head's position:** out. With a turn only the angle is wanted, and
  it is measured on the rod by a magnetic sensor.
- **A ring of nine patches and eleven receivers:** set aside for eight around Předseda and ten
  receivers. The nine were for a head sliding under a sender of unknown field; a turned head takes
  every direction anyway, and in the model the eight draw what the nine did (`calc/array.py`, the
  three layouts weighed; `calc/ring8.py`).
- **A foam spacer between the head and the wall:** out. Foam grips and is soft; the head does not
  touch the wall, Valenki's wide foot on the rod stands firm on it, and where Kolchoz may brush the
  wall it wears hard smooth felt, which slides on paint and scuffs nothing.
- **Antennas of our own, the patches:** set aside for bought ones. An antenna of our own varies
  from piece to piece, a bad one radiates into its neighbours, and one that holds 50 Ω over 2.4 GHz
  and the whole 5 GHz band is beyond what could be designed here or measured; a bought antenna of a
  type its maker certifies with modules is the smaller evil (`calc/patch_fdtd.py`,
  `calc/patch8.out`, `calc/coupling8.py`).
- **Bare chips as the receivers:** left for later. The first head is built from ready-made,
  certified modules, each a receiver with one interface, so that a bare chip can take its place.
- **The ring of eight around Předseda:** set aside for one staggered row: Předseda (Serp and Molot
  crossed) at one end, the nine Mužíci beside it lying across the row in two lines half a pitch
  apart, the axis at the edge between Předseda and the Mužíci; eleven receivers. In picture.py's
  model, the same walls and three turns, the antennas' coupling not in it (`calc/rows.py`): a block
  ~152 × 89 mm against the ring's 166 mm disc, a turn ~256 mm across against ~245 mm, 27 % of the
  40 cm square seen against 25 %; the objects stand out 0.2–1.2 dB less, the rest spreads a little
  less. Ten Mužíci would see 31 %; the axis mid-row only 15 %.
- **A friction clutch on Nožka, a worm or a bevel gear:** out. Rys is turned by a motor, ideally
  brushless with a planetary gearbox, in the tool and turning with it, its pinion on a spur gear
  fixed on Nožka, so the tool still turns by hand when the motor is off; Nožka carries nothing
  electrical, and the angle stays Razvedčik's. A motor turns evenly at the speed `PRINCIPLE.md` asks
  (a turn in 2–8 s); a worm or a bevel gear would lock the turn against the hand; the clutch held
  the tool against its own weight on an upright wall, and the balance does it now, the tool's
  centre of mass on Nožka. **A gimbal motor straight on the rod:** weighed and left — no gears, but
  the rod through a hollow shaft of 4.5–5.6 mm (GetFPV: Tiger GB2208, GB4106) and much torque
  wherever the balance is not exact.

## The clock

**One 48 MHz clock for every receiver,** so that their phases could be compared: set aside. The
ESP32-C5 has no clock input, and Espressif's checklist calls its crystal compulsory; the one
attempt on record to run eight C5s from a shared clock (a DigiKey forum thread, June 2026) failed
to boot and found no fix. Even with a shared clock, every chip's synthesizer locks at a new phase
after each reset and change of channel (the ESPARGOS authors). And a head with every receiver on
its own crystal, its phases thrown away, draws the same pictures from the amplitudes alone; what it
loses is sharpness in depth (`calc/nosync.py`). A shared clock may come back with bare chips, only
to sharpen depth.

## Iljič

- **Iljič on Rys:** out. Pressed to the wall, one plate and one ferrite at one point say only that
  something is live or carries a current there, with no place in the picture; the voltage near the
  surface is Malčik's in the hand and Netopýr's on the same Báze. The head is spared Iljič's
  processor, its amplifiers, the ferrite and the plate, and the port's second UART is free.
- **Iljič as a layer of the turned picture:** set aside. It is a mode of its own, the tool held by
  its grip like a voltage tester: the turn and the Wi-Fi would put into it what nobody knows.

## The knock and the cameras on Rys

- **A knock in the head, Datel with eight microphones:** dropped from Rys. A knock suits steel and
  sheets, disbonds and laminates, and is of no use in masonry: air-coupled impact-echo resolves
  about half a wavelength, 10–30 cm at what a tap carries, and a piezo pulse sharp enough for a
  conduit must touch the wall and reaches a few centimetres. Datel is now Netopýr's knock, on a
  head of its own.
- **The piezo trials** — the discs through a brick, the conduit, the tap, the sound without
  contact: dropped with their bench list. The knock and the sound left Rys; it stands on the radio
  alone.
- **Two cameras on the turning head:** set aside. They have no place on a head that turns;
  Gradusnik, the camera and the thermal camera laid over each other, is the Báze's.

## The processor and the links

- **A NUCLEO-H7A3 as Gensek:** set aside for an STM32N6 on Alientek's ATK-CNN647B core board. The
  N6 was first left for its ball package and a board of our own; a ready core board removes both,
  and brings an NPU.
- **Every receiver on a UART:** set aside. The N6's connectors carry ten usable UARTs and the base
  takes one, so eleven receivers and the module do not fit; the receivers are on SPI, three to a
  bus, Předseda apart on its own UARTs, so that sending and reading never wait on each other.

## Iskra

- **Iskra, two heads on a Báze of its own:** Předseda and Popov, the sender into a wire. One sender
  for Rys's Wi-Fi and Ariadné's wire, set on the Báze's display; it works while they do. Popov is
  on the port's channel A through its isolator, Předseda's head on B, its own STM32H723 driving the
  two ESP32-C5 and what is added later. **A third UART from the Báze** (it could run on D8 and D9,
  free on a head that sends no stream): not needed.

## The running time

- **A running time in hours:** none promised, in any tool; as long as the compact size allows.
  Whatever the hours, a mode that drains the cell sooner can be found; the aim is the longest life
  the size allows.
