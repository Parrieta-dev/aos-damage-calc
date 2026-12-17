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
