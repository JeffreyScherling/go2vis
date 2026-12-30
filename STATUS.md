# Status
2026_12_25 14e649d

As of 2026-12-30.

## Done

- `go2vis` loads `go2_flat_base.urdf` (24 links, 12 actuated joints) and displays it. Checked with off-screen rendering.
- `go2_om.urdf` (with manipulator arm, 32 links, 17 actuated joints) also loads and renders when selected in the code.
- Automated tests cover path resolution, missing files and loading both working models.

## Open

- `pycollada` 0.9.3 triggers NumPy deprecation warnings (setting `shape`); a future NumPy version could break loading the meshes.

## Decisions

- `go2_flat_base.urdf` is the default model.
- The robot model is not kept in Git; users download it from MYBOTSHOP (since 2026-12-30). It was also removed from the history on that day, together with `tags`; all earlier commit hashes changed, so older clones must be cloned again.

## Known Limitations

- Without the downloaded `go2_description/`, the program stops with `URDF not found`.
- `go2_description.urdf` does not load: it refers to `go2_description/dae/`, which does not exist. The meshes are in `meshes/go2/`, and `base.dae` is called `trunk.dae` there.
- The model is static and single-coloured; joints cannot be moved.
- The model can only be changed in the source code.
