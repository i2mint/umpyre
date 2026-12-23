# About this build

This documentation was built on **2026-12-23 16:04 UTC** from commit 16f2b44 on branch master, for **umpyre 0.1.13** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.13) is behind the latest release on PyPI (0.1.14): `pip install umpyre` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 16f2b44cf7ce4aef3f6790b5712c4a302e1bd73b |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/umpyre         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/umpyre                                                                 |
| Run          | 51376204902                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 16f2b44cf7ce4aef3f6790b5712c4a302e1bd73b (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.28  |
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

Latest release: 0.1.14, newer than the documented version (0.1.13).

## Reproduce

```bash
git clone https://github.com/i2mint/umpyre && cd umpyre
git checkout 16f2b44cf7ce4aef3f6790b5712c4a302e1bd73b
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
