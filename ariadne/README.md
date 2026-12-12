<div align="center">

# Ariadné

**The thread, sparking and heat, in one head on the Báze.**

↑ [NIC-Sluchalo](../README.md)

</div>

---

## What it does

Three finders in one hand, for whoever must know what runs in a wall, a floor, a board or the
ground before touching it. One head on the Báze, held like a cable locator: a rod, the Báze on top,
**Klubok**, the sensing, at its foot; **one finder at a time**, chosen by the user.

1. **The thread.** It finds where a cable runs — along a wall, through a floor, across a building,
   in the ground — by the signal on it: the mains at 50 or 60 Hz and its harmonics, or the signal of
   a cable tracer the user already has, plugged in somewhere (33 kHz, 120 kHz, whatever the systems
   use). **No sender of its own:** the receiver takes 50 Hz to about 130 kHz and picks out the
   frequencies in software. It reads the cable **by its current** — its magnetic field in three
   axes at the foot, and once more higher up — so it finds a cable shorted further on, which a
   voltage probe cannot.
2. **Sparking.** At its converter's full rate the same rods hear the bursts of a joint or a cable
   sparking; what it finds, the trials show.
3. **Heat.** **Gradusnik**: the Báze's ordinary camera and its thermal one, their pictures laid
   half over each other, so that what is warm is seen where it is — the cable that carries a load,
   the terminal that is loose in a board of a thousand wires.

Metal is not Ariadné's: it has a head of its own, Jezevec.

## What the thread does that the bought ones do not

- **It shows a place, not a loudness** — where the cable is, which way it runs and how deep,
  from one place, by the direction of its field in three axes and its fall with height, not only
  a bar that grows.
- **It listens to every tracer at once**, each on its own frequency, so two cables with two
  senders are told apart, and it is of use beside the tracer a tradesman already has.
- **It hears what the mains carries** without any sender, by the current.

All three are heard or seen, and all are open: every setting and the raw signal are the
user's.

## For whom

The electrician who must find one circuit among many in a building with no drawings, and whoever
has stood with a bought tracer in front of a wall where everything lights up.

## What it is not

- Not a voltage tester: it never says that a cable is dead.
- Not a picture of the inside of a wall — that is Rys — and not a metal finder — that is
  Jezevec. It follows a cable by its signal, and says of heat that it is here.

## How we know it works

1. On a cable whose route is known, the receiver leads along that route and nowhere else.
2. Over the cable it shows the place and the direction; a neighbouring cable a hand's width away
   is not taken for it.
3. In a building where a bought tracer lights up every socket, it tells the cable from the rest.
4. Two tracers on two cables are told apart by their frequencies.
5. It sounds over a live cable in a dry wall.
6. Over a loaded cable in an open board the thermal picture shows which one, laid where the
   ordinary picture has it.
7. A person who did not build it does all this from the instructions.

## Where to find what

| file | what |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | what it must do, in ranges |
| [`PRINCIPLE.md`](PRINCIPLE.md) | the blocks, what passes between them, and the physics of each, roughly computed |
| [`PARTS.md`](PARTS.md) | the parts chosen, each with the requirement it meets |
| [`WHY.md`](WHY.md) | what was weighed and set aside, and why |
| `calc/` | `ariadne.py` and its output `ariadne.out` |
