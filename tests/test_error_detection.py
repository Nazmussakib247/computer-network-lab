import unittest

from tests import paths  # noqa: F401

import error_detection as ed


def flip(bits, i):
    return bits[:i] + ("0" if bits[i] == "1" else "1") + bits[i + 1:]


class TestParity(unittest.TestCase):
    def test_parity(self):
        self.assertEqual(ed.even_parity_bit("1011001"), "0")
        self.assertEqual(ed.even_parity_bit("1011000"), "1")
        self.assertTrue(ed.check_even_parity("10110010"))
        self.assertFalse(ed.check_even_parity("10110011"))


class TestChecksum(unittest.TestCase):
    def test_textbook_header(self):
        # IPv4 header example with the checksum field set to zero
        header = bytes.fromhex("450000730000400040110000c0a80001c0a800c7")
        self.assertEqual(ed.internet_checksum(header), 0xB861)

    def test_verify(self):
        data = b"Computer Networks"
        cs = ed.internet_checksum(data)
        self.assertTrue(ed.verify_checksum(data, cs))
        self.assertFalse(ed.verify_checksum(b"Computer Networkz", cs))


class TestCRC(unittest.TestCase):
    def test_textbook_example(self):
        code, rem = ed.crc_encode("1101011011", "10011")
        self.assertEqual(rem, "1110")
        self.assertEqual(code, "11010110111110")
        self.assertTrue(ed.crc_check(code, "10011"))

    def test_detects_single_bit_errors(self):
        code, _ = ed.crc_encode("1101011011", "10011")
        for i in range(len(code)):
            self.assertFalse(ed.crc_check(flip(code, i), "10011"))


class TestHamming(unittest.TestCase):
    def test_encode(self):
        self.assertEqual(ed.hamming74_encode("1011"), "0110011")

    def test_corrects_every_single_bit_error(self):
        for n in range(16):
            data = format(n, "04b")
            code = ed.hamming74_encode(data)
            self.assertEqual(ed.hamming74_decode(code), (data, 0))
            for i in range(7):
                self.assertEqual(ed.hamming74_decode(flip(code, i)), (data, i + 1))


if __name__ == "__main__":
    unittest.main()
