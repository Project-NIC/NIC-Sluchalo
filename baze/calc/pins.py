"""The Báze: the FET3576-C's four connectors, P1–P4, with the free pins marked — draws ../pins.svg.

Sources: the pins' signals from Forlinx's pin table (OK3576-C User's Hardware Manual V1.6, 2.6.2),
copied into a Markdown file: a heading `## P1` to `## P4` for each connector, then a row
`| pin | ball | signal | ... |` for each pin; each pin's GPIO and its level (GPIO_PINS below)
from the RK3576 datasheet Rev 1.6, table 2-1, joined to it by the ball; the Báze's pins (USED
below) from HARDWARE.md, *The FET3576-C's pins*. USED is checked against that table: the script
stops if they differ, so a changed pin is changed here too. A pin the module keeps for itself
("Occupied by the SoM" in Forlinx's table), or one behind a converter on the module (CONVERTED
below), is not free, and the script stops if the Báze uses it.

Run: python3 pins.py <the pin table, as Markdown> (from this folder or any other).
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMATIC = os.path.join(HERE, '../HARDWARE.md')
OUT = os.path.join(HERE, '../pins.svg')

# pin, GPIO (2_A1 = GPIO2_A1), level
GPIO_PINS = """
P1_3 2_A1 1.8/3.3, P1_5 2_A0 1.8/3.3, P1_7 2_A5 1.8/3.3, P1_9 2_A4 1.8/3.3, P1_11 2_A3 1.8/3.3
P1_13 2_A2 1.8/3.3, P1_46 2_B0 3.3, P1_48 2_A7 3.3, P1_50 2_B5 3.3, P1_52 4_C0 3.3
P1_54 3_A3 3.3, P1_56 2_B6 3.3, P1_58 4_C3 3.3, P1_60 2_B7 3.3, P1_64 2_B4 3.3, P1_66 3_A2 3.3
P1_68 4_C2 3.3, P1_70 3_A0 3.3, P1_72 3_A1 3.3, P1_74 0_D2 3.3, P1_76 2_B3 3.3, P1_78 2_B2 3.3
P1_80 2_B1 3.3, P1_82 2_A6 3.3, P2_1 0_C0 3.3, P2_3 0_C3 3.3, P2_5 0_B4 3.3, P2_7 0_D4 3.3
P2_9 0_D5 3.3, P2_11 0_B7 3.3, P2_13 0_C4 3.3, P2_19 3_D4 1.8, P2_21 3_D5 1.8, P2_29 0_D3 1.8
P2_31 3_C4 1.8, P2_33 3_C1 1.8, P2_35 4_B5 1.8, P2_37 4_A1 1.8, P2_39 4_B0 1.8, P2_41 4_A0 1.8
P2_43 4_B4 1.8, P2_45 3_D7 1.8, P2_49 4_A7 1.8, P2_51 3_D6 1.8, P2_53 4_A5 1.8, P2_55 4_A3 1.8
P2_59 4_B3 1.8, P2_61 4_B1 1.8, P2_65 4_A2 1.8, P2_67 0_A0 1.8, P2_69 3_C5 1.8, P2_71 4_C1 1.8
P2_73 3_C6 1.8, P2_75 0_A5 1.8, P2_77 3_C7 1.8, P2_79 3_D0 1.8, P3_27 1_B5 1.8, P3_28 1_C4 1.8
P3_29 1_B4 1.8, P3_30 1_C5 1.8, P3_33 1_C1 1.8, P3_34 1_C2 1.8, P3_35 1_C0 1.8, P3_36 1_C3 1.8
P3_39 1_B7 1.8, P3_40 1_C6 1.8, P3_41 1_B6 1.8, P3_42 1_C7 1.8, P3_45 1_D0 1.8, P3_46 1_D4 1.8
P3_47 1_D1 1.8, P3_48 1_D5 1.8, P3_51 1_D2 1.8, P3_52 0_B0 1.8, P3_53 1_D3 1.8, P3_54 0_B1 1.8
P3_90 0_A7 1.8, P3_92 4_B2 1.8, P3_94 0_A2 1.8, P4_1 0_C5 3.3, P4_2 0_B5 3.3, P4_3 0_C7 3.3
P4_4 0_D1 3.3, P4_5 2_D5 3.3, P4_7 2_D4 3.3, P4_9 0_D0 3.3, P4_10 3_C2 1.8, P4_11 0_C1 3.3
P4_12 3_C3 1.8, P4_14 3_B4 1.8, P4_15 0_C2 3.3, P4_16 3_B5 1.8, P4_17 4_C6 3.3, P4_18 3_B3 1.8
P4_19 4_C7 3.3, P4_20 3_B6 1.8, P4_21 4_C4 3.3, P4_24 3_D2 1.8, P4_26 3_D3 1.8, P4_28 3_B1 1.8
P4_29 4_A4 3.3, P4_30 3_B2 1.8, P4_31 4_A6 3.3, P4_32 3_A7 1.8, P4_33 0_B6 3.3, P4_34 3_D1 1.8
P4_35 2_D6 3.3, P4_37 2_D7 3.3, P4_38 2_C4 3.3, P4_39 0_C6 3.3, P4_40 2_C3 3.3, P4_42 2_C7 3.3
P4_43 3_B7 1.8, P4_44 2_C6 3.3, P4_45 3_C0 1.8, P4_46 2_D0 3.3, P4_47 3_A5 1.8, P4_48 2_C5 3.3
P4_49 3_A6 1.8, P4_52 2_C1 3.3, P4_54 2_C0 3.3, P4_56 2_D2 3.3, P4_57 3_A4 1.8, P4_58 2_D1 3.3
P4_60 2_D3 3.3, P4_61 3_B0 1.8, P4_62 2_C2 3.3, P4_23 4_C5 3.3
"""

# the Báze's pins: pin, the label in its box (the last word on its second line)
USED = """
P2_21 head D0, P2_19 head D1, P4_26 head D2, P2_79 head D3, P2_77 head D4, P2_73 head D5
P2_69 head D6, P2_31 head D7, P2_33 head D8, P4_45 head D9, P4_43 head D10, P4_57 head D11
P2_45 head D12, P2_37 head D13, P2_41 head D14, P4_24 head D15, P2_51 head CLK
P4_10 EN head3V3, P4_12 EN head3V3, P4_14 head RST, P4_16 head SWCLK, P4_18 head SWDIO1
P4_20 head SWDIO2, P4_28 head CTS, P4_30 head RTS, P4_32 EN cell, P4_34 head CSN
P3_35 head TX1, P3_33 head RX1, P3_28 head TX2, P3_30 head RX2
P4_47 strobe 1V8, P4_62 strobe 3V3, P4_39 ports BOOT
P4_56 port A TX, P4_58 port A RST, P4_60 port A RX
P4_11 port B TX, P4_15 port B RX, P4_17 port B MISO, P4_19 port B CLK, P4_21 port B CS
P4_23 port B MOSI, P4_33 port B RST, P4_35 port B DRDY
P4_48 port C RST, P4_52 port C TX, P4_54 port C RX
P2_1 port D RX, P2_3 port D RST, P2_11 port D TX
P2_35 port D EN3V3, P2_43 port D ENcell, P2_53 port B EN3V3, P2_55 port B ENcell
P2_59 port C EN3V3, P2_61 port C ENcell, P2_67 port A EN3V3, P2_75 port A ENcell
P2_39 fuses fault
P4_38 cam 1 EN, P4_40 branches RST, P4_42 sensors SDA, P4_44 sensors SCL, P4_46 cam 2 EN
P4_1 Tiny CS, P4_2 Tiny RST, P4_3 Tiny CLK, P4_4 Tiny MISO, P4_5 EN Tiny, P4_9 Tiny MOSI
P2_65 beeper, P2_13 knock, P2_7 console TX, P2_9 console RX
P1_64 panel RST, P1_66 panel STBY, P1_68 backlight
P1_70 main I2C SCL, P1_72 main I2C SDA, P1_74 charger INT, P3_54 gauge ALRT, P3_90 RTC alarm
P1_52 scene, P1_54 EN range, P1_56 range TX, P1_58 range PWREN, P1_60 range RX
P1_76 mic CLK, P1_78 mic DATA, P1_80 S31 EN, P1_82 S31 BOOT
P3_39 key ▲, P3_41 key ▼, P3_45 key ◄, P3_47 key ►, P3_40 key OK, P3_42 trigger, P3_51 key ESC
P3_53 key MENU, P3_52 power key, P3_48 keys light, P1_46 LED
"""

# the pins kept aside, not free
UNCERTAIN = 'P3_46'   # Forlinx gives its ball to P2_19 too; not counted until Forlinx answers
CLOCK_32K = 'P3_94'   # GPIO0_A2, the 32 kHz input, left alone
CONVERTED = ('P2_29', 'P2_71', 'P4_29', 'P4_31')   # behind a converter on the module: left empty
JTAG = ('P1_11', 'P1_13')

GREEN, BLUE, ORANGE = '#2ca02c', '#1f6fd1', '#ff7f0e'
YELLOW, PURPLE, TEAL = '#ffd700', '#9467bd', '#17becf'
W_CELL, H_CELL, X0 = 34, 46, 44


def table(text):
    out = {}
    for line in text.strip().split('\n'):
        for item in line.split(','):
            p, rest = item.strip().split(' ', 1)
            out[p] = rest
    return out


def main():
    gpio = {p: v.split() for p, v in table(GPIO_PINS).items()}
    used = table(USED)
    rows, taken, con = {}, set(), None
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for line in open(sys.argv[1], encoding='utf-8'):
        m = re.match(r'## (P[1-4])\s*$', line)
        if m:
            con = m.group(1)
        elif con and re.match(r'\| \d+ \|', line):
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            rows[f'{con}_{c[0]}'] = c[2]
            if 'Occupied by the SoM' in line:
                taken.add(f'{con}_{c[0]}')
    sch = set()
    for line in open(SCHEMATIC, encoding='utf-8'):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if line.startswith('|') and len(c) == 5:
            sch |= set(re.findall(r'\bP\d_\d+\b', c[1]))
    if sch != set(used):
        sys.exit(f'USED differs from HARDWARE.md: only there {sorted(sch - set(used))}, '
                 f'only here {sorted(set(used) - sch)}')
    if taken & set(used):
        sys.exit(f'the module keeps these for itself: {sorted(taken & set(used))}')
    if set(CONVERTED) & set(used):
        sys.exit(f'behind a converter on the module: {sorted(set(CONVERTED) & set(used))}')

    out, y = [], 10
    count = {'3.3': 0, '1.8': 0}

    def box(x, top, fill, stroke, n, line1, line2, ink='#000', width=1, dash=''):
        out.append(f'<rect x="{x}" y="{top}" width="{W_CELL - 2}" height="{H_CELL - 2}" '
                   f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"{dash}/>')
        out.append(f'<text x="{x + 2}" y="{top + 9}" font-size="7.5" fill="{ink}">{n}</text>')
        for k, t in ((0, line1), (1, line2)):
            if t:
                weight = 'bold' if k == 0 else 'normal'
                out.append(f'<text x="{x + W_CELL / 2 - 1}" y="{top + 22 + k * 11}" font-size="8" '
                           f'text-anchor="middle" fill="{ink}" font-weight="{weight}">'
                           f'{html.escape(t)}</text>')

    for con in ('P1', 'P2', 'P3', 'P4'):
        out.append(f'<text x="6" y="{y + H_CELL + 6}" font-size="17" font-weight="bold">'
                   f'{con}</text>')
        for k in range(1, 51):
            x = X0 + (k - 1) * W_CELL
            if k % 5 == 0 or k == 1:
                out.append(f'<text x="{x + W_CELL / 2}" y="{y + 8}" font-size="8" '
                           f'text-anchor="middle" fill="#888">{2 * k - 1}/{2 * k}</text>')
            for r, n in ((0, 2 * k - 1), (1, 2 * k)):
                p, top = f'{con}_{n}', y + 12 + r * H_CELL
                name, level = gpio.get(p, (None, None))
                sig = rows.get(p, '?')
                if p in used:
                    a, _, b = used[p].rpartition(' ')
                    box(x, top, '#e6e6e6', '#999', n, a or b, b if a else '', '#444')
                elif p in taken:
                    box(x, top, '#fff', '#bbb', n, 'taken', 'inside', '#777')
                elif p == UNCERTAIN:
                    box(x, top, YELLOW, '#000', n, name, '?', width=2,
                        dash=' stroke-dasharray="3 2"')
                elif p == CLOCK_32K:
                    box(x, top, PURPLE, '#000', n, name, '32 kHz', '#fff')
                elif level == '1.8/3.3':
                    box(x, top, TEAL, '#000', n, name, 'SD/JTAG' if p in JTAG else 'SD')
                elif p in CONVERTED:
                    box(x, top, ORANGE, '#000', n, name, 'conv.')
                elif name:
                    box(x, top, GREEN if level == '3.3' else BLUE, '#000', n, name,
                        level + ' V', '#fff', width=2)
                    count[level] += 1
                elif sig == 'GND':
                    box(x, top, '#555', '#555', n, 'GND', '', '#ccc')
                elif sig in ('—', '-', ''):
                    box(x, top, '#fff', '#ddd', n, 'NC', '', '#bbb')
                else:
                    s = sig.replace('MIPI_', '').replace('_', '')
                    box(x, top, '#fff', '#bbb', n, s[:7], s[7:14], '#777')
        y += 12 + 2 * H_CELL + 18

    legend = [(GREEN, 'free, 3.3 V'), (BLUE, 'free, 1.8 V'),
              (ORANGE, 'behind a converter on the module, left empty'),
              (YELLOW, f'{UNCERTAIN}: not counted until Forlinx says which ball it is'),
              (PURPLE, f'{CLOCK_32K}: the 32 kHz input, left alone'),
              (TEAL, 'the SD group, left to JTAG'), ('#e6e6e6', 'used by the Báze'),
              ('#fff', 'dedicated (power, CSI, DSI, USB…), taken by the module, NC'), ('#555', 'GND')]
    width = X0 + 50 * W_CELL + 10
    lx, ly = 10, y + 4
    for fill, text in legend:
        out.append(f'<rect x="{lx}" y="{ly}" width="16" height="16" fill="{fill}" stroke="#333"/>'
                   f'<text x="{lx + 21}" y="{ly + 13}" font-size="13">{text}</text>')
        lx += 420
        if lx > width - 310:
            lx, ly = 10, ly + 22
    ly += 34
    notes = ['Upper row the odd pins, lower row the even; the small number is the pin, a free pin '
             f'shows its GPIO (3_C2 = GPIO3_C2). Free: {count["3.3"]} at 3.3 V, '
             f'{count["1.8"]} at 1.8 V.',
             'Whole buses among the free pins, at 1.8 V: I2C9 M1 (P3_27 SCL, P3_29 SDA) and '
             'I2C6 M1 (P3_34 SCL, P3_36 SDA).']
    for i, t in enumerate(notes):
        out.append(f'<text x="10" y="{ly + 20 * i}" font-size="13">{t}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{ly + 34}" '
           'font-family="sans-serif"><rect width="100%" height="100%" fill="white"/>'
           + ''.join(out) + '</svg>')
    open(OUT, 'w', encoding='utf-8').write(svg)
    print(f'{os.path.normpath(OUT)}: free {count["3.3"]} at 3.3 V, {count["1.8"]} at 1.8 V')


if __name__ == '__main__':
    main()
