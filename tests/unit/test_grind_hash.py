import unittest

from impl.shrincs import H_grind, WotsCGrind


class GrindHashTest(unittest.TestCase):
  def test_grinding_counter_encoding(self):
    pk_seed = bytes(range(16))
    address = WotsCGrind(3, 0x0123456789abcd)
    digest = bytes(range(32, 64))
    # SHA-256 over the spec's byte layout, truncated to 16 bytes.
    # 00ff -> 0100 crosses the low-byte boundary.
    cases = (
      (0x0000, "b23336c6e5f61f6449056788519facd9"),
      (0x0001, "93ae26565db80bfea8b5f8df9672a204"),
      (0x00ff, "8fcd83aa79dc8f8b3c773f21b4639d3c"),
      (0x0100, "be139aee8b273457ec2ddedb40eb2bf0"),
      (0x8000, "25bd3980c51f065daf8069ad6b245f58"),
      (0xffff, "0135fd4100c91081f6eb2979992b4a64"),
    )
    for counter, expected in cases:
      with self.subTest(counter=counter):
        self.assertEqual(H_grind(pk_seed, address, digest, counter), bytes.fromhex(expected))
