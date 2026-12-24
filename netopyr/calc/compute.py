"""Netopýr: what the map costs the Báze's processor to compute, roughly.

Counts floating-point operations (a complex multiply-add = 8). Rough: no memory traffic, no
overheads; a processor sustains perhaps a third to a half of its peak on such loops.
"""
import math

FS = 192_000         # samples a second, each microphone, once the bits are turned into sound
NFFT = 1024          # FFT length -> bins ~188 Hz apart, ~188 frames a second
N = 64               # microphones, Ucho's
PDM = 3.072e6        # the microphones' clock, one bit a cycle each (../HARDWARE.md)


def fft_flops(n):
    return 5 * n * math.log2(n)


def need(grid, bins, fps, clean_iter=0, n=N):
    frames = FS / NFFT
    ffts = n * fft_flops(NFFT) * frames                 # every channel, all the time
    csm = 8 * n * (n + 1) / 2 * bins * frames           # the cross-spectral matrix, Hermitian
    beam = 8 * n * n * grid * bins * fps                # w^H R w at every point and bin
    clean = 8 * n * n * grid * bins * fps * clean_iter  # CLEAN-SC, each iteration ~ one more map
    return ffts, csm, beam, clean


CASES = [
    ("coarse map, 32 x 24, 5 bins, 10 fps", 32 * 24, 5, 10, 0),
    ("coarse map + CLEAN-SC 10 it., 2 fps", 32 * 24, 5, 2, 10),
    ("fine map, 64 x 48, 20 bins, 10 fps", 64 * 48, 20, 10, 0),
    ("fine map + CLEAN-SC 10 it., 5 fps", 64 * 48, 20, 5, 10),
]

# Coarse everywhere, fine only round the peak: the whole field at 32 x 24, 5 bins, and a
# 16 x 16 patch at the fine pitch, 10 bins, cleaned (3 iter.), at 5 frames/s.
ZOOM = [("coarse field", 32 * 24, 5, 10, 0), ("fine patch round the peak, cleaned", 16 * 16, 10, 5, 3)]

if __name__ == "__main__":
    print(f"{N} microphones, {FS/1000:.0f} kHz, FFT {NFFT}")
    print("case                                   FFT   CSM   map  CLEAN  total GFLOP/s")
    for lab, g, b, f, c in CASES:
        parts = [x / 1e9 for x in need(g, b, f, c)]
        print(f"{lab:37s} " + " ".join(f"{x:5.2f}" for x in parts) + f"  {sum(parts):6.2f}")
    print(f"\nthe raw bits from the head: {N * PDM / 1e6:.1f} Mbit/s; as sound, 16 bit: {N * 16 * FS / 1e6:.1f} Mbit/s")
    tot = sum(sum(need(g, b, f, c)[1:]) for _, g, b, f, c in ZOOM) + need(1, 1, 1)[0]
    print(f"\ncoarse field at 10 fps + fine cleaned patch round the peak at 5 fps: {tot/1e9:.2f} GFLOP/s")
    # The Báze's RK3576: four Cortex-A72 at up to 2.2 GHz, four Cortex-A53 beside them (its datasheet
    # Rev 1.6, 1.2.1 and the recommended operating conditions).
    per_cycle = tot / (4 * 2.2e9)
    print(f"  over the RK3576's four Cortex-A72 at 2.2 GHz: {per_cycle:.2f} operations a core's cycle;"
          " one scalar multiply-add a cycle makes 2")
