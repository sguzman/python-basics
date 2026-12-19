# python-basics

A Python playground for small experiments, with a Nix development shell and
RSCode/VS Code workspace configuration.

## Open in RSCode

On the EndeavourOS/NVIDIA setup used by ruby-basics, run from the repository:

```sh
nix run .#rscode
```

The launcher runs `uv sync --locked` inside the Nix shell before opening the
editor. The first launch downloads Python dependencies and may build the
NVIDIA graphics wrapper. It uses a separate persistent profile under
`${XDG_STATE_HOME:-$HOME/.local/state}/python-basics/rscode` and shares
`~/.rscode/extensions`. Startup output is saved to `launcher.log` in that
profile.

For NVIDIA, the launcher reuses an existing installer in the Nix store when
available, records its SHA-256 hash, and keeps the installer and graphics
wrapper alive with Nix GC roots under the profile's `nvidia/` directory.
The initial hash is calculated from the existing or freshly downloaded installer.
The first launch for a new driver version may download the installer.
Old versions remain rooted until their entries are removed from that directory.

For Mesa, use `RSCODE_GPU_WRAPPER=mesa nix run .#rscode`. On NixOS or when
graphics are already configured, use `RSCODE_GPU_WRAPPER=none nix run .#rscode`.

Install the recommended extensions when prompted. The workspace recommends
Python, Python Debugger, ty, and Ruff. RSCode extension support depends
on its compatibility with each extension. If diagnostics do not appear, check
the ty and Extension Host channels in **View → Output**.

If BasedPyright is already installed, disable it for this workspace to avoid duplicate diagnostics.

## Editor workflow

- Open a file in `scripts/` and press **Ctrl+Shift+B** to run it.
- Press **F5** to debug the current Python file.
- Use **Run Task** for tests, linting, formatting, or type checking.
- Ruff formats Python on save. The Python interpreter is
  `.venv/bin/python` and is created by the launcher.

For regular VS Code, prepare the environment with
`nix develop --command uv sync --locked`, then open the folder in VS Code.
To inherit the Nix tools, start a new editor process from the shell with
`nix develop --command code .`. If VS Code already has a running process,
it may reuse that process and its existing environment.

## Terminal

```sh
nix develop
uv sync --locked
uv run --locked python scripts/01_collections.py
uv run --locked python scripts/02_ring_buffer.py
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format .
ty check
```

The shell supplies CPython 3.14, uv, and the ty CLI. The project lock
file pins Python dependencies. Without Nix, install Python 3.14 and uv, then
run `uv sync --locked`. For CLI type checking outside Nix, use
`uvx ty check`.

## Layout

- `scripts/` contains runnable experiments.
- `src/python_basics/` contains reusable examples.
- `tests/` contains pytest tests.
- `pyproject.toml` configures dependencies, Ruff, pytest, and ty.
- `flake.nix` and `flake.lock` define the Nix shell and RSCode launcher.
- `uv.lock` records the Python dependency versions.
