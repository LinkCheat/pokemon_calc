import random

try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class DragonBreath(Moves):
    PARALYSIS_CHANCE = 0.3

    def __init__(self):
        """Create the Dragon-type special move Dragon Breath."""
        super().__init__(
            name="Dragon Breath",
            move_type=Type.DRAGON,
            category=MoveCategory.SPECIAL,
            power=60,
            accuracy=100,
            max_pp=20,
            contact=False,
        )

    def effect(self, user, target):
        """Try to paralyze the target with a 30% chance."""
        if random.random() < self.PARALYSIS_CHANCE:
            return self.inflict_paralysis(target)
        return {
            "name": self.name,
            "status": None,
            "applied": False,
            "reason": "chance_failed",
        }
