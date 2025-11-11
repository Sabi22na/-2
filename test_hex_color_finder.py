import unittest
from hex_color_finder import find_hex_colors_in_text

class TestHexColorFinder(unittest.TestCase):

    def test_valid_short_hex(self):
        self.assertEqual(find_hex_colors_in_text("#abc"), ["#abc"])

    def test_valid_long_hex(self):
        self.assertEqual(find_hex_colors_in_text("#a1b2c3"), ["#a1b2c3"])

    def test_mixed_case(self):
        self.assertEqual(find_hex_colors_in_text("#A1b2C3"), ["#A1b2C3"])

    def test_multiple_colors(self):
        text = "Цвета: #ff0 #123456 и #AbC"
        expected = ["#ff0", "#123456", "#AbC"]
        self.assertEqual(find_hex_colors_in_text(text), expected)

    def test_invalid_colors(self):
        text = "#ggg #12345 #1234567 # 123 #1234"
        self.assertEqual(find_hex_colors_in_text(text), [])

    def test_no_hashtag(self):
        self.assertEqual(find_hex_colors_in_text("abc123"), [])

    def test_boundary_protection(self):
        # #1234567 не должен совпасть как #123456 из-за \b
        self.assertEqual(find_hex_colors_in_text("#1234567"), [])

    def test_empty_input(self):
        self.assertEqual(find_hex_colors_in_text(""), [])

if __name__ == '__main__':
    unittest.main()