#!/usr/bin/env python3
"""Indonesian number-to-words (terbilang) and Rupiah formatting.

For receipts, invoices, and school worksheets where the amount must be
spelled out: 1500000 -> "satu juta lima ratus ribu rupiah".
Handles negatives and sen (cents). Standard library only.
"""
import argparse
from decimal import Decimal, ROUND_HALF_UP

UNITS = ["", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh",
         "delapan", "sembilan", "sepuluh", "sebelas"]
SCALES = [(10**15, "kuadriliun"), (10**12, "triliun"), (10**9, "miliar"),
          (10**6, "juta"), (10**3, "ribu")]

def _below_1000(n):
    parts = []
    hundreds, rest = divmod(n, 100)
    if hundreds:
        parts.append("seratus" if hundreds == 1 else f"{UNITS[hundreds]} ratus")
    if rest:
        if rest < 12:
            parts.append(UNITS[rest])
        elif rest < 20:
            parts.append(f"{UNITS[rest - 10]} belas")
        else:
            tens, ones = divmod(rest, 10)
            parts.append(f"{UNITS[tens]} puluh" + (f" {UNITS[ones]}" if ones else ""))
    return " ".join(parts)

def terbilang(n):
    """Spell an integer in Indonesian. 1000 -> 'seribu', 0 -> 'nol'."""
    n = int(n)
    if n == 0:
        return "nol"
    if n < 0:
        return "minus " + terbilang(-n)
    parts = []
    for value, name in SCALES:
        if n >= value:
            head, n = divmod(n, value)
            if value == 1000 and head == 1:
                parts.append("seribu")
            else:
                parts.append(f"{terbilang(head)} {name}")
    if n:
        parts.append(_below_1000(n))
    return " ".join(parts)

def format_rupiah(amount, decimals=0):
    """1500000 -> 'Rp1.500.000'; with decimals=2 -> 'Rp1.500.000,00'."""
    q = Decimal(1).scaleb(-decimals)
    d = Decimal(str(amount)).quantize(q, rounding=ROUND_HALF_UP)
    sign = "-" if d < 0 else ""
    whole, _, frac = f"{abs(d):f}".partition(".")
    grouped = f"{int(whole):,}".replace(",", ".")
    return f"{sign}Rp{grouped}" + (f",{frac}" if decimals else "")

def spell_rupiah(amount):
    """150050 -> 'seratus lima puluh ribu lima puluh rupiah' (sen spelled too)."""
    d = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    sign = "minus " if d < 0 else ""
    whole = int(abs(d)); sen = int((abs(d) - whole) * 100)
    text = f"{sign}{terbilang(whole)} rupiah"
    if sen:
        text += f" {terbilang(sen)} sen"
    return text

def main(argv=None):
    p = argparse.ArgumentParser(description="Spell an amount in Indonesian (terbilang).")
    p.add_argument("amount", help="amount, e.g. 1500000 or 150050.75")
    a = p.parse_args(argv)
    print(format_rupiah(a.amount))
    print(spell_rupiah(a.amount).capitalize())
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
