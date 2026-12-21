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
            ("2",     Dice(0, 0, 2)),
            ("D6 + 1",Dice(1, 6, 1)),   # I've decided to allow spaces cause I think its easy someone puts them in cause its visually pleasing
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(Dice.parse(text), expected)

    def test_invalid_strings(self):
        cases = [
            "",
            "abc",
            "D",
            "2D",
            "D6+",
            "D0",
            "-2D6",
            "D6+1+1",
            "2D6D6",
            "D0+1",
            "-2D6+1",
            "0",
        ]
        for text in cases:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    Dice.parse(text)

    def test_invalid_types(self):
        cases = [
            2.5,
            None,
            [6],
            True,
        ]
        for value in cases:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    Dice.parse(value)

class TestDiceRolls(unittest.TestCase):
    ROLLS = 1000   # cuántas tiradas hacer en cada test

    def test_fixed_value_always_same(self):
        dice = Dice(0, 0, 3)
        for _ in range(self.ROLLS):
            self.assertEqual(dice.roll(), 3)

    def test_results_in_range(self):
        cases = [
            (Dice(1, 6, 0), 1, 6),    # D6
            (Dice(2, 6, 1), 3, 13),   # 2D6+1
            (Dice(1, 3, 2), 3, 5),    # D3+2
            (Dice(1, 3, -1), 0, 2),   # D3-1 (and we test negative modifiers as well)
            (Dice(1, 3, -3), 0, 0),   # In AoS you can't have negative rolls I believe, so they should default to 0
            ]
        for dice, minimum, maximum in cases:
            with self.subTest(dice=dice):
                for _ in range(self.ROLLS):
                    result = dice.roll()
                    self.assertGreaterEqual(result, minimum)
                    self.assertLessEqual(result, maximum)

    def test_all_faces_appear(self):
        dice = Dice(1, 6, 0)
        results = {dice.roll() for _ in range(self.ROLLS)}
        self.assertEqual(results, {1, 2, 3, 4, 5, 6})

    def test_all_faces_appear_same_amount(self):
        # Each face of a D4 should come up about 25% of the time.
        # With 5000 rolls, std dev = sqrt(5000 * 0.25 * 0.75) / 5000 ~= 0.0061
        # Limit at 4 stdv: 0.25 +- 0.0245 -> allowed range 22.5%-27.5%
        # Fails by bad luck ~1 in 2500 runs, catches a dice with 28% on one face.
        rolls = 5000
        dice = Dice(1, 4, 0)
        results = [dice.roll() for _ in range(rolls)]
        for face in [1, 2, 3, 4]:
            with self.subTest(face=face):
                share = results.count(face) / rolls
                self.assertGreaterEqual(share, 0.225)
                self.assertLessEqual(share, 0.275)