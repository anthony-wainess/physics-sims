# physics-sims

A place for computational physics simulations and visualizations of beautiful mathematics.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync                 # create .venv with all dependencies from uv.lock
uv run pytest           # run the test suite
uv run ruff check .     # lint
```

## Layout

```
src/physims/   package source
tests/         tests: analytic benchmarks, convergence, invariants
outputs/       generated data and animations (not versioned)
```
