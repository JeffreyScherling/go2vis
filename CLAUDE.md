# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Static 3D viewer for the Unitree Go2 robot model. It does not connect to or control a robot.
Purpose and installation: `README.md`. All commands: `COMMANDS.md`.

## Current Status

@STATUS.md

Update `STATUS.md` in the same commit when something important changes.

## Architecture

All project code is `main()` in `src/go2vis/__init__.py`, exposed as the script `go2vis`:

1. `yourdfpy` parses the URDF selected by the constant `URDF_FILE`. There are no command line options.
2. `resolve_mesh()` is passed to yourdfpy as `filename_handler`. It maps `package://<package>/<path>`
   to `<project root>/<package>/<path>`, so no ROS installation is needed. yourdfpy calls it with the
   keyword `fname`, so the parameter must keep that name.
3. The trimesh scene is merged into a single mesh and shown by PyVista in one colour. The merge
   discards links, joints and materials: moving joints or colouring parts requires adding the
   links to the plotter separately instead.

The project root is derived from `__file__` (`parents[2]`) and `go2_description/` lies outside the
Python package. The program therefore only works from the source tree, not from a built wheel.

## Robot Model (`go2_description/`)

Third-party ROS 2 package by MYBOTSHOP. It is ignored by Git and must be downloaded first, see
"Getting started" in `README.md`. Do not add it to the repository again: its licence is proprietary.

- `xacro/robot.xacro` is the source of the model; `xacro/accessories.xacro` switches attachments
  through `GO2_*` environment variables. Neither is used by the viewer, which only reads the
  generated files in `urdf/`. Changes in `xacro/` have no effect until a URDF is regenerated with
  the ROS tool `xacro`.
- `launch/` and `config/` are only for ROS 2 / Gazebo.
- Which URDF files can be loaded: see "Known Limitations" in `STATUS.md`.
