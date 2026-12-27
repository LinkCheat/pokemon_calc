import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from enums.move_category import MoveCategory
from enums.type import Type
from field import Field
from moves import DragonTail
from pokemon import Pokemon


class DragonTailTests(unittest.TestCase):
    def setUp(self):
        self.battle_field = Field()
        self.attacker = Pokemon("Charizard")
        self.defender = Pokemon("Eevee")
        self.move = DragonTail()
        self.attacker.add_move(self.move)
        self.battle_field.add_pokemon(self.attacker, "player")
        self.battle_field.add_pokemon(self.defender, "opponent")

    def test_move_metadata(self):
        self.assertEqual(self.move.name, "Dragon Tail")
        self.assertEqual(self.move.type, Type.DRAGON)
        self.assertEqual(self.move.category, MoveCategory.PHYSICAL)
        self.assertEqual(self.move.power, 60)
        self.assertEqual(self.move.accuracy, 90)
        self.assertEqual(self.move.max_pp, 10)
        self.assertEqual(self.move.pp, 10)
        self.assertEqual(self.move.priority, -6)
        self.assertTrue(self.move.contact)

    def test_effect_is_none_before_damage(self):
        self.assertIsNone(self.move.effect(self.attacker, self.defender))

    def test_apply_effect_signals_forced_switch(self):
        effect = self.move.apply_effect(self.attacker, self.defender, 20)

        self.assertEqual(effect["name"], "Dragon Tail")
        self.assertTrue(effect["forces_switch"])

    def test_successful_hit_forces_target_switch(self):
        with (
            patch.object(self.battle_field, "attack_hits", return_value=True),
            patch.object(self.battle_field, "calculate_damage", return_value=15),
        ):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertEqual(result["damage"], 15)
        self.assertEqual(self.defender.current_hp, self.defender.max_hp - 15)
        self.assertTrue(result["effect"]["forces_switch"])
        self.assertEqual(self.move.pp, 9)

    def test_miss_does_not_force_switch(self):
        with patch.object(self.battle_field, "attack_hits", return_value=False):
            result = self.battle_field.resolve_move("player", self.move)

        self.assertFalse(result["hit"])
        self.assertEqual(result["damage"], 0)
        self.assertEqual(self.defender.current_hp, self.defender.max_hp)
        self.assertEqual(self.move.pp, 9)


if __name__ == "__main__":
    unittest.main()
