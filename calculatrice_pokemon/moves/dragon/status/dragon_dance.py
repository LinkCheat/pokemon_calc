try:
    from enums.move_category import MoveCategory
    from enums.type import Type
    from moves.move import Moves
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.moves.move import Moves


class DragonDance(Moves):
    STAT_BOOSTS = (("attack", 1), ("speed", 1))

    def __init__(self):
        """Create the Dragon-type status move Dragon Dance."""
        super().__init__(
            name="Dragon Dance",
            move_type=Type.DRAGON,
            category=MoveCategory.STATUS,
            accuracy=101,
            max_pp=20,
        )

    def effect(self, user, target):
        """Raise the user's Attack and Speed by one stage each."""
        changes = []
        for stat, stages in self.STAT_BOOSTS:
            current_stage = user.stat_modifiers[stat]
            stages_applied = min(stages, 6 - current_stage)
            user.stat_modifiers[stat] = current_stage + stages_applied
            changes.append(
                {
                    "stat": stat,
                    "stages": stages_applied,
                    "applied": stages_applied > 0,
                    "recipient": "user",
                }
            )

        return {
            "name": self.name,
            "stat_changes": changes,
        }
