import random

try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class SteelWing(Moves):
    DEFENSE_BOOST_CHANCE = 0.1

    def __init__(self):
        """Create the Steel-type physical move Steel Wing."""
        super().__init__(
            name="Steel Wing",
            move_type=Type.STEEL,
            category=MoveCategory.PHYSICAL,
            power=70,
            accuracy=90,
            max_pp=25,
            contact=True,
        )

    def effect(self, user, target):
        """Raise the user's Defense by one stage with 10% chance."""
        if random.random() >= self.DEFENSE_BOOST_CHANCE:
            return {
                "name": self.name,
                "stat": "defense",
                "stages": 0,
                "applied": False,
                "reason": "chance_failed",
                "recipient": "user",
            }

        current_stage = user.stat_modifiers["defense"]
        if current_stage >= 6:
            return {
                "name": self.name,
                "stat": "defense",
                "stages": 0,
                "applied": False,
                "reason": "stat_limit",
                "recipient": "user",
            }

        user.stat_modifiers["defense"] = current_stage + 1
        return {
            "name": self.name,
            "stat": "defense",
            "stages": 1,
            "applied": True,
            "recipient": "user",
        }
