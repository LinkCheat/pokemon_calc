try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class DragonTail(Moves):
    def __init__(self):
        """Create the Dragon-type physical move Dragon Tail."""
        super().__init__(
            name="Dragon Tail",
            move_type=Type.DRAGON,
            category=MoveCategory.PHYSICAL,
            power=60,
            accuracy=90,
            max_pp=10,
            priority=-6,
            contact=True,
        )

    def effect(self, user, target):
        """Dragon Tail has no effect before damage is calculated."""
        return None

    def apply_effect(self, user, target, damage_dealt):
        """Signal that the target is forced to switch out after taking damage."""
        return {
            "name": self.name,
            "forces_switch": True,
        }
