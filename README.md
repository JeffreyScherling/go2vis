# Unitree Go2 visualisation
A visualisation with PyVista.

## ⚠️ WARNING AND DISCLAIMER

> **This software is still under development.** Automated tests only cover loading the model, not
> the display in the window. The program only displays a 3D model and does not control a robot.
>
> **Use at your own risk.** The software is provided "as is", without warranty of any kind. To
> the extent permitted by applicable law, the author is not liable for any damage arising from
> its use, including damage to devices, other property, data or persons.
>
> See also sections 15 and 16 of the [LICENSE](LICENSE).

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
uv add pycollada pyvista trimesh yourdfpy
```

# Show packages
```bash
uv tree --depth 1   

3dvis v0.1.0
├── pycollada v0.9.3
├── pyvista v0.49.3
├── trimesh v5.2.6
└── yourdfpy v0.0.60
```

