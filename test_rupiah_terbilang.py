import unittest
from rupiah_terbilang import terbilang, format_rupiah, spell_rupiah

class TestTerbilang(unittest.TestCase):
    def test_basics(self):
        self.assertEqual(terbilang(0), "nol")
        self.assertEqual(terbilang(11), "sebelas")
        self.assertEqual(terbilang(115), "seratus lima belas")
        self.assertEqual(terbilang(1000), "seribu")
        self.assertEqual(terbilang(2026), "dua ribu dua puluh enam")
    def test_large(self):
        self.assertEqual(terbilang(1500000), "satu juta lima ratus ribu")
        self.assertEqual(terbilang(1000000000), "satu miliar")
    def test_negative(self):
        self.assertEqual(terbilang(-5), "minus lima")
    def test_format_and_spell_rupiah(self):
        self.assertEqual(format_rupiah(1500000), "Rp1.500.000")
        self.assertEqual(format_rupiah("1500.5", decimals=2), "Rp1.500,50")
        self.assertEqual(spell_rupiah(150050),
                         "seratus lima puluh ribu lima puluh rupiah")
        self.assertTrue(spell_rupiah("100.25").endswith("dua puluh lima sen"))

if __name__ == "__main__":
    unittest.main()
