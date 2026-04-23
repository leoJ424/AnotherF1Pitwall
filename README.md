# AnotherF1Pitwall

A Monte Carlo race strategy simulator for Formula 1, inspired by the strategy tooling teams use on the pitwall.

[![CI](https://github.com/leoJ424/AnotherF1Pitwall/actions/workflows/ci.yml/badge.svg)](https://github.com/leoJ424/AnotherF1Pitwall/actions/workflows/ci.yml)

## Project status

**Phase 0 — Scaffolding and tooling** — in progress.

See the [Roadmap](#roadmap) below for what's planned.

## What it does (eventually)

Given a Formula 1 race — using real historical data from the official F1 feed via [FastF1](https://github.com/theOehrly/Fast-F1) — the simulator models tyre degradation, fuel burn, pit-stop losses, and competitive interactions (DRS, dirty air) across all 20 cars. It then runs thousands of Monte Carlo simulations per strategy to produce probability distributions over finishing positions, race times, and key events (safety cars, VSC periods, weather shifts, mechanical DNFs).

The goal is to answer questions like:

- If Verstappen had pitted on lap 25 instead of lap 18 at Monaco 2023, what's the probability he still wins?
- How much does a single safety car deployment shift the race leader's win probability?
- Given tomorrow's weather forecast, what's the optimal tyre-compound sequence for Silverstone?

## Stack

- **Python 3.13**, managed by [uv](https://github.com/astral-sh/uv)
- **FastF1** for historical race data
- **NumPy, pandas, SciPy** for numerics (Phase 1)
- **Streamlit** for the interactive UI (Phase 3)
- **pytest + hypothesis** for testing
- **ruff + mypy** for lint, format, and type checking
- **GitHub Actions** for CI

Phase 4 may add a **Rust** extension via PyO3 to accelerate the inner Monte Carlo loop.

## Roadmap

| Phase | What | Status |
| --- | --- | --- |
| 0 | Repo scaffolding, CI, dev tooling | in progress |
| 1 | Core single-car simulator + FastF1 ingestion | |
| 2 | Monte Carlo + 20-car field + stochastic events | |
| 3 | Interactive Streamlit UI ("what-if" explorer) | |
| 4 | Rust hot-loop rewrite via PyO3 (optional) | |

## Development

### Prerequisites

- [uv](https://github.com/astral-sh/uv). On macOS: `brew install uv`.

uv installs the required Python version automatically — nothing else to set up.

### Setup

```bash
git clone https://github.com/leoJ424/AnotherF1Pitwall.git
cd AnotherF1Pitwall
uv sync
```

### Running the checks

```bash
uv run pytest                 # tests
uv run ruff check             # lint
uv run ruff format --check    # formatting
uv run mypy src tests         # type check
```

To run lint/format/type checks automatically on every commit:

```bash
uv run pre-commit install
```

## License

MIT.
