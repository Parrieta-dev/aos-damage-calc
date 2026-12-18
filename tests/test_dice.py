import unittest
from dice import Dice

'''
I'm going to slowly build a test script for my first class, the dice class
'''

class TestDiceDeclaration(unittest.TestCase):
    def test_int_modifier_declaration(self):
        test_int_dice = Dice.parse(3)
        attribute_list = [test_int_dice.count, test_int_dice.sides, test_int_dice.modifier]
        self.assertEqual(attribute_list, [0, 0, 3])

    def test_full_direct_declaration(self):
        test_dice = Dice(1,6,2)
        attribute_list = [test_dice.count, test_dice.sides, test_dice.modifier]
        self.assertEqual(attribute_list, [1, 6, 2])

    def test_valid_strings(self):
        cases = [
            ("D6",    Dice(1, 6, 0)),
            ("2D6",   Dice(2, 6, 0)),
            ("3D6+8", Dice(3, 6, 8)),
            ("D3-1",  Dice(1, 3, -1)),
            ("2",    Dice(0, 0, 2))
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(Dice.parse(text), expected)

    # def test_invalid_declaration(self):
