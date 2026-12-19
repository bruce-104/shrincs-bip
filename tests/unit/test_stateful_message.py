import unittest

from impl.shrincs import H_msg_sf, PRF_msg_sf


class StatefulMessageTest(unittest.TestCase):
  def test_leaf_position_encoding(self):
    sk_prf = bytes(range(16))
    pk_seed = bytes(range(16, 32))
    sf_root = bytes(range(32, 48))
    # Empty context, a 16-byte stateless root, and the message.
    message = b"\x00\x00" + bytes(range(48, 64)) + b"abc"

    # At depth 32 the index takes four bytes in the signature, but eight
    # in both functions. Expected values were computed with hmac.digest
    # and hashlib.sha256 using the leaf bytes df 00000000 89abcdef.
    height, index = 223, 0x89abcdef
    R = bytes.fromhex("533b78b05e3b134f5e39d6721eb14dfd")
    self.assertEqual(PRF_msg_sf(sk_prf, pk_seed, height, index, message), R)
    self.assertEqual(
      H_msg_sf(R, pk_seed, sf_root, height, index, message),
      bytes.fromhex("57cdb91a5999850c65d663403dff3eeb4cd16ce8e20d17bf82127c1c737bc928"),
    )
