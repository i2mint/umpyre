# About this build

This documentation was built on **2026-12-28 10:31 UTC** from commit b4b8770 on branch master, for **umpyre 0.1.16** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.16) is behind the latest release on PyPI (0.1.17): `pip install umpyre` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | b4b877081469622defe83936363feb18dac74553 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/umpyre         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/umpyre                                                                 |
| Run          | 52276231245                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | b4b877081469622defe83936363feb18dac74553 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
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

Latest release: 0.1.17, newer than the documented version (0.1.16).

## Reproduce

```bash
git clone https://github.com/i2mint/umpyre && cd umpyre
git checkout b4b877081469622defe83936363feb18dac74553
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
