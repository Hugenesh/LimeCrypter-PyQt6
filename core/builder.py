import shlex
import subprocess
import sys
from pathlib import Path


def build_pyinstaller(script: str, output_dir: str, icon: str | None = None, extra_args: str = ""):
    script_path = Path(script).resolve()
    output_path = Path(output_dir).resolve()
    if not script_path.is_file() or script_path.suffix.lower() != ".py":
        raise ValueError("PyInstaller builds require an existing .py entry-point.")
    output_path.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--windowed", "--distpath", str(output_path), str(script_path)]
    if icon:
        icon_path = Path(icon).resolve()
        if not icon_path.is_file() or icon_path.suffix.lower() != ".ico":
            raise ValueError("The application icon must be an existing .ico file.")
        cmd.extend(["--icon", str(icon_path)])
    # Arguments are tokenized, never passed through a shell.
    if extra_args.strip():
        cmd.extend(shlex.split(extra_args, posix=(sys.platform != "win32")))
    return subprocess.run(cmd, capture_output=True, text=True, cwd=str(script_path.parent))
