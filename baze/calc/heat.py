"""How warm the closed box gets: the processor, the cell, the display, over the air outside; and what
an aluminium sheet over the module is good for. A rough estimate.

Sheets one behind another, each a grid of 2.5 mm: the front cover, the aluminium, the module's own
board, the main board with the cell beside it, the display. Between them still air and radiation,
outside a film of still air. Left out: the head and the box's narrow sides. The aluminium is
painted; a bare sheet would radiate little.
Sources:
  the places          board.py
  the module at work  3.06 W, encoding video with a 7" display on; 5.87 W under stress (Forlinx's
                      manual V1.6, chapter 6)
  the processor       junction to case 0.67 K/W, to board 6.96 K/W; 125 degC at the most (RK3576
                      datasheet Rev 1.6, table 4-1 and the absolute maximum ratings)
  the backlight       2.61 W and its converter (power.py)
  the rest            2 W on the board at work, 3 W with everything on [est]
Run: python3 heat.py > heat.out
"""
import numpy as np

G = 2.5e-3
X = np.arange(-119.5, 119.5, 2.5) + 1.25                    # mm, seen from the front
Y = np.arange(-57.5, 57.5, 2.5) + 1.25
NX, NY = len(X), len(Y)
xx, yy = np.meshgrid(X, Y)
box = lambda x0, x1, y0, y1: (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)

AIR, SB = 0.027, 5.67e-8
rad = lambda eps: eps * 4 * SB * 320.0 ** 3                 # W/m2K at ~47 degC
gap = lambda mm, eps=0.82: AIR / (mm * 1e-3) + rad(eps)     # still air and radiation
FILM = 4.6 + rad(0.9) * (305 / 320) ** 3                    # natural convection 12 cm high + radiation

BOARD = box(-92, 55.5, -57, 46) | box(-108, -92, -57, -9)
CELL = box(57.5, 119.5, -57.5, 57.5)
MODULE = box(-79, -29, -55, 13)
CHIP = box(-67.5, -50, -34, -18)                            # the RK3576, 16 x 17 mm
DISPLAY = box(-82.5, 82.5, -50, 50)

def solve(p_module, p_board, p_light, plate, front=FILM, p_cell=0.2):
    """Temperatures over the outside air. plate: None or its box, 1.5 mm of aluminium."""
    F, P, B, D, M = range(5)                                # M: the module's own board
    n = NX * NY
    idx = np.arange(n).reshape(NY, NX)
    diag = np.zeros(5 * n)
    src = np.zeros(5 * n)
    A = G * G
    li, lj, lg = [], [], []
    def link(la, lb, mask, u):                              # u in W/m2K between two sheets
        k = idx[mask]; li.append(la * n + k); lj.append(lb * n + k)
        lg.append(np.full(k.size, u * A))
    def sheet(l, mask, s):                                  # s: the sheet's conductance, W/K a square
        for a, b in ((idx[:, :-1], idx[:, 1:]), (idx[:-1], idx[1:])):
            ok = mask.ravel()[a] & mask.ravel()[b]
            li.append(l * n + a[ok]); lj.append(l * n + b[ok]); lg.append(np.full(ok.sum(), s))
    def out(l, mask, u): diag[l * n + idx[mask]] += u * A
    full = np.ones_like(xx, bool)
    pl = np.zeros_like(full) if plate is None else box(*plate)
    out(F, full, 1 / (1 / front + 0.003 / 0.2))             # the cover, 3 mm of plastic
    out(D, full, 1 / (1 / FILM + 0.003 / 0.19 + 1 / gap(1)))  # the pane 3 mm, 1 mm of air before it
    sheet(F, full, 0.2 * 0.003)
    sheet(D, DISPLAY, 50 * 0.4e-3 + 0.2 * 4e-3); sheet(D, ~DISPLAY, 0.2 * 0.003)
    sheet(B, BOARD, 390 * 65e-6 + 0.5 * 1.6e-3)             # two inner planes, half of the outer ones
    sheet(B, CELL, 25 * 0.010)
    sheet(M, MODULE, 390 * 100e-6)
    if plate is not None:
        sheet(P, pl, 140 * 1.5e-3)
        link(F, P, pl, gap(6)); link(P, M, pl & MODULE & ~CHIP, gap(3)); link(P, B, pl & BOARD & ~MODULE, gap(6))
    free = ~pl
    link(F, M, free & MODULE, gap(9)); link(F, B, free & BOARD & ~MODULE, gap(12)); link(F, B, CELL, gap(2))
    link(B, D, BOARD, gap(3)); link(B, D, CELL, gap(1))
    link(M, B, MODULE, gap(1.5) + (0.16 + 0.07) / (MODULE.sum() * A))   # 400 contacts, four screws
    j = 5 * n                                               # the junction
    diag = np.append(diag, 0.0); src = np.append(src, p_module * 0.6)
    k = idx[CHIP]
    li.append(np.full(k.size, j)); lj.append(M * n + k); lg.append(np.full(k.size, 1 / 6.96 / k.size))
    if plate is not None:                                   # the pad, 1 mm of 3 W/mK, and the case
        r = 0.67 + 1e-3 / (3 * CHIP.sum() * A)
        li.append(np.full(k.size, j)); lj.append(P * n + k); lg.append(np.full(k.size, 1 / r / k.size))
    else:
        li.append(np.full(k.size, j)); lj.append(F * n + k); lg.append(np.full(k.size, 1 / (0.67 + 1 / (gap(8) * CHIP.sum() * A)) / k.size))
    src[M * n + idx[MODULE & ~CHIP]] += p_module * 0.4 / (MODULE & ~CHIP).sum()   # DRAM, PMIC
    power = box(-28, 40, 2, 28)
    src[B * n + idx[power]] += p_board / power.sum()
    src[D * n + idx[DISPLAY]] += p_light / DISPLAY.sum()
    src[B * n + idx[CELL]] += p_cell / CELL.sum()
    li, lj, lg = map(np.concatenate, (li, lj, lg))
    N = 5 * n + 1
    diag = diag + np.bincount(li, lg, N) + np.bincount(lj, lg, N)
    dead = diag == 0; diag[dead] = 1
    mul = lambda v: diag * v - np.bincount(li, lg * v[lj], N) - np.bincount(lj, lg * v[li], N)
    T = np.zeros(N); r = src.copy(); z = r / diag; p = z.copy(); rz = r @ z; r0 = rz
    for _ in range(6000):
        q = mul(p); a = rz / (p @ q); T += a * p; r -= a * q; z = r / diag; rn = r @ z
        if rn < 1e-14 * r0: break
        p = z + rn / rz * p; rz = rn
    at = lambda l, m: T[l * n + idx[m]]
    return dict(chip=T[j], module=at(M, MODULE).mean(), cell=at(B, CELL).max(), display=at(D, DISPLAY).max(),
                front=at(F, full).max(), plate=at(P, pl).mean() if plate is not None else None)

if __name__ == "__main__":
    small, large = (-82, -26, -56, 14), (-82, 17, -56, 14)
    print("== kelvins over the air outside: the processor, its module, the warmest place of the cell,"
          " of the display, of the front cover")
    for name, pm, pb, pl in (("at work, the backlight full", 3.1, 2.0, 2.9), ("at work, the backlight at half", 3.1, 2.0, 1.4),
                             ("the module under stress, all full", 5.9, 3.0, 2.9)):
        for pn, plate in (("no aluminium", None), ("a sheet of 56 x 70 mm", small), ("a sheet of 99 x 70 mm", large)):
            r = solve(pm, pb, pl, plate)
            print(f"  {name:36s} {pn:22s} {r['chip']:4.0f} {r['module']:4.0f} {r['cell']:4.0f} {r['display']:4.0f} {r['front']:4.0f}")
    r = solve(3.1, 2.0, 2.9, large, front=2.0)
    print(f"  {'at work, the front held to a wall':36s} {'a sheet of 99 x 70 mm':22s} {r['chip']:4.0f} {r['module']:4.0f} {r['cell']:4.0f} {r['display']:4.0f} {r['front']:4.0f}")
