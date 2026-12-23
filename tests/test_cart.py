import unittest
from contextlib import redirect_stdout
from io import StringIO

from aims.cart import Cart
from aims.dvd import DigitalVideoDisc


class CartTests(unittest.TestCase):
    def test_add_dvd_until_full(self):
        cart = Cart()
        discs = [DigitalVideoDisc(f"DVD {i}") for i in range(1, 21)]

        with redirect_stdout(StringIO()):
            for disc in discs:
                self.assertTrue(cart.add_dvd(disc))
            self.assertFalse(cart.add_dvd(DigitalVideoDisc("DVD 21")))

        self.assertEqual(cart.items, discs)
