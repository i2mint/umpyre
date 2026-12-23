# About this build

This documentation was built on **2026-12-23 18:30 UTC** from commit a05a3fa on branch master, for **umpyre 0.1.14** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.14) is behind the latest release on PyPI (0.1.15): `pip install umpyre` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a05a3fa3faba19c19a60a0ec86dc9d7380db95f9 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/umpyre         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/umpyre                                                                 |
| Run          | 51407065780                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | a05a3fa3faba19c19a60a0ec86dc9d7380db95f9 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #005c9b                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.15, newer than the documented version (0.1.14).

## Reproduce

```bash
git clone https://github.com/i2mint/umpyre && cd umpyre
git checkout a05a3fa3faba19c19a60a0ec86dc9d7380db95f9
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
