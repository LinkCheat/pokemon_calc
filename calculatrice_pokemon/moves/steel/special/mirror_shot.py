import random

try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class MirrorShot(Moves):
    ACCURACY_DROP_CHANCE = 0.3

    def __init__(self):
        """Create the Steel-type special move Mirror Shot."""
        super().__init__(
            name="Mirror Shot",
            move_type=Type.STEEL,
            category=MoveCategory.SPECIAL,
            power=65,
            accuracy=85,
            max_pp=10,
        )

    def effect(self, user, target):
        """Lower the target's Accuracy by one stage with 30% chance."""
        if target.current_hp <= 0:
            return {
                "name": self.name,
                "stat": "accuracy",
                "stages": 0,
                "applied": False,
                "reason": "target_fainted",
            }
        if random.random() >= self.ACCURACY_DROP_CHANCE:
            return {
                "name": self.name,
                "stat": "accuracy",
                "stages": 0,
                "applied": False,
                "reason": "chance_failed",
            }

        accuracy_stage = target.stat_modifiers["accuracy"]
        if accuracy_stage <= -6:
            return {
                "name": self.name,
                "stat": "accuracy",
                "stages": 0,
                "applied": False,
                "reason": "stat_limit",
            }

        target.stat_modifiers["accuracy"] = accuracy_stage - 1
        return {
            "name": self.name,
            "stat": "accuracy",
            "stages": -1,
            "applied": True,
        }
