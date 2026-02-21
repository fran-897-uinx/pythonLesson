from pathlib import Path
import platform
import sys

PROJECT_NAME = "SystemAutoController"

STRUCTURE = {
    "config": ["settings.json"],
    "core": [
        "executor.py",
        "monitor.py",
        "process.py",
        "scheduler.py",
        "updater.py",
        "__init__.py",
    ],
    "utils": [
        "os_detect.py",
        "logger.py",
        "paths.py",
        "__init__.py",
    ],
    "logs": ["system.log"],
}

ROOT_FILES = ["controller.py", "requirements.txt", "README.md"]


def get_desktop_path():
    home = Path.home()
    desktop = home / "Desktop"
    return desktop if desktop.exists() else home


def create_project():
    base_dir = get_desktop_path()
    project_dir = base_dir / PROJECT_NAME

    project_dir.mkdir(exist_ok=True)
    print(f"[+] Project root: {project_dir}")

    for folder, files in STRUCTURE.items():
        folder_path = project_dir / folder
        folder_path.mkdir(exist_ok=True)

        for file in files:
            file_path = folder_path / file
            file_path.touch(exist_ok=True)

    for file in ROOT_FILES:
        (project_dir / file).touch(exist_ok=True)

    print("[✓] SystemAutoController scaffold created successfully")


def main():
    if len(sys.argv) == 1:
        create_project()


if __name__ == "__main__":
    main()
