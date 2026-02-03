# SbAnalyst

SbAnalyst is a clean, production-grade analytics interface built on top of
StatsBomb Open Data. 
Completely Open Source and inspired by Jake Jones Stastbomb repo.
(to contribute, reach out to Jake or send him pr links)

It provides:
- Player-centric analysis
- Team-centric analysis
- Derived metrics
- Transparent caching
- Clean, testable APIs

## Installation

```
pip install -r requirements.txt
```
## Original Repo
```
https://github.com/jakeinsport/StatsBomb-Data
```
## Details
SbAnalyst is managed using poetry and is not a published package yet
To run in command line (for now) use: ```poetry run python -m <path_to_script>```

For instance, typing ```poetry run python -m main``` runs the *main* script while ```poetry run python -m examples.games_played_team``` runs the *games_played_team* example script from the **examples** directory

# Project Structure

```
StatsBomb-Data/
│
├── README.md
├── pyproject.toml
├── .gitignore
├── main.py
├── code.py     # old files from original repo
├── LICENSE     # old files from original repo
│
├── sbanalyst/
│   ├── __init__.py
│   │
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── player.py          # PlayerStats (pure logic)
│   │   └── team.py            # TeamStats (pure logic)
│   │
│   ├── orchestrator/
│   │   ├── __init__.py
│   │   └── analyst.py         # SbAnalyst (user-facing API)
│   │
│   ├── infra/
│   │   ├── __init__.py
│   │   └── cache.py                # caching
│   │   └── exceptions.py       # exceptions
│   │   └── sb_client.py           # statsbomb client
│
├── examples/
│   ├── init.py
│   ├── games_played_team.py
│   ├── games_played_player.py
│   └── season_stats.py
│
├── tests/
│  ├── init.py
│  └── conftest.py
│  └── test_player.py
│  └── test_team.py
│  └── test_cache.py
```