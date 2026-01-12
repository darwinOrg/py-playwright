"""
py-playwright - Python Playwright Extensions

A comprehensive wrapper around Playwright for browser automation.
"""

from chrome import (
    start_chrome,
    shutdown_chrome,
    find_chrome_path,
    is_port_open,
)
from ext_playwright import (
    BrowserTypeNames,
    ExtPlaywrightOption,
    get_free_port,
    connect_over_cdp,
)
from ext_browser_context import ExtBrowserContext, ExtPage
from ext_page import ExtPage
from ext_locator import ExtLocator

__version__ = "0.1.0"
__all__ = [
    # Chrome functions
    "start_chrome",
    "shutdown_chrome",
    "find_chrome_path",
    "is_port_open",
    # Playwright options
    "BrowserTypeNames",
    "ExtPlaywrightOption",
    "get_free_port",
    "connect_over_cdp",
    # Browser context
    "ExtBrowserContext",
    # Page
    "ExtPage",
    # Locator
    "ExtLocator",
]