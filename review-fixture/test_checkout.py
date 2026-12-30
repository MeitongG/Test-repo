import unittest

from checkout import line_total


class LineTotalTest(unittest.TestCase):
    def test_multiple_items(self):
        self.assertEqual(line_total(2500, 2), 5000)

    def test_zero_items(self):
        self.assertEqual(line_total(2500, 0), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            line_total(2500, -1)
