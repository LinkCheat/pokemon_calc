from abc import ABC, abstractmethod
import random

try:
    from enums.ability import Ability
    from enums.type import Type
    from enums.move_category import MoveCategory
    from enums.status_condition import STATUS_CONDITION
    from enums.terrain import Terrain
except ModuleNotFoundError:
    from calculatrice_pokemon.enums.ability import Ability
    from calculatrice_pokemon.enums.type import Type
    from calculatrice_pokemon.enums.move_category import MoveCategory
    from calculatrice_pokemon.enums.status_condition import STATUS_CONDITION


class Moves(ABC):
    def __init__(
        self,
        name: str,
        move_type: Type,
        category: MoveCategory,
        power: int = 0,
        accuracy: int = 100,
        priority: int = 0,
        max_pp: int = 35,
        contact: bool = False,
        powder: bool = False,
        grass_type_immune: bool = False,
        electric_type_immune: bool = False,
        sound: bool = False,
        bullet: bool = False,
    ):
        """Initialize move metadata and set current PP to the maximum PP.

        Raises:
            ValueError: If ``max_pp`` is less than one.
        """
        if max_pp < 1:
            raise ValueError(
                "Les PP maximum d'une attaque doivent être supérieurs à zéro."
            )

        self.name = name
        self.type = move_type
        self.category = category
        self.power = power
        self.accuracy = accuracy
        self.priority = priority
        self.max_pp = max_pp
        self.pp = max_pp

        self.contact = contact
        self.powder = powder
        self.grass_type_immune = grass_type_immune
        self.electric_type_immune = electric_type_immune
        self.sound = sound
        self.bullet = bullet

    @abstractmethod
    def effect(self, user, target):
        """Apply this move's move-specific effect and return its result."""
        raise NotImplementedError

    def apply_effect(self, user, target, damage_dealt):
        """Apply this move's effect after damage has been dealt."""
        return self.effect(user, target)

    def apply_effect_with_field(self, user, target, damage_dealt, field):
        """Apply this move's effect with field context when required."""
        return self.apply_effect(user, target, damage_dealt)

    def apply_effect_on_failed_use(self, user, target):
        """Apply move effects that still occur when an attack fails to hit."""
        return None

    def targets_user_team(self):
        """Return whether this move applies its effect to the user's team."""
        return False

    def targets_user(self):
        """Return whether this move targets its own user rather than its foe."""
        return False

    def apply_team_effect(self, user, team):
        """Apply this move's effect to the user's team when supported."""
        raise NotImplementedError(
            f"{self.name} does not implement an effect on the user's team."
        )

    def applies_field_effect(self):
        """Return whether this move changes the battle field itself."""
        return False

    def apply_field_effect(self, user, field):
        """Apply this move's effect to the battle field when supported."""
        raise NotImplementedError(f"{self.name} does not implement a field effect.")

    def use(self, user, target):
        """Consume one PP and apply the move's effect to its target."""
        self.consume_pp()
        return self.effect(user, target)

    def consume_pp(self):
        """Spend one PP, raising ValueError if the move has no PP remaining."""
        if self.pp <= 0:
            raise ValueError(
                f"{self.name} n'a plus de PP et ne peut pas être utilisée."
            )

        self.pp -= 1

    def get_power(self, user, target, field=None):
        """Return this move's base power; subclasses can make it situational."""
        return self.power

    def get_accuracy(self, user, target, field=None):
        """Return this move's accuracy; subclasses can make it situational."""
        return self.accuracy

    def get_type(self, user, target=None, field=None):
        """Return this move's type; subclasses can make it situational."""
        return self.type

    def get_priority(self, user, target, field=None):
        """Return this move's priority; subclasses can make it situational."""
        return self.priority

    def get_critical_hit_stage_bonus(self, user, target, field=None):
        """Return this move's bonus to the critical-hit stage."""
        return 0

    def requires_charge(self, field):
        """Return whether this move needs a charging turn in the current field."""
        return False

    def requires_recharge_after_use(self):
        """Return whether this move requires a recovery turn after hitting."""
        return False

    def is_protection_move(self):
        """Return whether this move protects its user for the current turn."""
        return False

    def get_protection_success_chance(self, protection_streak):
        """Return the success chance for a consecutive protection attempt."""
        return 1 / (2**protection_streak)

    def apply_protection_contact_effect(self, attacker, protected_user, move):
        """Apply any effect this protection has against a direct attack."""
        return None

    def prevents_contact_recoil_on_protection(self):
        """Return whether this protection replaces contact recoil."""
        return False

    def is_counter_trap(self):
        """Return whether this move sets a counter trap at the start of the turn."""
        return False

    def can_use_while_asleep(self):
        """Return whether this move can be used while its user is asleep."""
        return False

    def fails_before_damage(self, user, target, field):
        """Return whether this move fails before attempting to deal damage."""
        return False

    def get_lock_turn_count(self, user, target):
        """Return the total consecutive turns this move locks its user."""
        return 1

    def confuses_user_after_lock(self):
        """Return whether completing this move's lock confuses its user."""
        return False

    def get_hit_count(self, user, target):
        """Return the number of strikes this use of the move makes."""
        return 1

    def calculate_damage(self, user, target, standard_damage):
        """Return the calculated damage unchanged unless a subclass overrides it."""
        return standard_damage

    def is_damaging_move(self):
        """Return whether this move can deal damage to its target."""
        return self.category in (MoveCategory.PHYSICAL, MoveCategory.SPECIAL)

    def uses_damage_formula(self):
        """Return whether this move's damage is derived from the standard formula."""
        return self.is_damaging_move()

    def inflict_sleep(self, target, field=None):
        """Put an unstatused target to sleep for one to three turns."""
        if field is None:
            field = getattr(target, "_battle_field", None)
        if (
            field is not None
            and field.terrain is Terrain.ELECTRIC
            and field._is_grounded(target)
        ):
            return {
                "name": self.name,
                "status": None,
                "applied": False,
                "reason": "electric_terrain",
            }
        if target.ability is Ability.INSOMNIA:
            return {
                "name": self.name,
                "status": None,
                "applied": False,
                "reason": "ability_immune",
                "ability": Ability.INSOMNIA,
            }
        if target.status_condition is not None:
            return {
                "name": self.name,
                "status": None,
                "applied": False,
                "reason": "already_statused",
            }

        sleep_turns = random.randint(1, 3)
        target.status_condition = STATUS_CONDITION.SLEEP
        target.sleep_turns_remaining = sleep_turns
        return {
            "name": self.name,
            "status": STATUS_CONDITION.SLEEP,
            "applied": True,
            "sleep_turns": sleep_turns,
        }

    def inflict_paralysis(self, target):
        """Paralyze an eligible target unless it already has a major status."""
        if target.status_condition is not None:
            return {
                "name": self.name,
                "status": None,
                "applied": False,
                "reason": "already_statused",
            }

        target.status_condition = STATUS_CONDITION.PARALYSIS
        return {
            "name": self.name,
            "status": STATUS_CONDITION.PARALYSIS,
            "applied": True,
        }

    def inflict_leech_seed(self, target):
        """Seed a living, unseeded target until it leaves the field."""
        if target.current_hp <= 0:
            return {
                "name": self.name,
                "condition": "leech_seed",
                "applied": False,
                "reason": "target_fainted",
            }
        if target.leech_seeded:
            return {
                "name": self.name,
                "condition": "leech_seed",
                "applied": False,
                "reason": "already_seeded",
            }

        target.leech_seeded = True
        return {
            "name": self.name,
            "condition": "leech_seed",
            "applied": True,
        }

    def __str__(self):
        """Format the move name and type for display."""
        return f"{self.name} ({self.type.value})"

    def __repr__(self):
        """Use the display representation when inspecting the move."""
        return self.__str__()
