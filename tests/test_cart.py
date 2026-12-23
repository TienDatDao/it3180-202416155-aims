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


class DiscountTests(unittest.TestCase):
    def setUp(self):
        self.cart = Cart()
        with redirect_stdout(StringIO()):
            self.cart.add_dvd(DigitalVideoDisc("DVD A", cost=35))
            self.cart.add_dvd(DigitalVideoDisc("DVD B", cost=65))

    def test_discount_returns_amount_due(self):
        self.assertEqual(self.cart.total_cost_with_discount(20), 80)
        self.assertEqual(self.cart.total_cost(), 100)

    def test_discount_boundaries(self):
        for percent, expected in [(0, 100), (100, 0)]:
            with self.subTest(percent=percent):
                self.assertEqual(self.cart.total_cost_with_discount(percent), expected)

    def test_invalid_discount(self):
        for percent in (-1, 150):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    self.cart.total_cost_with_discount(percent)
