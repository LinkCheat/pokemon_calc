import random

try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class MetalClaw(Moves):
    ATTACK_BOOST_CHANCE = 0.1

    def __init__(self):
        """Create the Steel-type physical move Metal Claw."""
        super().__init__(
            name="Metal Claw",
            move_type=Type.STEEL,
            category=MoveCategory.PHYSICAL,
            power=50,
            accuracy=95,
            max_pp=35,
            contact=True,
        )

    def effect(self, user, target):
        """Raise the user's Attack by one stage with 10% chance."""
        if random.random() >= self.ATTACK_BOOST_CHANCE:
            return {
                "name": self.name,
                "stat": "attack",
                "stages": 0,
                "applied": False,
                "reason": "chance_failed",
                "recipient": "user",
            }

        current_stage = user.stat_modifiers["attack"]
        if current_stage >= 6:
            return {
                "name": self.name,
                "stat": "attack",
                "stages": 0,
                "applied": False,
                "reason": "stat_limit",
                "recipient": "user",
            }

        user.stat_modifiers["attack"] = current_stage + 1
        return {
            "name": self.name,
            "stat": "attack",
            "stages": 1,
            "applied": True,
            "recipient": "user",
        }
