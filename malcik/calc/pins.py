"""Malčik: the H7A3's pins, checked against its datasheet.

    python3 pins.py <ST DS13195 Rev 8, the PDF> > pins.out

Reads Table 7 (the pins, the LQFP144 column) and Tables 8-17 (the alternate functions) out of
the PDF with pdfplumber and checks the plan below: every pin is on the LQFP144, none is used
twice, every function stands on its pin under the number printed, and only the SD NAND stands
on the pins of the 3.3 V supply (VDDMMC, the structures with "s").
"""
import re
import sys

import pdfplumber

# (pin, function, what it is for) -- "out", "in": a plain pin; "add": Table 7's own columns
PLAN = [
    ("PD8", "USART3_TX", "the link, to the H723's PA10"),
    ("PD9", "USART3_RX", "the link, from the H723's PA9"),
    ("PD10", "out", "the H723's NRST, open drain"),
    ("PD11", "out", "the H723's BOOT0"),
    ("PC6", "DCMI_D0", "the camera's D0"),
    ("PC7", "DCMI_D1", "the camera's D1"),
    ("PC8", "DCMI_D2", "the camera's D2"),
    ("PC9", "DCMI_D3", "the camera's D3"),
    ("PC11", "DCMI_D4", "the camera's D4"),
    ("PD3", "DCMI_D5", "the camera's D5"),
    ("PE5", "DCMI_D6", "the camera's D6"),
    ("PE6", "DCMI_D7", "the camera's D7"),
    ("PA6", "DCMI_PIXCLK", "the camera's pixel clock"),
    ("PA4", "DCMI_HSYNC", "the camera's line signal"),
    ("PB7", "DCMI_VSYNC", "the camera's frame signal"),
    ("PA8", "MCO1", "the camera's clock"),
    ("PD12", "I2C4_SCL", "the camera's I2C"),
    ("PD13", "I2C4_SDA", "the camera's I2C"),
    ("PD14", "out", "the camera's RESET"),
    ("PD15", "out", "the camera's PWDN"),
    ("PG2", "out", "the camera's switch"),
    ("PE11", "SPI4_SS", "the display's CS"),
    ("PE12", "SPI4_SCK", "the display's SCL"),
    ("PE13", "SPI4_MISO", "the display's SDO"),
    ("PE14", "SPI4_MOSI", "the display's SDA"),
    ("PE15", "out", "the display's RS"),
    ("PE10", "out", "the display's reset"),
    ("PD6", "SDMMC2_CK", "the SD NAND's clock"),
    ("PD7", "SDMMC2_CMD", "the SD NAND's command"),
    ("PG9", "SDMMC2_D0", "the SD NAND's D0"),
    ("PG10", "SDMMC2_D1", "the SD NAND's D1"),
    ("PG11", "SDMMC2_D2", "the SD NAND's D2"),
    ("PG12", "SDMMC2_D3", "the SD NAND's D3"),
    ("PD1", "UART4_TX", "the radio's UART2, to it"),
    ("PD0", "UART4_RX", "the radio's UART2, from it"),
    ("PD4", "out", "the radio's RST"),
    ("PD5", "out", "the radio's BOOT0"),
    ("PC10", "out", "the radio's supply switch"),
    ("PA2", "USART2_TX", "the ESP32's RXD0"),
    ("PA3", "USART2_RX", "the ESP32's TXD0"),
    ("PA0", "out", "the ESP32's EN"),
    ("PA1", "out", "the ESP32's IO0"),
    ("PG0", "out", "the ESP32's supply switch"),
    ("PE1", "UART8_TX", "the rangefinder's UART, to it"),
    ("PE0", "UART8_RX", "the rangefinder's UART, from it"),
    ("PE2", "out", "the rangefinder's switch-off line"),
    ("PE3", "out", "the rangefinder's supply switch"),
    ("PA11", "add:OTG_HS_DM", "USB D-"),
    ("PA12", "add:OTG_HS_DP", "USB D+"),
    ("PA9", "add:OTG_HS_VBUS", "kept free for the USB's VBUS"),
    ("PB10", "I2C2_SCL", "the I2C of the power chip, the two LED drivers, the sensors"),
    ("PB11", "I2C2_SDA", "the same"),
    ("PB12", "in", "the power chip's interrupt"),
    ("PB13", "out", "the ADP8866's reset"),
    ("PB14", "out", "the LM3645's EN"),
    ("PG3", "in", "the button up"),
    ("PG4", "in", "the button down"),
    ("PG5", "in", "the button OK"),
    ("PG6", "in", "the button ESC"),
    ("PB5", "TIM3_CH2", "the beeper"),
    ("PA13", "add:SWDIO", "the debug pads"),
    ("PA14", "add:SWCLK", "the debug pads"),
    ("PB3", "add:TRACESWO", "the debug pads"),
    ("PH0", "add:OSC_IN", "kept for a crystal"),
    ("PH1", "add:OSC_OUT", "kept for a crystal"),
    ("PC14", "add:OSC32_IN", "kept for a 32 kHz crystal"),
    ("PC15", "add:OSC32_OUT", "kept for a 32 kHz crystal"),
]
# what the text says of the pins left free: checked, not counted as used
SPARE = [
    ("PB4", "TIM3_CH1"), ("PA8", "TIM1_CH1"),
]
V33 = {"PB8", "PB9", "PD6", "PD7", "PG9", "PG10", "PG11", "PG12", "PG13", "PG14"}


def clean(cell):
    return re.sub(r"\s+", " ", (cell or "").replace("\n", " ")).strip()


def read(path):
    pdf = pdfplumber.open(path)
    pins, af, table = {}, {}, {}
    for number in range(48, 68):                      # Table 7
        for t in pdf.pages[number - 1].extract_tables():
            if not t or len(t[0]) != 20:
                continue
            for row in t:
                r = [clean(c) for c in row]
                if r[11] in ("", "-") or r[15].startswith("Pin name") or r[0].startswith("Pin/"):
                    continue
                name = re.split(r"[-( ]", r[15])[0]
                pins.setdefault(name, []).append(
                    {"no": r[11], "name": r[15], "type": r[16], "struct": r[17], "add": r[19]})
    for number in range(68, 79):                      # Tables 8-17
        page = pdf.pages[number - 1]
        m = re.search(r"Table (\d+)\. Port ([A-K]) alternate functions", page.extract_text() or "")
        for t in page.extract_tables():
            if not t or len(t[0]) != 18:
                continue
            for row in t:
                r = [clean(c) for c in row]
                if re.fullmatch(r"P[A-K]\d+", r[1]):
                    for i in range(16):
                        v = r[2 + i].replace("_ ", "_").replace("/ ", "/")
                        if v and v != "-":
                            af.setdefault(r[1], {})[i] = v
                    table[r[1]] = int(m.group(1)) if m else 0
    return pins, af, table


def function(pin, fn, af, table):
    for i, v in af.get(pin, {}).items():
        if fn.upper() in re.split(r"[/ ]+", v.upper()):
            return f"{fn}, AF{i} (Table {table[pin]})"
    return None


def main():
    pins, af, table = read(sys.argv[1])
    io = {k: v[0] for k, v in pins.items() if v[0]["type"] == "I/O" and k != "NRST"}
    wrong, seen = [], set()
    print("the H7A3's pins on the LQFP144, by ST DS13195 Rev 8, Table 7 and Tables 8-17")
    print(f"pins of the package read: {sum(len(v) for v in pins.values())}; for use: {len(io)}\n")
    for pin, fn, use in PLAN:
        p = io.get(pin)
        if p is None:
            wrong.append(f"{pin}: not on the LQFP144")
            continue
        if pin in seen:
            wrong.append(f"{pin}: used twice")
        seen.add(pin)
        if (("s" in p["struct"].split("_")[-1]) != (pin in V33)
                or (pin in V33) != fn.startswith("SDMMC2")):
            wrong.append(f"{pin}: the supply of its structure {p['struct']}")
        if fn in ("out", "in"):
            what = fn
        elif fn.startswith("add:"):
            what = fn[4:] + " (Table 7)"
            if fn[4:] not in p["name"] + " " + p["add"]:
                wrong.append(f"{pin}: no {fn[4:]} in Table 7")
        else:
            what = function(pin, fn, af, table)
            if what is None:
                wrong.append(f"{pin}: no {fn} in its table")
                what = fn + " ?"
        print(f"{pin:5}{p['no']:>4}  {p['struct']:8} {what:32} {use}")
    print()
    for pin, fn in SPARE:
        what = function(pin, fn, af, table)
        if what is None or pin not in io:
            wrong.append(f"{pin}: no {fn} in its table")
        print(f"also on {pin} ({io[pin]['no']}): {what}")
    free = [k for k in io if k not in seen]
    free.sort(key=lambda k: (k[1], int(k[2:])))
    print(f"\nused or kept: {len(seen)}; free: {len(free)}")
    print("free: " + " ".join(free))
    print("free on the 3.3 V supply: " + " ".join(k for k in free if k in V33))
    for word in ("DAC", "OPAMP"):
        print(f"free with {word} in Table 7: "
              + " ".join(k for k in free if word in io[k]["add"]))
    for fn in ("DCMI_PIXCLK", "DCMI_HSYNC", "DCMI_VSYNC", "DCMI_D5", "DCMI_D6", "DCMI_D7"):
        where = [k for k in io if function(k, fn, af, table)]
        print(f"{fn} stands on: " + " ".join(where))
    print("\nthe check: " + ("passed" if not wrong else "FAILED\n" + "\n".join(wrong)))


if __name__ == "__main__":
    main()
