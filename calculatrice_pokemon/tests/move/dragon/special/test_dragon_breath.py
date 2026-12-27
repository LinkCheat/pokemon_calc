import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from enums.move_category import MoveCategory
from enums.status_condition import STATUS_CONDITION
from enums.type import Type
from field import Field
from moves import DragonBreath
from pokemon import Pokemon


class DragonBreathTests(unittest.TestCase):
    def setUp(self):
        self.battle_field = Field()
        self.attacker = Pokemon("Charizard")
        self.defender = Pokemon("Eevee")
        self.move = DragonBreath()
        self.attacker.add_move(self.move)
        self.battle_field.add_pokemon(self.attacker, "player")
        self.battle_field.add_pokemon(self.defender, "opponent")

    def test_move_metadata(self):
        self.assertEqual(self.move.name, "Dragon Breath")
        self.assertEqual(self.move.type, Type.DRAGON)
        self.assertEqual(self.move.category, MoveCategory.SPECIAL)
        self.assertEqual(self.move.power, 60)
        self.assertEqual(self.move.accuracy, 100)
        self.assertEqual(self.move.max_pp, 20)
        self.assertEqual(self.move.pp, 20)
        self.assertFalse(self.move.contact)

    def test_successful_roll_paralyzes_target(self):
        with patch(
            "moves.dragon.special.dragon_breath.random.random",
            return_value=0.05,
        ) as roll:
            result = self.move.effect(self.attacker, self.defender)

        self.assertTrue(result["applied"])
        self.assertIs(result["status"], STATUS_CONDITION.PARALYSIS)
        self.assertIs(self.defender.status_condition, STATUS_CONDITION.PARALYSIS)
        roll.assert_called_once()

    def test_failed_roll_does_not_paralyze_target(self):
        with patch(
            "moves.dragon.special.dragon_breath.random.random",
            return_value=0.5,
        ) as roll:
            result = self.move.effect(self.attacker, self.defender)

        self.assertFalse(result["applied"])
        self.assertIsNone(result["status"])
        self.assertEqual(result["reason"], "chance_failed")
        self.assertIsNone(self.defender.status_condition)
        roll.assert_called_once()

    def test_already_statused_target_is_not_paralyzed(self):
        self.defender.status_condition = STATUS_CONDITION.POISON

        with patch(
            "moves.dragon.special.dragon_breath.random.random",
            return_value=0.05,
        ):
            result = self.move.effect(self.attacker, self.defender)

        self.assertFalse(result["applied"])
        self.assertEqual(result["reason"], "already_statused")
        self.assertIs(self.defender.status_condition, STATUS_CONDITION.POISON)

    def test_successful_hit_consumes_one_pp(self):
        with (
            patch.object(self.battle_field, "attack_hits", return_value=True),
            patch.object(self.battle_field, "calculate_damage", return_value=10),
            patch(
                "moves.dragon.special.dragon_breath.random.random",
                return_value=0.5,
            ),
        ):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertEqual(result["damage"], 10)
        self.assertEqual(self.move.pp, 19)


if __name__ == "__main__":
    unittest.main()
