
import sys
import os


def pytest_configure(config):
    """Ensure the project root is on sys.path so tests can import the `titanic` package.

    This makes `from titanic import ...` work when running pytest from the repo
    without installing the package.
    """
    # compute project root relative to tests directory
    tests_dir = os.path.dirname(__file__)
    project_root = os.path.abspath(os.path.join(tests_dir, '..'))

    if project_root not in sys.path:
        # Insert at front so local package takes precedence over installed ones
        sys.path.insert(0, project_root)