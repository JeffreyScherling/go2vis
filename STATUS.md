# Status
2026_12_25 b2ba97c

As of 2026-12-30.

## Done

- `go2vis` loads `go2_flat_base.urdf` (24 links, 12 actuated joints) and displays it. Checked with off-screen rendering.
- `go2_om.urdf` (with manipulator arm, 32 links, 17 actuated joints) also loads and renders when selected in the code.

## Open

- `go2_description/` and its ZIP are still in the Git history and thus on GitHub, although `package.xml` says "Proprietary" and the launch files forbid redistribution without permission from MYBOTSHOP. Removing them would require rewriting the history.
- Remove `tags` (52 MB, almost entirely entries from `.venv`) from Git and ignore it.
- Replace the deprecated `scene.dump(concatenate=True)` with `scene.to_geometry()`; trimesh has announced its removal.
- Remove the dependency `pathlib`, an outdated copy of a standard library module.
- `.git-update` is a tracked symlink to an absolute path that does not exist.
- There are no automated tests.

## Decisions

- `go2_flat_base.urdf` is the default model.
- The robot model is not kept in Git; users download it from MYBOTSHOP (since 2026-12-30).

## Known Limitations

- Without the downloaded `go2_description/`, the program stops with `URDF not found`.
- `go2_description.urdf` does not load: it refers to `go2_description/dae/`, which does not exist. The meshes are in `meshes/go2/`, and `base.dae` is called `trunk.dae` there.
- The model is static and single-coloured; joints cannot be moved.
- The model can only be changed in the source code.
