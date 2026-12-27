try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class DragonClaw(Moves):
    def __init__(self):
        """Create the Dragon-type physical move Dragon Claw."""
        super().__init__(
            name="Dragon Claw",
            move_type=Type.DRAGON,
            category=MoveCategory.PHYSICAL,
            power=80,
            accuracy=100,
            max_pp=15,
            contact=True,
        )

    def effect(self, user, target):
        """Dragon Claw has no secondary effect."""
        return None
