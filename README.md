# ExamSeat

<p align="center"><img src="assets/banner.svg" alt="ExamSeat animated banner" width="100%"></p>

**A CSV-driven classroom seating planner that places students in a grid and reports same-group neighbors.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Arranging a room manually is slow when students need to be separated by group or class. ExamSeat produces a reproducible seating plan from a roster.

## Features

- Imports a roster with name and optional group columns.
- Creates a row/column seating grid using a reproducible random seed.
- Prefers seats that do not place the same group directly side-by-side or front-to-back.
- Exports a printable CSV and reports any remaining adjacency conflicts.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py roster.csv --rows 5 --cols 6 --seed 42 --out seating.csv
```

## Example

```csv\nrow,column,name,group,conflicts\n1,1,Ada,Blue,0\n1,2,Sam,Red,0\n```

## Layout and tests

- `main.py` — application and CLI
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — CI test workflow

```bash
python3 -m unittest discover -s tests -v
```

## Notes

The planner is a heuristic. Review the exported plan for accessibility, supervision, accommodations and room-specific constraints before using it.

## Contributing

Include a small, non-sensitive fixture for parser changes and tests for new behavior.

## License

MIT. See [LICENSE](LICENSE).
