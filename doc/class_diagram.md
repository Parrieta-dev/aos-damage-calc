# Class diagram (draft, phase 1)

Proposal for `models.py` and `dice.py`. Mermaid renders on GitHub and in VS Code (Markdown Preview Mermaid Support extension).

## Data flow

```mermaid
flowchart LR
    json["clanrats.json"] --> loader["loader.load_unit(path)"]
    loader -->|"int or dice str"| parse["Dice.parse(value)"]
    loader --> unit["Unit object"]
    unit --> engine["expected.py / simulate.py<br/>(phase 2)"]
```

## Classes

```mermaid
classDiagram
    direction LR

    class Unit {
        name: str
        faction: str
        battle_profile: BattleProfile
        keywords: Keywords
        move: int
        control: int
        health: int
        save: int
        ward: int | None
        melee_weapons: list[Weapon]
        ranged_weapons: list[Weapon]
        abilities: list[Ability]
    }

    class BattleProfile {
        unit_size: int
        points: int
        base_size: tuple[int, int]
        can_be_reinforced: bool
    }

    class Keywords {
        unit: list[str]
        faction: list[str]
    }

    class Weapon {
        name: str
        attacks: Dice
        to_hit: int
        to_wound: int
        rend: int
        damage: Dice
        weapon_abilities: list[str]
        range: int | None
        is_ranged() bool
    }

    class Ability {
        name: str
        phase: str
        trigger_conditions: list[str]
        effects: str
    }

    class Dice {
        count: int
        sides: int
        modifier: int
        parse(value: int | str)$ Dice
        average() float
        roll(rng) int
    }

    Unit *-- BattleProfile
    Unit *-- Keywords
    Unit *-- "0..*" Weapon
    Unit *-- "0..*" Ability
    Weapon *-- "2" Dice : attacks, damage
```

`Dice` examples: `3` → `Dice(0, 0, 3)`, `"D3"` → `Dice(1, 3, 0)`, `"2D6"` → `Dice(2, 6, 0)`, `"D6+1"` → `Dice(1, 6, 1)`.

## Open decisions

- **Warscroll flattened into `Unit`?** The diagram has no `Warscroll` class: `unit.save` instead of `unit.warscroll.save`. The JSON stays nested; the loader flattens it.
- **`range: None` for melee**, or separate `MeleeWeapon` / `RangedWeapon` classes? One class is simpler for now.
- **Mutable or frozen dataclasses?** `frozen=True` stops the engine from changing loaded data by accident.
- **Phase 1 `Dice`** only needs `parse`; `average()` and `roll()` arrive in phase 2.
- **Not in phase 1:** `CombatContext` (phase 5), loadouts (phase 6).
