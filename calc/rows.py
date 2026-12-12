"""Rys: rows of antennas against the ring, through picture.py's own model.

The same wall, grain, objects, gains, noise and three turns as picture.py; only where the antennas
sit (HEAD_XY), which way each lies (HEAD_PSI) and where the axis is are changed. FlexPIFA
38.5 x 12.7 mm, 10 mm between antennas for room. A thought, not a design:
the antennas' coupling at these pitches is not in the model (coupling8.py is the patch's).
Needs the public NIC-Sluchalo checked out beside the desk.  Run: python3 rows.py > rows.out
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'NIC-Sluchalo', 'calc'))
import picture as P

L, W, GAP = 0.0385, 0.0127, 0.010
UP, ALONG = math.pi / 2, 0.0                       # an antenna lying across the row / along it
P_ACROSS = W + GAP                                 # pitch of antennas lying across the row

def line():
    """One line: Předseda's two crossed in the middle (Molot across, Serp beside it along the line),
    five on one side, four on the other, the four set half a pitch over so every circle is its own."""
    xy = [(0, 0), (0, W / 2 + GAP + W / 2 + 0.006)]; psi = [UP, ALONG]
    xy += [(-P_ACROSS * (k + 1), 0) for k in range(5)]; psi += [UP] * 5
    xy += [(P_ACROSS * (k + 1.5), 0) for k in range(4)]; psi += [UP] * 4
    return np.array(xy), np.array(psi)

def rows():
    """Two rows, five and four, offset half a pitch, 5 mm between the rows for the axle."""
    y = L / 2 + 0.0025
    xy = [(P_ACROSS * (k - 2), y) for k in range(5)] + [(P_ACROSS * (k - 1.5), -y) for k in range(4)]
    return np.array(xy), np.array([UP] * 9)

def end_row(n):
    """Předseda (Molot across, Serp beside it) at one end, n Mužíci beside it in one
    row laid staggered (two offset lines, so each covers the other's gaps)."""
    xy = [(0, 0), (0, W / 2 + GAP + W / 2 + 0.006)]; psi = [UP, ALONG]
    y = L / 2 + 0.0025
    top = (n + 1) // 2
    xy += [(P_ACROSS * (k + 1), y) for k in range(top)]
    xy += [(P_ACROSS * (k + 1.5), -y) for k in range(n - top)]
    psi += [UP] * n
    return np.array(xy), np.array(psi)

RING = (P.HEAD_XY.copy(), P.HEAD_PSI.copy())
ROD = P.AXIS['mid'] * np.array([math.cos(P.ROD_AT), math.sin(P.ROD_AT)])
LAYOUTS = [  # name, antennas, the axis in the head's own coordinates
    ("today's ring, rod mid-way", RING, ROD),
    ("today's ring, turned about its centre", RING, np.zeros(2)),
    ('one line, about Předseda', line(), np.zeros(2)),
    ('one line, the rod one antenna over', line(), np.array([-P_ACROSS, 0])),
    ('two rows, axle in the middle', rows(), np.zeros(2)),
    ('two rows, axle at one third', rows(), np.array([-P_ACROSS * 2 / 3 * 1.5, 0])),
    ('Předseda + 9 staggered, axis at their edge', end_row(9), np.array([P_ACROSS / 2, 0])),
    ('Předseda + 10 staggered, axis at their edge', end_row(10), np.array([P_ACROSS / 2, 0])),
    ('Předseda + 10 staggered, axis mid-row', end_row(10), np.array([P_ACROSS * 3, 0])),
]

if __name__ == '__main__':
    g = P.grain(); walls = {}
    for name, objs in P.SCENES:
        a, b, c = P.tensor(objs); walls[name] = tuple(P.seen_by_a_patch(f * g) for f in (a, b, c))
    print('how far the object stands out / the spread of the rest, dB (picture.py\'s measure; more negative'
          ' and a smaller spread is better); three turns, amplitude only, both senders')
    for lname, (xy, psi), axis in LAYOUTS:
        P.HEAD_XY, P.HEAD_PSI = xy, psi
        P.AXIS['k'] = float(np.hypot(*axis)); P.ROD_AT = math.atan2(axis[1], axis[0]) if axis.any() else 0.0
        r = np.sort(np.hypot(xy[:, 0] - axis[0], xy[:, 1] - axis[1])) * 1000
        reach = max(np.hypot(abs(x - axis[0]) + L / 2, abs(y - axis[1]) + L / 2) for x, y in xy) * 2000
        ext = (np.ptp(xy[:, 0]) + L) * 1000, (np.ptp(xy[:, 1]) + L) * 1000
        print(f'\n{lname}: antennas {len(xy)}, block ~{ext[0]:.0f} x {ext[1]:.0f} mm, a turn ~{reach:.0f} mm across')
        print('  from the axis, mm: ' + ', '.join(f'{v:.0f}' for v in r))
        for name, objs in P.SCENES[:-1]:
            img, _ = P.draw(walls[name], 'k')
            o, s = P.stands_out(img, objs)
            print(f'  {name:36s} {o:+5.1f} / {s:4.1f}   seen {np.mean(~np.isnan(img)) * 100:3.0f} % of the 40 cm square')
