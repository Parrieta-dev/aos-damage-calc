import unittest

from dice import Dice
from models import Unit, Weapon, Ability, Keywords, BattleProfile

def make_rusty_weapons():
    # Clanrats melee weapon, same values as data/skaven/units/clanrats.json
    return Weapon(
        name="Rusty Weapons",
        attacks=Dice.parse(2),
        to_hit=4,
        to_wound=5,
        damage=Dice.parse(1),
        rend=0,
        weapon_abilities=["crit_auto_wound"],
    )

def make_clanrats():
    return Unit(
        name="Clanrats",
        faction="Skaven",
        battle_profile=BattleProfile(
            unit_size=20,
            points=150,
            base_size=(25, 25),
            can_be_reinforced=True,
        ),
        keywords=Keywords(
            unit=["INFANTRY", "CHAMPION", "MUSICIAN (1/20)", "STANDARD BEARER (1/20)"],
            faction=["CHAOS", "SKAVEN", "VERMINUS"],
        ),
        move=6,
        control=1,
        health=1,
        save=5,
        melee_weapons=[make_rusty_weapons()],
        abilities=[
            Ability(
                name="Seething Swarm",
                phase="End Turn",
                trigger_conditions=["End of Any Turn"],
                effects="You can return D3 slain models to this unit.",
            )
        ],
    )


class TestBattleProfile(unittest.TestCase):
    def test_battleprofiledeclaration(self):
        # Clanrat Example
        profile = BattleProfile(unit_size=20, points=150, base_size=(25, 25), can_be_reinforced=True)
        self.assertEqual(profile.unit_size, 20)
        self.assertTrue(profile.can_be_reinforced)


class TestWeapon(unittest.TestCase):
    def test_clanrats_weapon(self):
        weapon = make_rusty_weapons()
        self.assertEqual(weapon.attacks, Dice(0, 0, 2))
        self.assertIsInstance(weapon.damage, Dice)

    def test_defaults(self):
        # Only the required fields: the optional ones take my chosen defaults
        weapon = Weapon(name="Claw", attacks=Dice.parse(1), to_hit=4, to_wound=4, damage=Dice.parse(1))
        self.assertEqual(weapon.rend, 0)
        self.assertEqual(weapon.weapon_abilities, [])
        self.assertIsNone(weapon.shoot_range)  # None means melee

    def test_default_abilities_not_shared(self):
        # Guards the field(default_factory=list) decision: with "= []" this would fail
        a = Weapon(name="A", attacks=Dice.parse(1), to_hit=4, to_wound=4, damage=Dice.parse(1))
        b = Weapon(name="B", attacks=Dice.parse(1), to_hit=4, to_wound=4, damage=Dice.parse(1))
        a.weapon_abilities.append("crit_mortal")
        self.assertEqual(b.weapon_abilities, [])

    def test_equality(self):
        # The loader tests will rely on this to compare objects
        self.assertEqual(make_rusty_weapons(), make_rusty_weapons())
        other = make_rusty_weapons()
        other.rend = 1
        self.assertNotEqual(make_rusty_weapons(), other)


class TestAbility(unittest.TestCase):
    def test_placeholder_ability(self):
        ability = Ability(name="Test", phase="Combat", trigger_conditions=[], effects="Nothing")
        self.assertEqual(ability.trigger_conditions, [])


class TestUnit(unittest.TestCase):
    def test_clanrats_unit(self):
        clanrats = make_clanrats()
        self.assertEqual(clanrats.name, "Clanrats")
        self.assertEqual(len(clanrats.melee_weapons), 1)
        self.assertIsInstance(clanrats.melee_weapons[0], Weapon)

    def test_defaults(self):
        clanrats = make_clanrats()
        self.assertEqual(clanrats.ranged_weapons, [])
        self.assertIsNone(clanrats.ward)

    def test_default_lists_not_shared(self):
        a = make_clanrats()
        b = make_clanrats()
        a.ranged_weapons.append(make_rusty_weapons())
        self.assertEqual(b.ranged_weapons, [])


if __name__ == "__main__":
    unittest.main()
