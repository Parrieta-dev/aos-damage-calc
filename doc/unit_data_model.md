# Units
## Main fields

### "name" 
**str** - *required*

Stores the name of the unit that the app will use to showcase it and reference it. No two units may share a name.

### "faction" 
**str** - *required*

Indicated the faction a unit belongs to, I believe its always present in keywords as well but could be useful for first level filtering.

### "battle_profile" 
**object** - *required*

Characteristics of the unit outside the main combat stuff, more list building rules, such as unit size, point costs, or base sizes.
- "unit_size" - **int** - *required*: Refers to the number of miniatures of a full single unit
- "points" - **int** - *required*: The point cost of the unit
- "base_size" - **list[int, int]** - *required*: The x and y of the elipsis that forms the base in mm
- "can_be_reinforced" - **bool** - *required*: Many units can be reinforced, doubling the unit_size and point cost of the unit without counting as an additional unit in the regiment. It can be either true or false.

### "key_words"
**object** - *required*

- "unit" - **list[str]** - *required*: Generic unit keywords (e.g. INFANTRY, CHAMPION). Empty list if none.
- "faction" - **list[str]** - *required*: Grand alliance, faction and sub-faction keywords (e.g. CHAOS, SKAVEN, VERMINUS). Empty list if none.

Specific key words that apply to the unit and that may interact with other units abilities or weapon abilities, such as anti_infantry_rend_plus_1 increments the rend of a specific weapon profile when targetting units with the keyword INFANTRY.

Key_words are generally visualy divided in two rows, one with faction and subfaction information and another with generalized unit keywords that apply to units of all different factions. For example CHAMPION is a unit keyword applicable to many infantry units of all armies that gives attack_plus_1 to the unit as long as the champion miniature is still alive. VERMINUS refers to a SKAVEN sub-faction that only certain SKAVEN units such as the Clanrats belong to.

### "warscroll"
**object** - *required*

- "move" - **int** - *required*: The amount in inches each miniature can move in a single move action.
- "control" - **int** - *required*: The control score of each miniature, used to contest NON-FACTION terrain and objectives.
- "health" - **int** - *required*: The health characteristic of each miniature in the unit. Each time enough damage is allocated to bring one miniature to 0 it is eliminated.
- "save" - **int** - *required*: A representation of the armor and reflexes of a unit to avoid damage. Once an enemy unit has rolled their wound rolls, those that wound our unit are rolled again against our save. A unit with save 4 needs to roll a 4 or higher. It can be modified by all_out_defense, enemy weapon rend, and many other abilities.
- "ward" - **int | null** - *required*: Applies once damage has been allocated. One roll per damage point, functions similar to save. Many units dont have it.
- "weapons" - **object** - *required*: Contains the two lists of melee and ranged weapons
- "abilities" - **list[object]** - *required*: Unit abilities from the warscroll. Empty list if none. Stored only, not used until phase 5.

#### "weapons"
- "melee" - **list[object]** - *required*: Melee weapon profiles, used in the combat phase. Empty list if none.
- "ranged" - **list[object]** - *required*: Ranged weapon profiles, used in the shooting phase. Empty list if none.

Weapon profile fields:
- "name" - **str** - *required*: Weapon name as shown on the warscroll.
- "shoot_range" - **int** - *required (ranged only)*: Maximum range in inches. Omitted in melee profiles.
- "attacks" - **int | str** - *required*: Attacks per model. Int for fixed values, dice string for random ones (e.g. "D6", "2D6").
- "to_hit" - **int** - *required*: Minimum roll on a D6 to hit (4 means 4+).
- "to_wound" - **int** - *required*: Minimum roll on a D6 to wound (4 means 4+).
- "rend" - **int** - *required*: Amount the target's save is worsened. 0 if none.
- "damage" - **int | str** - *required*: Damage per unsaved attack. Int or dice string (e.g. "D3").
- "weapon_abilities" - **list[str]** - *required*: Ids of weapon abilities implemented in `abilities.py` (e.g. "crit_auto_wound"). Empty list if none. Unknown ids give a warning.

#### "abilities"
Ability fields:
- "name" - **str** - *required*: Ability name as shown on the warscroll.
- "phase" - **str** - *required*: Phase in which the ability is used (e.g. "Combat", "End Turn").
- "trigger_conditions" - **list[str]** - *required*: Conditions needed to use it (e.g. "End of Any Turn"). Empty list if none.
- "effects" - **str** - *required*: Rules text describing what the ability does.

Abilities can be extremely specific and weird to implement, and as such they will be added in a one by one basis, the overall structure is subject to change.
