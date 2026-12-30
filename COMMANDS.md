# Commands

Run all commands in the project directory. There are no command line options and no test commands.

## Start

| Command | Effect | Default |
|---|---|---|
| `uv run go2vis` | Opens the 3D view of the robot | Model `go2_flat_base.urdf` |
| `./run.bash` | Clears the terminal, then runs `uv run go2vis` | – |
| `PYVISTA_OFF_SCREEN=true uv run go2vis` | Loads and renders without a window, for a quick check | Window is shown |

## Packages

| Command | Effect | Default |
|---|---|---|
| `uv sync` | Installs the locked dependencies into `.venv` | – |
| `uv tree --depth 1` | Shows the direct dependencies | All levels |
| `uv lock --check` | Checks that `uv.lock` matches `pyproject.toml` | – |
