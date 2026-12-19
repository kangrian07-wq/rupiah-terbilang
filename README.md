# rupiah-terbilang

Convert numbers to Indonesian words (*terbilang*) and format Rupiah amounts,
for receipts, invoices, and school worksheets where the total must be
spelled out. Zero dependencies, Python 3.9+.

## Try it in 1 minute

```bash
python3 rupiah_terbilang.py 1500000
# Rp1.500.000
# Satu juta lima ratus ribu rupiah

python3 examples/receipt.py
```

## Usage

```python
from rupiah_terbilang import terbilang, format_rupiah, spell_rupiah

terbilang(2026)          # "dua ribu dua puluh enam"
terbilang(1000)          # "seribu"  (not "satu ribu")
format_rupiah(1500000)   # "Rp1.500.000"
spell_rupiah("100.25")   # "seratus rupiah dua puluh lima sen"
```

Correct Indonesian special cases are handled: `seratus`, `seribu`,
`sebelas`, `... belas`, scales up to kuadriliun, negatives, and sen.

## Tests

```bash
python3 -m unittest -v
```

MIT licensed.
