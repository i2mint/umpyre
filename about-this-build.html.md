# About this build

This documentation was built on **2026-12-23 15:55 UTC** from commit 7e6aaa0 on branch master, for **umpyre 0.1.12** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 7e6aaa0a336321aeb7bcf0f038ed1173951908ea |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/umpyre         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/umpyre                                                                 |
| Run          | 51374476019                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 7e6aaa0a336321aeb7bcf0f038ed1173951908ea (in the history of the built commit) |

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

Latest release: 0.1.12, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/umpyre && cd umpyre
git checkout 7e6aaa0a336321aeb7bcf0f038ed1173951908ea
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
