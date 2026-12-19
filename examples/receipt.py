"""Print a tiny receipt line using rupiah_terbilang."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from rupiah_terbilang import format_rupiah, spell_rupiah

amount = 1500000
print(f"Total: {format_rupiah(amount)}")
print(f"Terbilang: {spell_rupiah(amount).capitalize()}")
