"""Malčik: the link between the two processors — what crosses it, how much of a UART it
fills, and how much of the line's own signal falls into the measured band.

The sizes here are allowances to size the line by, not a format.
Each line is marked: [sheet] from a datasheet, [sums] from another script's output or the
page, [set] chosen here, [est] estimated.

Sources:
  STM32H723, ST DS13313 Rev 5: its UARTs to 17 Mbit/s (3.34); 1 Mbyte of flash (the
    features); the loader in its system memory (3.4).
  STM32H7A3, ST DS13195 Rev 8: its UARTs to 10 Mbit/s (3.36).
  ../../popov/calc/popov.out: the stream at 300 kS/s a channel; a 1024-point transform ten
    times a second; Popov's frame of 4 bytes, 0.6 s long at its fastest.
  ../README.md: four channels, sixteen tones at the most, the band 50 Hz to ~130 kHz.
"""
import math

TICK = 10                # [sums] the readings and the transform, times a second
CHANNELS = 4             # [sums]
BINS = 1024 // 2         # [sums] a 1024-point transform of a real stream
BIN_BYTES = 2            # [set]
TONES = 16               # [sums] four Popovs' tones at the most
TONE_BYTES = 8           # [set] a tone's size and angle on one channel
POPOVS = 4               # [sums]
FRAME_BYTES = 4          # [sums] Popov's frame on the wire
FRAME_S = 0.6            # [sums] its length at its fastest
SOUND_HZ = 100           # [set] how often the tone's level is sent
OVERHEAD = 12            # [set] a mark, a kind, a number, a length; a CRC-32
WIRE_BITS = 10           # a start bit, eight bits, a stop bit
BAND_HZ = 130e3          # [sums] the top of the measured band
FLASH = 1 << 20          # [sheet] the H723's flash, bytes
RATES = (1e6, 2e6, 4e6, 10e6)   # 10 Mbit/s: [sheet] the H7A3's top
LOADER_BAUD = 115200     # [set] a usual rate for ST's loader; its own top by AN2606

ROWS = (
    ("the spectrum, every channel", BINS * BIN_BYTES, CHANNELS * TICK),
    ("the readings, every tone on every channel", TONES * CHANNELS * TONE_BYTES, TICK),
    ("the level for the sound", 4, SOUND_HZ),
    ("Popov's frames, four Popovs at their fastest", FRAME_BYTES, POPOVS / FRAME_S),
    ("the state, and that the H723 lives", 16, TICK),
)


def in_band(rate, steps=2000):
    """[est] The part of a random two-level stream's power under BAND_HZ: the integral
    of T*sinc^2(f*T) over -BAND_HZ..BAND_HZ, T one bit."""
    t = 1 / rate
    df = BAND_HZ / steps
    total = 0.0
    for i in range(steps):
        x = math.pi * (i + 0.5) * df * t
        total += (math.sin(x) / x) ** 2 * t * df
    return 2 * total


print("What the H723 sends, with %d bytes around each frame:" % OVERHEAD)
total = 0.0
for name, size, per_s in ROWS:
    rate = (size + OVERHEAD) * per_s
    total += rate
    print("  %-46s %5d B x %5.1f /s = %6.0f B/s" % (name, size, per_s, rate))
bits = total * WIRE_BITS
print("  %-46s %27.0f B/s" % ("together", total))
print("  on the wire, %d bits a byte: %.0f kbit/s" % (WIRE_BITS, bits / 1e3))
print("  the commands the other way: a few frames a second, not counted")
print()
print("A UART at:        filled   busy in each 0.1 s   under %d kHz   against 1 Mbit/s"
      % (BAND_HZ / 1e3))
base = None
for r in RATES:
    share = bits / r
    part = in_band(r)
    heard = share * part
    base = base or heard
    print("  %4.0f Mbit/s     %4.0f %%        %5.1f ms          %4.1f %%          %5.2f"
          % (r / 1e6, 100 * share, 100 * share, 100 * part, heard / base))
print("  under %d kHz: the part of the line's signal that lies in the measured band"
      % (BAND_HZ / 1e3))
print("  [est, a random stream]; against 1 Mbit/s: that part times the time it is on.")
print()
print("The whole of the H723's flash, %d KB, through the line:" % (FLASH / 1024))
for r in (LOADER_BAUD, 2e6, 4e6):
    print("  at %9.0f bit/s: %5.1f s" % (r, FLASH * WIRE_BITS / r))
