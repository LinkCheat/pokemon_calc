import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from enums.move_category import MoveCategory
from enums.type import Type
from field import Field
from moves import SteelWing
from pokemon import Pokemon


class SteelWingTests(unittest.TestCase):
    def setUp(self):
        self.battle_field = Field()
        self.attacker = Pokemon("Charizard")
        self.defender = Pokemon("Eevee")
        self.move = SteelWing()
        self.attacker.add_move(self.move)
        self.battle_field.add_pokemon(self.attacker, "player")
        self.battle_field.add_pokemon(self.defender, "opponent")

    def test_move_metadata(self):
        self.assertEqual(self.move.name, "Steel Wing")
        self.assertEqual(self.move.type, Type.STEEL)
        self.assertEqual(self.move.category, MoveCategory.PHYSICAL)
        self.assertEqual(self.move.power, 70)
        self.assertEqual(self.move.accuracy, 90)
        self.assertEqual(self.move.max_pp, 25)
        self.assertEqual(self.move.pp, 25)
        self.assertTrue(self.move.contact)

    def test_hit_has_ten_percent_chance_to_raise_user_defense(self):
        with (
            patch.object(self.battle_field, "attack_hits", return_value=True),
            patch.object(self.battle_field, "calculate_damage", return_value=10),
            patch(
                "moves.steel.physical.steel_wing.random.random",
                return_value=0.099999,
            ),
        ):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertEqual(result["damage"], 10)
        self.assertEqual(self.defender.current_hp, self.defender.max_hp - 10)
        self.assertEqual(self.attacker.stat_modifiers["defense"], 1)
        self.assertEqual(self.defender.stat_modifiers["defense"], 0)
        self.assertEqual(result["effect"]["stat"], "defense")
        self.assertEqual(result["effect"]["stages"], 1)
        self.assertTrue(result["effect"]["applied"])
        self.assertEqual(result["effect"]["recipient"], "user")
        self.assertEqual(self.move.pp, 24)

    def test_chance_failure_still_deals_damage_without_raising_defense(self):
        with (
            patch.object(self.battle_field, "attack_hits", return_value=True),
            patch.object(self.battle_field, "calculate_damage", return_value=10),
            patch("moves.steel.physical.steel_wing.random.random", return_value=0.1),
        ):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertEqual(result["damage"], 10)
        self.assertFalse(result["effect"]["applied"])
        self.assertEqual(result["effect"]["reason"], "chance_failed")
        self.assertEqual(self.attacker.stat_modifiers["defense"], 0)

    def test_defense_raise_respects_positive_six_limit(self):
        self.attacker.stat_modifiers["defense"] = 6

        with patch("moves.steel.physical.steel_wing.random.random", return_value=0.0):
            result = self.move.effect(self.attacker, self.defender)

        self.assertFalse(result["applied"])
        self.assertEqual(result["reason"], "stat_limit")
        self.assertEqual(self.attacker.stat_modifiers["defense"], 6)

    def test_miss_does_not_roll_for_defense_raise(self):
        with (
            patch.object(self.battle_field, "attack_hits", return_value=False),
            patch("moves.steel.physical.steel_wing.random.random") as roll,
        ):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertFalse(result["hit"])
        roll.assert_not_called()
        self.assertEqual(self.attacker.stat_modifiers["defense"], 0)
        self.assertEqual(self.move.pp, 24)


if __name__ == "__main__":
    unittest.main()
