# Unitree Go2 visualisation

def main() -> None:

    from pathlib import Path
    import pyvista as pv
    from yourdfpy import URDF


    # Project paths

    # Project main directory
    PROJECT_DIR = Path(__file__).resolve().parents[2]

    # Unitree Go2 description package
    GO2_DIR = PROJECT_DIR / "go2_description"

    # URDF file

    # go2_description/urdf/go2_description.urdf
    # not working
    #URDF_FILE = GO2_DIR / "urdf" / "go2_description.urdf"

    # go2_description/urdf/go2_om.urdf
    #URDF_FILE = GO2_DIR / "urdf" / "go2_om.urdf"

    # go2_description/urdf/go2_flat_base.urdf (default)
    URDF_FILE = GO2_DIR / "urdf" / "go2_flat_base.urdf"


    # Resolve ROS package mesh paths
    def resolve_mesh(fname: str) -> str:

        if fname.startswith("package://"):

            package_path = fname[len("package://"):]
            package_name, relative_path = package_path.split("/", 1)

            path = PROJECT_DIR / package_name / relative_path

        else:

            path = Path(fname)

            if not path.is_absolute():
                path = URDF_FILE.parent / path

        if not path.is_file():
            raise FileNotFoundError(f"Mesh not found: {path}")

        return str(path)

    # Check URDF
    if not URDF_FILE.is_file():
        raise FileNotFoundError(f"URDF not found: {URDF_FILE}")

    print(f"Loading URDF: {URDF_FILE}")


    # Load complete Unitree Go2
    robot = URDF.load(
            str(URDF_FILE),
            filename_handler=resolve_mesh
            )

    print("Go2 model loaded successfully!")


    # Create PyVista visualization
    scene = robot.scene

    mesh = pv.wrap(scene.dump(concatenate=True))


    # Display 3D model
    plotter = pv.Plotter()

    plotter.add_mesh(
            mesh,
            color="silver",
            show_edges=False
            )

    plotter.add_axes()
    plotter.show_grid()

    plotter.show()

