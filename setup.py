from pathlib import Path


def create_project_structure(base_dir: str = ".") -> None:
    root = Path(base_dir) / "Airfoil_ML_Research"

    directories = [
        root / "data" / "raw_airfoils",
        root / "data" / "generated_polars",
        root / "data" / "failed_runs",
        root / "data" / "processed_dataset",
        root / "scripts",
        root / "results" / "plots",
        root / "results" / "reports",
        root / "logs",
    ]

    files = [
        root / "scripts" / "inspect_airfoils.py",
        root / "scripts" / "run_xfoil.py",
        root / "scripts" / "batch_simulation.py",
        root / "scripts" / "combine_dataset.py",
        root / "README.md",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

    for file_path in files:
        file_path.touch(exist_ok=True)

    print(f"Created project structure at: {root.resolve()}")


if __name__ == "__main__":
    create_project_structure()