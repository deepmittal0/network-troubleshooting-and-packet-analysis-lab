import unittest
from packet_metrics import loss
class TestPacket(unittest.TestCase):
    def test_loss(self): self.assertEqual(loss(100,85),15)
    def test_none(self): self.assertIsNone(loss(0,0))
    def test_zero(self): self.assertEqual(loss(100,100),0)
    def test_full(self): self.assertEqual(loss(100,0),100)
    def test_excess(self):
        with self.assertRaises(ValueError): loss(1,2)
    def test_negative(self):
        with self.assertRaises(ValueError): loss(-1,0)
