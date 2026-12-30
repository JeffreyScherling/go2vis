# Commands

Run all commands in the project directory. There are no command line options.

## Start

| Command | Effect | Default |
|---|---|---|
| `uv run go2vis` | Opens the 3D view of the robot | Model `go2_flat_base.urdf` |
| `./run.bash` | Clears the terminal, then runs `uv run go2vis` | – |
| `PYVISTA_OFF_SCREEN=true uv run go2vis` | Loads and renders without a window, for a quick check | Window is shown |

## Tests

| Command | Effect | Default |
|---|---|---|
| `uv run pytest` | Runs all tests without opening a window | Model tests are skipped if `go2_description/` is missing |
| `uv run pytest -k real_model` | Runs only the tests whose name matches | All tests |

## Packages

| Command | Effect | Default |
|---|---|---|
| `uv sync` | Installs the locked dependencies into `.venv` | – |
| `uv tree --depth 1` | Shows the direct dependencies | All levels |
| `uv lock --check` | Checks that `uv.lock` matches `pyproject.toml` | – |
