try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class IronDefense(Moves):
    DEFENSE_RAISE_STAGES = 2

    def __init__(self):
        """Create the Steel-type status move Iron Defense."""
        super().__init__(
            name="Iron Defense",
            move_type=Type.STEEL,
            category=MoveCategory.STATUS,
            accuracy=101,
            max_pp=15,
        )

    def targets_user(self):
        """Return that Iron Defense only affects its own user."""
        return True

    def effect(self, user, target):
        """Raise the user's Defense by up to two stages, capped at +6."""
        defense_stage = user.stat_modifiers["defense"]
        stages_to_raise = min(
            self.DEFENSE_RAISE_STAGES,
            6 - defense_stage,
        )
        if stages_to_raise <= 0:
            return {
                "name": self.name,
                "stat": "defense",
                "stages": 0,
                "applied": False,
                "recipient": "user",
            }

        user.stat_modifiers["defense"] = defense_stage + stages_to_raise
        return {
            "name": self.name,
            "stat": "defense",
            "stages": stages_to_raise,
            "applied": True,
            "recipient": "user",
        }
