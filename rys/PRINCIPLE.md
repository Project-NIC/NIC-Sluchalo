<div align="center">

# Rys: the principle

**The bodies, the units and what passes between them; the physics of every block, roughly.**

↑ [Rys](README.md) · [NIC-Sluchalo](../README.md)

</div>

---

The bodies, the units and what passes between them; then, for every block, the physics and a
rough calculation, always as a script in [`calc/`](calc). The parts are in
[`PARTS.md`](PARTS.md), what the tool must do in [`REQUIREMENTS.md`](REQUIREMENTS.md), why it
changed in [`WHY.md`](WHY.md), the names in [`NAMES.md`](../NAMES.md).

## Iskra and Rys

**Sluchalo** is the project. It is two things: **Iskra**, the sender, which lights the wall from
behind, and **Rys**, the tool held to the near face. Rys is two bodies: **Valenki**, the
undercarriage — everything that stands and does not turn — and **Kolchoz**, which turns on
Valenki's rod just off the wall — everything that turns: Rys's head and the Báze it is plugged into
([`../baze/`](../baze/README.md)). Between Iskra and Rys there is only radio; between Valenki and
Kolchoz, a bearing and a gear.

Each body is made of units, and a unit is whole — what senses, the electronics behind it, and its
share of the arithmetic go under one name.

```mermaid
flowchart LR
  subgraph F[Iskra — the sender, behind the wall]
    FA[upright] ~~~ FB[level]
  end
  subgraph V[Valenki — the undercarriage, on the wall]
    VF[the foot] --- VR[Nožka, the rod, and the grip]
  end
  subgraph K[Kolchoz — everything that turns on the rod]
    subgraph H[Rys's head]
      B[Brigáda<br/>nine receivers in a row] -->|reports| U[the head's processor]
      PR[Předseda<br/>the crossed pair] -->|reports| U
      U --> C[Kuranty<br/>the time base]
      C --> B & PR
      R[Razvedčik<br/>the angle] --> U
      MO[the motor]
    end
    subgraph Z[the Báze]
      G[Gensek<br/>the processor] --> D[Pravda<br/>the display]
      G --> MJ[Matjugalnik<br/>the sound]
      G <--> M[Kádrovák<br/>the store]
      Q[Karanténa<br/>the watch] -.- G
      P[Pajok<br/>the power]
    end
    U <-->|small port B, SPI| G
    P -->|the cell's rail| H
  end
  F -. frames through the wall .-> B & PR
  K -. channel, start, stop .-> F
  VR -- the axis, the gear, and the mark Razvedčik reads --- H
```

## The bodies

| body | what it is | what it does not |
|---|---|---|
| **Iskra** | the sender's box, behind the wall, a Báze of its own with Předseda's head: sends frames through it from two crossed senders taking turns, one upright, one level; every frame says which of them it came from and carries a counter; goes to the channel Kolchoz names | measure anything; know anything about the wall |
| **Valenki** | the undercarriage: the foot that is pressed to the wall, stands firm there and holds the head off it and square to it; Nožka, the rod, with a spur gear fixed on it; the grip | turn; carry anything electrical |
| **Kolchoz** | everything that turns on the rod: the head, with Front and Tyl, the Báze behind it, and every unit below; faced with felt where it may brush the wall, so that it slides and marks nothing | rest on the wall |

## The units

On Rys's head:

| unit | what it does | what it does not |
|---|---|---|
| **Brigáda** | nine receivers in a staggered row, the **Mužíci**, each with its own antenna facing the wall; each measures the channel of every frame and reports it | compute the picture; keep anything |
| **Předseda** | the chairman at the row's end: two antennas at right angles to each other, one to each of its two receivers, so that both components of the field are measured there — the work of two Mužíci at once. It holds **Serp** in one hand and **Molot** in the other, the only senders in Rys, and with them hands out the calibration | — |
| **Kuranty** | the time base: one edge from the head's processor, fanned out to every receiver of Brigáda and Předseda, each catching it in its own timer, so that every report carries the same time | make the receivers' phases comparable — each runs on its own crystal |
| **Razvedčik** | the angle: reads how far the head has turned on the rod | know where on the wall the rod stands |
| **the head's processor** | an STM32H723: sets the receivers, gives them their edge, collects their reports and the angle and sends them to the Báze | draw; keep anything |
| **the motor** | turns Kolchoz about Nožka, its pinion on the gear fixed there, one turn in 2–8 s; when it is off, the hand turns it | hold the tool on the wall — its balance does |

On the Báze, the same for every head ([`../baze/README.md`](../baze/README.md)):

| unit | what it does for Rys | what it does not |
|---|---|---|
| **Gensek** | the processor: tells the head what to do; draws the radio layer from the amplitudes — self-scaled, levelled, focused — and the other layers; stores them; takes the user's settings | any radio work |
| **Karanténa** | the watch: its **Felčar** keeps checking every unit while the tool runs — that every receiver reports, that its gain and noise are sane and it agrees with its neighbours, the time base, the supplies, the warmth; on a fault Karanténa declares it on Pravda and the tool stops measuring | carry on with a unit that has failed |
| **Pravda** | the display and the buttons: show the picture; set the contrast, the thresholds and the layer | — |
| **Matjugalnik** | the sound, a piezo beeper and Bluetooth headphones: tells by ear what the picture shows, in a tone and a loudness the user sets, so that a turn can be heard as well as seen | — |
| **Kádrovák** | the store: keeps every picture with its raw data; gives them to a computer | — |
| **Pajok** | the power: the cell and its charging; the head makes its own 3.3 V from the cell's rail | — |

The head has a face and a board: **Front**, the face towards the wall that carries the antennas and
shields what is behind them, and **Tyl**, the board behind it.

## What passes between them

| from | to | what | over what |
|---|---|---|---|
| Iskra | Brigáda, Předseda | frames: upright or level, a counter | radio, through the wall |
| Kolchoz | Iskra | channel, start, stop | radio, the same kind of frame |
| Předseda (Serp, Molot) | Brigáda | Samokritika's frames, one in each polarization | radio, across the head's face |
| the head's processor | Kuranty, every receiver | the sync edge | one line shared by all |
| the head's processor | the Mužíci, all at once | channel, gain, mode; a new program | one broadcast serial line to all nine; one reset for all |
| the head's processor | each receiver | its own settings; a program by its loader | the Mužíci: an SPI bus shared by three, its own chip select (which is also its boot strap); Serp and Molot: a serial link each |
| each receiver | the head's processor | a report for every frame: which frame, the time, the channel measured | the Mužíci on their SPI bus, each with a ready line; Serp and Molot on their serial link |
| Razvedčik | the head's processor | the head's angle | a serial bus |
| the head's processor | Gensek | the reports and the angle: at a hundred frames a second ~5.6 Mbit/s raw from the eleven receivers (0.5 each, `calc/body.out`) | the SPI of the Báze's small port B, Gensek its master, with a line that says data are ready |
| Gensek | the head's processor | what to do | the same SPI, or the port's UART |
| every unit | Karanténa | its state, as Felčar asks for it | the links above |
| Valenki | Kolchoz | the axis it turns on; the gear the motor turns it by; the mark Razvedčik reads | a bearing and a gear; nothing electrical |
| Pajok | the head | the cell's rail | a flat cable of its own from the Báze, J6 |
| Kádrovák | a computer | Samizdat: the pictures out | the Báze's links |

## How a picture comes to be

1. **Stand** — Valenki is pressed to the wall and holds Kolchoz off it.
2. **Samokritika** — Předseda swings Serp, then Molot: a short frame in each polarization, and every
   Mužík measures how much of it arrives. Set against the state stored when the tool was last
   known good, it shows what a knock, damp or a shifted antenna has done to each Mužík; Gensek
   scales by it, and Felčar takes it as a check. Amplitudes only: with no shared clock it says
   nothing of the delays between Mužíci.
3. **Turn** — the motor turns Kolchoz once round Nožka; Iskra sends; every receiver reports every
   frame; Razvedčik gives the angle of each.
4. **Scale** — only the amplitudes are used, each receiver's gain held fixed. In every receiver
   Iskra's upright frame is set against its level one, which cancels the receiver's gain; on every
   frame the receivers are set against one another, which cancels the sender and the room; over a
   whole turn each receiver is set against its own circle.
5. **Draw** — the picture, focused as an in-line hologram with Iskra's wave as its reference.
6. **Keep** — the picture and what it was made from go to Kádrovák.

Samokritika is a regular step; the picture does not hang on it — the turn's own scaling (step 4)
draws it without.

## The body

Valenki stands on the wall: Nožka, the rod with its rubber foot, runs out to the grip, a spur gear
fixed on it. Kolchoz turns on Nožka, driven by its own motor, whose pinion runs on that gear; with
the motor off the hand turns it. Its centre of mass lies on Nožka, so that it stays where it is left
on an upright wall. Front faces the wall: a metal plate with a thin insulating face, the antennas on
that face — they are of a kind made to sit over metal, and the plate is their ground and the shield
behind them. Behind Front sit the nine Mužíci and Předseda's two receivers, each joined to its
antenna by a short cable through Front; behind them Tyl, the head's board, and the Báze with Gensek,
Pajok, Pravda and Matjugalnik. On the head an arrow for where a turn begins and ends; on its rim,
notches to mark the wall by when it has stopped. Levša is all of it that is metal and plastic.

## The words

| word | meaning |
|---|---|
| frame | one radio packet from a sender |
| report | what one receiver measured on one frame, as it goes to Gensek |
| picture | what one turn draws of the wall, with the raw data it was made from |
| pass | one turn of Kolchoz about the rod |
| level | to set the receivers against one another from a pass |
| grain | what the wall itself shows in a picture: joints, stones, noise |

## Open

- **The motor and the balance:** the centre of mass on Nožka, then the torque, the gears, how hard
  the hand turns it through them.
- **How often the channel can change.**
- **What is still computed on the earlier head** — the ring of eight on a disc of 177 mm, ten
  receivers, a processor and two cells of its own: the table of *The picture without a shared
  clock*, `body.py` and `cpu8.py`.

## The physics

> **What these figures are.** Rough calculations, made to choose between ways of building the tool,
> not to promise what it will see. The wall is a model: a slab, or a 2D section through it, at
> single frequencies, with handbook or assumed values for brick, mortar and plaster, and objects
> that are straight cylinders. The antennas are taken as the field summed along their length; the
> room, the user and the third dimension are left out. Each script says what it leaves out. Where a
> figure matters, it is there to be measured: **only the trials on real walls give the real
> values**; the one that decides is in the project's [README](../README.md#open).

## The blocks and their scripts

| block | script | what it says |
|---|---|---|
| Iskra, the wall, the shadow | `budget.py`, `shadow.py`, `wall_fdtd.py`, `joints.py` | as in the concept: what a wall costs, the shadow of a cable, the joints' pattern |
| the face of the head | `rows.py` | the row, and what it draws against the earlier ring — below |
| the pass and the picture | `picture.py`, `nosync.py` | a turn about a rod, and the picture drawn from amplitudes alone — below |
| the head against the wall | `head8.py` | how far the head may stand off, and the depths each band sees — below |
| Samokritika | `samokritika.py` | below |
| behind the antennas | `absorber.py` | below |
| the power, the body, the frames | `body.py`, [`../baze/calc/power.py`](../baze/calc/power.py) | below |
| Gensek | `cpu8.py` | below |

Each script prints into the `.out` file of its own name; that file is the home of its figures.

## The pass: the head is turned about Nožka

Eleven receivers are eleven points; a picture is a few hundred. The rest comes from moving the head,
and the simplest movement is a turn: Nožka, a rod with a rubber foot, is pressed to the wall with
one hand, and the motor turns Kolchoz on it. The rod stands near the row's end, so that each antenna
draws a circle of its own size, but for two that share one. What the moves draw, computed on the
ring of eight (`picture.py`, `picture_moves.png`):

- about its own centre the ring would draw a ring and nothing else — all eight on one circle; a
  row of ten Mužíci about its middle sees 15 % of a 40 cm square, the row of nine about its end 27 %
  (`rows.out`);
- about a rod off the centre it fills a disc; slid instead, a receiver's leftover gain error draws
  a stripe along the stroke that looks like a pipe, while about a rod it draws rings that nothing in
  a wall imitates and that the levelling takes out;
- **both of Iskra's senders are needed**: with the upright one alone, everything that runs the other
  way is gone;
- the grain of the wall, not the noise, is the limit: ten times the noise changes nothing, and one
  turn draws what three do.

## The picture without a shared clock

Every receiver runs on its own crystal. The phase between two receivers is then new in every frame
and worth nothing; what is left of a frame is the amplitude each receiver measured on every
subcarrier, its gain held fixed. `nosync.py` (`nosync.out`, `nosync.png`) makes the reports exactly
so — each receiver's gain a few dB off, a random phase in every frame for every receiver, the sender
and the room changing by 2 dB from frame to frame — and draws the picture three ways:

1. **Levelled.** On each frame the receivers are set against one another, so the sender and the
   room fall out; over a whole turn each receiver is set against its own circle, so its gain falls
   out.
2. **Focused, as an in-line hologram.** The wall is lit by Iskra's own wave, nearly the same over
   the whole head. A cable adds its wave to it, and the change in amplitude is the part of the
   cable's wave in step with the light — Gabor's hologram, with the light itself as the reference
   instead of a clock of ours. That part can be carried back through the wall.
3. **Self-scaled.** No levelling at all: Iskra's upright frame and its level one follow each other
   within a millisecond and reach the same receiver at the same gain, so their ratio in one receiver
   has no gain in it. Against what a bare wall would give at that antenna's angle, it shows where
   the field along one direction is changed.

How far an object stands out of the rest of the wall, in dB, against the spread of the rest,
computed on the ring of eight (on the row an object stands out 0.2–1.2 dB less and the rest spreads
less too: *The face*, below):

| | levelled | focused | self-scaled |
|---|---|---|---|
| one cable, 3 cm deep | −1.8 / 2.0 | −1.5 / 1.5 | −1.3 / 2.0 |
| a 60 mm conduit with a cable in it | −7.4 / 10.3 | −2.9 / 6.7 | −6.0 / 6.5 |
| two cables 4 cm apart | −0.6 / 2.0 | −0.6 / 1.5 | −0.3 / 2.1 |
| a cable that turns | −2.2 / 2.8 | −1.6 / 2.2 | −2.4 / 2.9 |
| a 22 mm metal pipe | −4.3 / 4.8 | −3.1 / 3.4 | −3.1 / 4.5 |
| one cable, 10 cm deep | −0.4 / 1.4 | −0.4 / 0.8 | −0.3 / 1.6 |

All three draw the walls; a single cable is about as strong as the wall's grain and is seen because
it is straight and long and the grain is not — as the purpose asks of the picture. Self-scaled needs
nothing of the receivers' gains and is the most robust. **What the absence of phase costs is
depth**: a cable 10 cm deep is weak in all three. With a clock shared by all receivers, the phase
could focus it further (`picture.py`); that is the variant for later, if a C5 is ever easy to clock
from outside.

## The face

`rows.py` (`rows.out`) lays the bought antennas — the Ezurio dual-band FlexPIFA, 38.5 × 12.7 mm,
made to sit over metal — in one staggered row, 10 mm between neighbours: Předseda's two, crossed, at
one end, the nine Mužíci beside them lying across the row, five in one line and four in the other,
half a pitch apart; Nožka between Předseda and the Mužíci. **The block is about 152 × 89 mm**, the
antennas stand 11 to 104 mm from the axis, on ten circles, and **a turn covers a disc about 26 cm
across**. In `picture.py`'s model, the same walls and three turns, how far an object stands out
against the spread of the rest, in dB:

| | the row | the earlier ring |
|---|---|---|
| one cable, 3 cm deep | −1.7 / 1.9 | −1.9 / 2.1 |
| a 60 mm conduit with a cable in it | −6.7 / 9.4 | −7.9 / 10.1 |
| two cables 4 cm apart | −0.2 / 1.7 | −0.7 / 2.0 |
| a cable that turns | −1.4 / 2.1 | −2.3 / 2.9 |
| a 22 mm metal pipe | −3.5 / 4.3 | −4.2 / 4.9 |
| of a 40 cm square, seen | 27 % | 25 % |

The antennas' coupling is not in the model: neighbours in a line lie 23 mm apart, centre to centre.

## The head against the wall

The antennas sit on Front's metal plate, over a thin insulating face, 15 mm from the wall. The plate
is their ground and the shield behind them; it also makes a standing wave with the wall. `head8.py`
puts the earlier head, a disc of 177 mm, into the concept's 2D wall model — a section through the
wall, gypsum plaster, the cable in a groove — and asks what the cable changes in the field the
antenna sums (`head8_disc.out`, `head8_disc5.out`): amplitude in dB, and in brackets amplitude and
phase together.

| cable deep | channel 1 | channel 6 | channel 11 | channel 36 | channel 165 |
|---|---|---|---|---|---|
| 20 mm | −1.6 (28 %) | −1.4 (29 %) | −1.1 (29 %) | +2.4 (40 %) | +17.6 (749 %) |
| 25 mm | −0.4 (5 %) | −0.4 (5 %) | −0.5 (6 %) | +15.5 (497 %) | +7.9 (149 %) |
| 30 mm | −0.6 (23 %) | −0.8 (28 %) | −1.4 (31 %) | +4.8 (76 %) | −2.9 (42 %) |
| 35 mm | −2.0 (36 %) | −2.3 (41 %) | −2.9 (43 %) | −1.7 (23 %) | −2.0 (57 %) |
| 40 mm | −3.0 (38 %) | −3.4 (41 %) | −3.8 (42 %) | −1.3 (58 %) | +1.4 (26 %) |

- The 2.4 GHz band has **weak depths**: at 30 mm the amplitude barely moves though the field changes
  by a quarter, and at 25 mm the cable hardly shows at all. Its three channels lie too close
  together to fill them.
- The 5 GHz band sees exactly there, strongly — **but as a brightening as often as a shadow**: its
  standing wave has nodes close together, and near one a cable can raise the field many times over.
  The two bands cover each other's weak depths, and **the picture shows change either way, not
  darkness alone**, as self-scaling does. At 5 GHz the model is coarse — a millimetre's grid against
  26 mm of wavelength in brick — and has no joints, which the concept found to scatter there in a
  thin wall: the figures say where, not how much.
- **How closely the head must keep its distance** (`head8.out`, run for the earlier patch head,
  whose ground plane the disc matches within a tenth of a dB on channel 6): from 13 to 17 mm what a
  cable changes moves by a few per cent. A millimetre or two, a degree of tilt — the bound the
  requirements set — is kept with room to spare.

## Samokritika

Before a turn Předseda swings Serp, then Molot: a short frame in each polarization, and every Mužík
measures how much arrives. Set against the state stored when the tool was last known good, it shows
what a knock, damp or a shifted antenna has done to each Mužík — Gensek scales by it, and Felčar
takes it as a check. With no shared clock it says nothing of delays; and it needs no symmetry, since
each Mužík is set against itself. The picture does not hang on it: the turn's own scaling draws it
without. The farthest Mužík lies about 12 cm from Předseda, and a sender reaches them all easily.

`samokritika.py` holds what was computed for the phase, for the variant with a shared clock: sending
both ways alone does not give the receivers against one another; the ring's symmetry does, to the
accuracy of that symmetry — paths 3 % uneven cost 0.7°, 10 % cost 2.5°.

## Behind the antennas

The FlexPIFA is made to sit over metal; the plate behind it is its ground and keeps out the room,
the hand and the head's own electronics. No absorber goes between the antennas: it would muffle
Samokritika across the face. `absorber.py` (`absorber.out`) keeps what was found on absorbers,
should one be wanted at the rim: from behind, household aluminium foil stops what matters (some 50
dB in the foil alone, the seams deciding); from the front, about 30 mm of carbon foam on foil
returns about −20 dB at 2.4 GHz and −12 to −14 dB at 5.5 GHz, while films stacked within 5 mm of the
foil do nearly nothing (the foil shorts the field there) — thin absorbers are magnetic sheets.

## The body: power, weight, frames

The Báze's budget ([`../baze/calc/power.out`](../baze/calc/power.out)) has the head at **up to 1.71
A at 3.3 V** — ten receivers listening, one sending, the STM32H723 and the buffers — made on the
head from the cell's rail, 2.2 A of an empty cell; the motor is not in it yet. `body.py`
(`body.out`) counts the earlier head, 5.4 W with a display and two 18650 cells of its own, about 8 K
over the room; the weight, the warmth and the hours of the head on the Báze are to be computed
again. A plate of aluminium under the antennas' block, 3 mm at least for the screws' threads, weighs
about 110 g.

**A turn needs few frames.** The outermost antenna, 104 mm from the rod, moves 8 to 33 cm/s in a
turn of eight to two seconds; a frame every eighth of a wavelength in brick wants **ten to forty
frames a second from each sender**. At a hundred in all, the whole channel as the chip measures it
is half a megabit a second a receiver — the receivers send it raw, and the raw data the purpose
promises are the reports themselves.

Each receiver's own 48 MHz crystal has harmonics in both bands. At 2.4 GHz the 50th, 2400 MHz, lies
just below channel 1 and the 51st, 2448 MHz, between channels 6 and 11. At 5 GHz the 108th,
5184 MHz, falls inside channel 36 (5170–5190 MHz), which Iskra uses, 4 MHz from its centre: a
subcarrier or two, left out of the picture if it shows. Channel 165 is clear: the 121st and the
122nd stand at 5808 and 5856 MHz.

## Gensek

`cpu8.py` (`cpu8.out`) counts what `picture.py` does, for ten receivers, a turn of four seconds at a
hundred frames a second from each sender and sixteen groups of subcarriers, on a processor far
smaller than the Báze's (140 million multiply-adds a second): putting every report into the picture
takes half a per cent of it while the head turns, and levelling, solving and focusing at the end of
the turn about three quarters of a second. A turn's reduced reports are about a megabyte, the
picture's sums two more, the raw reports five, which go to Kádrovák. On the Báze's RK3576, a Linux
machine, neither the time nor the memory binds.

## Not computed

- **How much one antenna hears its neighbour,** 23 mm away in the row. There is no model of the
  FlexPIFA here; Samokritika measures it on the first head.
- **The FlexPIFA's own pattern and the purity of its polarization** over the plate — taken as a line
  summing the field along it.
- **The third dimension, the room and the user**, and at 5 GHz the joints.

## Computed and left

On the way to the head as decided, five things were computed and then left; their scripts stay as
the record, and [`WHY.md`](WHY.md) says why:

- **The ring of eight round Předseda** — `layout.py` (`layout.out`, `layout.png`): the same
  antennas, radial on a circle of 64 mm, Předseda in the middle, the rod 32 mm out, a disc of 177
  mm, a turn about 24 cm across. Left for the row, which sees as much with a smaller block.
- **Iljič, the mains' voltage by a plate** — `hum.py`, `iljic_amp.py`. Left to Malčik and Netopýr;
  the plate's sums serve them ([`../iljic/`](../iljic/README.md)).
- **Our own patches** — `ring8.py` (the ring of eight patches 30 × 37 mm), `patch8.out` (the patch
  tuned: −32 dB at 2.437 GHz, 55 MHz wide), `coupling8.py` (neighbours −32 to −39 dB, a ring patch
  and the middle −40 to −45 dB). Left for bought antennas.
- **A clock shared by all receivers** — the clock lines need no matching, a fixed skew being
  levelled out and its drift hundredths of a degree per kelvin (`body.py`); the phase calibration by
  symmetry (`samokritika.py`). Left: the C5 has no clock input and the one attempt on record failed.
- **Foam as a spacer and absorbers between the antennas** — above. Left for Valenki holding the head
  off the wall and for the plate.
