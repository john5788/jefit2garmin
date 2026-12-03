# PyInstaller recipe for the single-file jefit2garmin binary.
#
# From the project folder, in a venv with the pinned versions and the project installed:
#
#   python3 -m venv .venv-build
#   .venv-build/bin/pip install -r packaging/requirements.txt
#   .venv-build/bin/pip install --no-deps .
#   .venv-build/bin/pyinstaller packaging/jefit2garmin.spec
#
# The binary is written to dist/jefit2garmin (build/ holds intermediate files; both are ignored
# by git). It runs only on the OS and CPU type it was built on; see .github/workflows/release.yml.

import os

from PyInstaller.utils.hooks import collect_data_files, copy_metadata

a = Analysis(
    [os.path.join(SPECPATH, "launcher.py")],
    # builtin_exercise_map.toml, and the package metadata that --version reads
    datas=collect_data_files("jefit2garmin") + copy_metadata("jefit2garmin"),
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    name="jefit2garmin",
    console=True,
    upx=False,  # compressing the libraries saves little and trips some virus scanners
)
