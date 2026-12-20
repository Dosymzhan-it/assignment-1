import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.hash_lib import sha256


class TestHashLib(unittest.TestCase):
    def test_empty_string(self):
        expected = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        self.assertEqual(sha256(""), expected)

    def test_abc(self):
        expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        self.assertEqual(sha256("abc"), expected)

    def test_same_input_same_hash(self):
        self.assertEqual(sha256("hello"), sha256("hello"))

    def test_avalanche_effect(self):
        h1 = int(sha256("abc"), 16)
        h2 = int(sha256("abd"), 16)
        diff_bits = (h1 ^ h2).bit_count()
        self.assertGreater(diff_bits, 50)


if __name__ == "__main__":
    unittest.main()
