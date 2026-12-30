# Unitree Go2 visualisation
A visualisation with PyVista.

# Getting started
The robot model is not part of this repository. Before the first start, download
[go2_description.zip](https://www.docs.mybotshop.de/downloads/go2_description.zip) (24 MB, from the
[MYBOTSHOP Go2 documentation](https://www.docs.mybotshop.de/go2.html)) and unpack it in the project
directory:

```bash
wget https://www.docs.mybotshop.de/downloads/go2_description.zip
unzip go2_description.zip
```

The directory `go2_description/` must then be next to `pyproject.toml`.

# Usage
./run.bash
uv run go2vis

# Installation
```bash
uv add pathlib pycollada pyvista trimesh yourdfpy
```

# Show packages
```bash
uv tree --depth 1   

3dvis v0.1.0
├── pathlib v1.0.1
├── pycollada v0.9.3
├── pyvista v0.49.3
├── trimesh v5.2.6
└── yourdfpy v0.0.60
```

