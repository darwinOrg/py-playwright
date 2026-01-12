import time
import pytest
from chrome import start_chrome, shutdown_chrome


def test_start_chrome():
    """测试启动 Chrome 浏览器"""
    debug_port = 9222
    chrome_cmd, _ = start_chrome(debug_port)
    time.sleep(2)
    shutdown_chrome(chrome_cmd, f"http://localhost:{debug_port}")


if __name__ == "__main__":
    test_start_chrome()