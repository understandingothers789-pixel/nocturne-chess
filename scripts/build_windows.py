"""Developer-only Windows builds; release archives require trusted native signatures."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import zipfile

ROOT = Path(__file__).resolve().parents[1]
APPLICATIONS = {"HogwartsChessAnalysis": "HogwartsChessAnalysis.exe"}
NATIVE_SUFFIXES = frozenset((".exe", ".dll", ".pyd"))
LAUNCHER_SUFFIXES = frozenset(
    (".bat", ".cmd", ".ps1", ".vbs", ".vbe", ".wsf", ".wsh", ".hta", ".scr", ".com")
)


class BuildError(RuntimeError):
    pass


def run(arguments, **kwargs):
    return subprocess.run([str(arg) for arg in arguments], cwd=ROOT, check=True, shell=False, **kwargs)


def smoke_test(dist: Path):
    run([dist / "HogwartsChessAnalysis" / APPLICATIONS["HogwartsChessAnalysis"], "--smoke-test"], timeout=90)
    fixture = ROOT / "tests" / "fixtures" / "uci_simulator.py"
    if fixture.is_file():
        run(
            [
                dist / "HogwartsChessAnalysis" / APPLICATIONS["HogwartsChessAnalysis"],
                "--smoke-test",
                "--smoke-engine",
                (ROOT / ".venv-build" / "Scripts" / "python.exe")
                if (ROOT / ".venv-build" / "Scripts" / "python.exe").exists()
                else sys.executable,
                fixture,
            ],
            timeout=30,
        )


def build_only(skip_tests=False):
    if sys.version_info[:2] != (3, 12):
        raise BuildError("Run this developer build using Python 3.12 x64")
    run([sys.executable, "-m", "venv", ROOT / ".venv-build"])
    python = ROOT / ".venv-build" / "Scripts" / "python.exe"
    run([python, "-m", "pip", "install", "-r", "requirements-build.txt"])
    run([python, "-m", "pip", "install", "--no-deps", "--no-build-isolation", "-e", "."])
    if not skip_tests:
        run([python, "-m", "pip", "install", "-r", "requirements-dev.txt"])
        run([python, "-m", "ruff", "check", "src", "tests", "scripts"])
        run([python, "-m", "unittest", "discover", "-s", "tests", "-v"])
    run([python, "scripts/make_icon.py"])
    run([python, "-m", "PyInstaller", "--noconfirm", "--clean", "Nocturne.spec"])
    # Keep the large neural runtime out of the GUI executable and off its thread.
    run([python, "-m", "pip", "install", "torch==2.7.1", "--index-url", "https://download.pytorch.org/whl/cpu"])
    run([python, "-m", "pip", "install", "numpy==2.2.6"])
    run([python, "scripts/prepare_maia.py"])
    run([python, "scripts/check_maia_model.py", ROOT / "models/maia3-79m.pt"])
    run([python, "-m", "PyInstaller", "--noconfirm", "--clean", "Maia.spec"])
    shutil.move(str(ROOT / "dist/Maia"), str(ROOT / "dist/HogwartsChessAnalysis/Maia"))
    shutil.copy2(ROOT / "models/maia3-79m.pt", ROOT / "dist/HogwartsChessAnalysis/Maia/maia3-79m.pt")
    run([python, "scripts/check_maia_model.py", ROOT / "dist/HogwartsChessAnalysis/Maia/maia3-79m.pt",
         ROOT / "dist/HogwartsChessAnalysis/Maia/NocturneMaia.exe"])
    gpu_source = ROOT / "dist/HogwartsChessAnalysis/Maia/gpu-source/nocturne"
    gpu_source.mkdir(parents=True, exist_ok=True)
    (gpu_source / "__init__.py").write_text("", encoding="utf-8")
    shutil.copytree(ROOT / "src/nocturne/maia", gpu_source / "maia",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copy2(ROOT / "scripts/install_maia_gpu.py", ROOT / "dist/HogwartsChessAnalysis/Maia/install_maia_gpu.py")
    smoke_test(ROOT / "dist")
    run([python, "scripts/package_source.py"])
    print("Local validation build completed. A signed release archive requires --package-signed.")


def verify_release_files(dist: Path, signtool: str) -> list[Path]:
    """Use Windows SDK Authenticode verification, including certificate trust."""
    files = []
    for name, executable in APPLICATIONS.items():
        directory = dist / name
        if not (directory / executable).is_file():
            raise BuildError(f"Missing application executable: {name}")
        if directory.is_symlink():
            raise BuildError("Release directories must not be symbolic links")
        for path in sorted(directory.rglob("*")):
            if path.is_symlink():
                raise BuildError(f"Symbolic link in release: {path.name}")
            if not path.is_file():
                continue
            if path.suffix.lower() in LAUNCHER_SUFFIXES:
                raise BuildError(f"Windows script/launcher files are excluded from releases: {path.name}")
            files.append(path)
    for path in files:
        if path.suffix.lower() in NATIVE_SUFFIXES:
            try:
                # /pa selects Authenticode trust policy; /all checks every signature.
                # No certificate is imported and no Windows security setting changes.
                run(
                    [signtool, "verify", "/pa", "/all", "/v", "/tw", path],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=60,
                )
            except (OSError, subprocess.SubprocessError) as exc:
                raise BuildError(
                    f"Trusted Authenticode verification failed: {path.relative_to(dist)}"
                ) from exc
    return files


def package_signed(dist: Path, version: str, signtool: str) -> Path:
    files = verify_release_files(dist, signtool)
    smoke_test(dist)
    output = dist / f"HogwartsChessAnalysis-{version}-win64-signed.zip"
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=dist, suffix=".zip", delete=False) as stream:
            temporary = Path(stream.name)
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for path in files:
                archive.write(path, path.relative_to(dist).as_posix())
        temporary.replace(output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return output


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--build-only", action="store_true", help="Compile/test locally; do not create a release ZIP"
    )
    mode.add_argument(
        "--package-signed", action="store_true", help="Verify signed native files and package them"
    )
    parser.add_argument("--signtool", help="Installed Windows SDK signtool.exe path; otherwise use PATH")
    parser.add_argument(
        "--skip-tests", action="store_true", help="Developer builds only; smoke checks still run"
    )
    args = parser.parse_args(argv)
    if sys.platform != "win32":
        parser.error("Windows builds and Authenticode verification must run on Windows")
    try:
        if args.build_only:
            build_only(args.skip_tests)
        else:
            if args.skip_tests:
                parser.error("--skip-tests is only supported with --build-only")
            signtool = args.signtool or shutil.which("signtool.exe")
            if not signtool:
                raise BuildError(
                    "Install Windows SDK SignTool or provide --signtool; signing verification is required"
                )
            with (ROOT / "pyproject.toml").open("rb") as stream:
                version = tomllib.load(stream)["project"]["version"]
            output = package_signed(ROOT / "dist", version, signtool)
            print(f"Trusted signature and smoke checks passed: {output}")
    except (BuildError, OSError, subprocess.SubprocessError) as exc:
        print(f"Build stopped: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
