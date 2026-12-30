---
paths:
  - "tests/**"
  - "src/**"
---

# Test Rules

- Never open a window: use the `project` fixture, which replaces `pv.Plotter` with `FakePlotter`. A new plotter method used in `main()` must be added there.
- The `project` fixture redirects `go2vis.__file__` to a temporary directory. Never write to the real `go2_description/`.
- Tests that need the downloaded model get the marker `@needs_model`, so that the others also run in a fresh clone.
- Test behaviour through `go2vis.main()`; its helper functions are local and cannot be imported.
