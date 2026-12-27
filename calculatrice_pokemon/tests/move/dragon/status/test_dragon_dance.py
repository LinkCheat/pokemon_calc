import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from enums.move_category import MoveCategory
from enums.type import Type
from field import Field
from moves import DragonDance
from pokemon import Pokemon


class DragonDanceTests(unittest.TestCase):
    def setUp(self):
        self.battle_field = Field()
        self.user = Pokemon("Charizard")
        self.opponent = Pokemon("Eevee")
        self.move = DragonDance()
        self.user.add_move(self.move)
        self.battle_field.add_pokemon(self.user, "player")
        self.battle_field.add_pokemon(self.opponent, "opponent")

    def test_move_metadata(self):
        self.assertEqual(self.move.name, "Dragon Dance")
        self.assertEqual(self.move.type, Type.DRAGON)
        self.assertEqual(self.move.category, MoveCategory.STATUS)
        self.assertEqual(self.move.power, 0)
        self.assertEqual(self.move.accuracy, 101)
        self.assertEqual(self.move.max_pp, 20)
        self.assertEqual(self.move.pp, 20)
        self.assertFalse(self.move.contact)

    def test_raises_attack_and_speed_one_stage_each(self):
        result = self.battle_field.resolve_move("player", self.move)

        self.assertTrue(result["hit"])
        self.assertEqual(self.user.stat_modifiers["attack"], 1)
        self.assertEqual(self.user.stat_modifiers["speed"], 1)
        self.assertEqual(
            [change["stat"] for change in result["effect"]["stat_changes"]],
            ["attack", "speed"],
        )
        self.assertEqual(
            [change["stages"] for change in result["effect"]["stat_changes"]],
            [1, 1],
        )
        self.assertTrue(
            all(change["applied"] for change in result["effect"]["stat_changes"])
        )
        self.assertTrue(
            all(
                change["recipient"] == "user"
                for change in result["effect"]["stat_changes"]
            )
        )
        self.assertEqual(self.opponent.stat_modifiers["attack"], 0)
        self.assertEqual(self.opponent.stat_modifiers["speed"], 0)
        self.assertEqual(self.move.pp, 19)

    def test_stat_increases_are_capped_independently(self):
        self.user.stat_modifiers["attack"] = 5

        result = self.battle_field.resolve_move("player", self.move)

        self.assertEqual(self.user.stat_modifiers["attack"], 6)
        self.assertEqual(self.user.stat_modifiers["speed"], 1)
        self.assertEqual(
            [change["stages"] for change in result["effect"]["stat_changes"]],
            [1, 1],
        )
        self.assertTrue(
            all(change["applied"] for change in result["effect"]["stat_changes"])
        )

    def test_both_stats_at_max_are_not_raised(self):
        self.user.stat_modifiers["attack"] = 6
        self.user.stat_modifiers["speed"] = 6

        result = self.battle_field.resolve_move("player", self.move)

        self.assertEqual(self.user.stat_modifiers["attack"], 6)
        self.assertEqual(self.user.stat_modifiers["speed"], 6)
        self.assertEqual(
            [change["stages"] for change in result["effect"]["stat_changes"]],
            [0, 0],
        )
        self.assertEqual(
            [change["applied"] for change in result["effect"]["stat_changes"]],
            [False, False],
        )

    def test_miss_does_not_raise_stats(self):
        with patch.object(self.battle_field, "attack_hits", return_value=False):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertFalse(result["hit"])
        self.assertEqual(self.user.stat_modifiers["attack"], 0)
        self.assertEqual(self.user.stat_modifiers["speed"], 0)
        self.assertEqual(self.move.pp, 19)


if __name__ == "__main__":
    unittest.main()
