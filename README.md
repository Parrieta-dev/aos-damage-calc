# aos-damage-calc

A damage calculator for **Warhammer Age of Sigmar** (4th edition), built as my first personal project for the [Boot.dev](https://www.boot.dev) curriculum.

Given an attacking unit and a defending unit, it answers questions like:
- What is the **average damage** this unit deals?
- What is the **probability distribution** of that damage?
- How many **models** do I kill on average, and how likely is it to wipe the whole unit?
- How likely is it that my Rat Ogor dies in return?

## Status
🚧 Planning phase. See [PLAN.md](PLAN.md) for scope and roadmap and [TIMELOG.md](TIMELOG.md) for hours spent. (Personal files, they are on my gitignore)

## Features (planned)
- Unit profiles (warscrolls) stored as JSON files, one file per unit, grouped by faction
- Expected damage (exact math) and damage distributions (Monte Carlo simulation)
- Casualties: expected models slain and probability of slaying X models
- Combat context: shooting vs combat phase, charge, All-out Attack / All-out Defence, reinforced units
- Generic modifiers (attacks, hit, wound, rend, damage, save, ward) plus coded abilities (crits, charge bonuses...)
- Desktop window (tkinter) with charts (matplotlib)

## Project structure
```
aos-damage-calc/
├── README.md
├── PLAN.md
├── TIMELOG.md
├── data/                 # game data, one folder per faction
│   ├── templates/        # templates for the jsons that can be used as reference to create new units
│   ├── generic/          # theoretical units and core rules
│   │   ├── units/
│   │   └── modifiers/
│   └── skaven/
│       ├── units/
│       ├── modifiers/
│       └── spells/
├── docs/                 # for documents explaining data structures or rules or similar
├── src/                  # source code
└── tests/                # unit tests
```

## Requirements

- Python 3.10+
- `matplotlib` (charts)
- `tkinter` (window). On WSL/Ubuntu: `sudo apt install python3-tk`

## Usage

### Set - Up

#### 1. Clone the repository
```bash
git clone https://github.com/Parrieta-dev/aos-damage-calc.git
cd aos-damage-calc
```

#### 2. Install system packages (Ubuntu / WSL)
```bash
sudo apt update
sudo apt install python3-venv python3-tk
```

#### 3. Create the virtual environment and install dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Activate the environment (`source .venv/bin/activate`) every time you open a new terminal.

### Normal Use

#### 1. Run the app
```bash
./main.sh
```

#### 2. Run the tests
```bash
./test.sh

## Disclaimer
This is an unofficial fan project for personal use. It is not affiliated with or endorsed by Games Workshop. Warhammer Age of Sigmar and all related names are trademarks of Games Workshop Ltd. Unit data is entered manually as numeric profiles only; no rules text is reproduced.
