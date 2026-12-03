"""Entry point for the single-file binary (see jefit2garmin.spec).

PyInstaller runs its entry script as a plain script, not as part of the package, so it can't use
src/jefit2garmin/__main__.py, whose imports are relative to the package.
"""
import sys

from jefit2garmin.cli import main

sys.exit(main())
