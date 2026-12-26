import os

import pytest


@pytest.fixture(scope="session")
def site_url():
    """The practice site. Set SITE_URL to run against another copy."""
    return os.getenv("SITE_URL", "https://www.saucedemo.com/")


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Set BROWSER_PATH only if you want to use your own Chromium."""
    path = os.getenv("BROWSER_PATH")
    if path:
        return {**browser_type_launch_args, "executable_path": path}
    return browser_type_launch_args
