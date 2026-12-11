# Technical Environment

A concise reference for running this code. Exact versions are pinned in `uv.lock`.

## Platform

- Windows 11
- ffmpeg is required for saving animations as MP4

## Python

- CPython 3.13, managed with [uv](https://docs.astral.sh/uv/). The version is set in `.python-version`.
- Package layout: `src/physims/`, built with `uv_build`.

## Core dependencies (declared in `pyproject.toml`)

| Package | Role |
|---|---|
| numpy | arrays and linear algebra |
| scipy | reference solvers and special functions |
| matplotlib | figures and 2D animation |
| pillow | image output |

Development: pytest (tests), ruff (lint and format), ipykernel (notebooks).

## Commands

```sh
uv sync                    # build the environment from uv.lock
uv run pytest              # tests
uv run ruff check .        # lint
uv run ruff format .       # format
```
