from dataclasses import dataclass, field

from dice import Dice

@dataclass
class BattleProfile:
    unit_size: int
    points: int
    base_size: tuple[int, int]
    can_be_reinforced: bool

@dataclass
class Keywords:
    unit: list[str]
    faction: list[str]

@dataclass
class Weapon:
    name: str
    attacks: Dice
    to_hit: int
    to_wound: int
    damage: Dice
    rend: int = 0
    weapon_abilities: list[str] = field(default_factory=list)
    shoot_range: int | None = None

@dataclass
class Ability:
    '''
    Ability is meant to be a place holder, since this is a very complex and case by case issue.
    '''
    name: str
    phase: str
    trigger_conditions: list[str]
    effects: str

@dataclass
class Unit:
    name: str
    faction: str
    battle_profile: BattleProfile
    keywords: Keywords
    move: int
    control: int
    health: int
    save: int
    melee_weapons: list[Weapon]
    ranged_weapons: list[Weapon] = field(default_factory=list)
    abilities: list[Ability] = field(default_factory=list)
    ward: int | None = None