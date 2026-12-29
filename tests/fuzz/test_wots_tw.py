import unittest

from impl.shrincs import wots_tw_message_to_indexes, wots_tw_message_to_indexes_alt
from tests.fuzz.fuzz_case import fuzz, rand_bytes


class FuzzWotsTwMessageToIndexesTest(unittest.TestCase):
  @fuzz(cases=100)
  def test_both_implementations_agree(self, rng, _):
    message = rand_bytes(rng, 16)
    self.assertEqual(
      wots_tw_message_to_indexes(message), wots_tw_message_to_indexes_alt(message)
    )


if __name__ == "__main__":
  unittest.main()
