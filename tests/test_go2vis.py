"""Tests for the viewer. No window is opened: the PyVista plotter is replaced."""

import shutil
from pathlib import Path

import pytest
import pyvista as pv
import yourdfpy

import go2vis

MODEL_DIR = Path(__file__).resolve().parents[1] / "go2_description"

needs_model = pytest.mark.skipif(
    not MODEL_DIR.is_dir(),
    reason="go2_description/ is not downloaded, see README.md",
)

TRIANGLE_STL = """solid t
facet normal 0 0 1
outer loop
vertex 0 0 0
vertex 1 0 0
vertex 0 2 0
endloop
endfacet
endsolid t
"""


class FakePlotter:
    """Records what main() would display."""

    def __init__(self):
        self.meshes = []
        self.shown = False
        FakePlotter.last = self

    def add_mesh(self, mesh, **kwargs):
        self.meshes.append(mesh)

    def add_axes(self):
        pass

    def show_grid(self):
        pass

    def show(self):
        self.shown = True


@pytest.fixture
def project(tmp_path, monkeypatch):
    """Empty project directory that main() uses instead of the real one."""
    FakePlotter.last = None
    monkeypatch.setattr(pv, "Plotter", FakePlotter)
    monkeypatch.setattr(go2vis, "__file__", str(tmp_path / "src/go2vis/__init__.py"))
    (tmp_path / "go2_description/urdf").mkdir(parents=True)
    return tmp_path


def write_urdf(project, mesh_name):
    (project / "go2_description/urdf/go2_flat_base.urdf").write_text(
        '<robot name="t"><link name="base"><visual><geometry>'
        f'<mesh filename="{mesh_name}"/>'
        "</geometry></visual></link></robot>"
    )


def shown_mesh():
    plotter = FakePlotter.last
    assert plotter is not None and plotter.shown
    assert len(plotter.meshes) == 1
    return plotter.meshes[0]


def test_missing_urdf_is_reported(project):
    with pytest.raises(FileNotFoundError, match="URDF not found"):
        go2vis.main()
    assert FakePlotter.last is None


@pytest.mark.parametrize(
    "mesh_name", ["package://go2_description/meshes/none.stl", "../meshes/none.stl"]
)
def test_missing_mesh_is_reported(project, mesh_name):
    write_urdf(project, mesh_name)
    with pytest.raises(FileNotFoundError, match="Mesh not found: .*none.stl"):
        go2vis.main()
    assert FakePlotter.last is None


@pytest.mark.parametrize("kind", ["package", "relative", "absolute"])
def test_mesh_path_is_resolved(project, kind):
    stl = project / "go2_description/meshes/t.stl"
    stl.parent.mkdir()
    stl.write_text(TRIANGLE_STL)
    write_urdf(
        project,
        {
            "package": "package://go2_description/meshes/t.stl",
            "relative": "../meshes/t.stl",
            "absolute": str(stl),
        }[kind],
    )
    go2vis.main()
    mesh = shown_mesh()
    assert mesh.n_cells == 1
    assert tuple(mesh.bounds) == pytest.approx((0, 1, 0, 2, 0, 0))


@needs_model
@pytest.mark.parametrize(
    ("urdf", "links", "joints"), [("go2_flat_base", 24, 12), ("go2_om", 32, 17)]
)
def test_real_model_loads(project, monkeypatch, urdf, links, joints):
    # main() always opens go2_flat_base.urdf, so the tested file gets that name.
    shutil.copy(
        MODEL_DIR / f"urdf/{urdf}.urdf",
        project / "go2_description/urdf/go2_flat_base.urdf",
    )
    (project / "go2_description/meshes").symlink_to(MODEL_DIR / "meshes")

    robots = []
    load = yourdfpy.URDF.load

    def recording_load(*args, **kwargs):
        robots.append(load(*args, **kwargs))
        return robots[-1]

    monkeypatch.setattr(yourdfpy.URDF, "load", recording_load)
    go2vis.main()

    assert len(robots[0].link_map) == links
    assert len(robots[0].actuated_joint_names) == joints
    assert shown_mesh().n_cells > 100_000
