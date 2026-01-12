"""
Chrome 管理示例

演示如何使用 chrome.py 模块管理 Chrome 浏览器的启动和关闭
"""

import time
from chrome import start_chrome, shutdown_chrome, is_port_open, find_chrome_path


def example_start_and_shutdown_chrome():
    """启动和关闭 Chrome 的示例"""
    print("查找 Chrome 路径...")
    chrome_path = find_chrome_path()
    print(f"Chrome 路径: {chrome_path}")

    debug_port = 9222

    print(f"\n检查端口 {debug_port} 是否已开启...")
    if is_port_open("localhost", debug_port):
        print(f"端口 {debug_port} 已开启，无需启动新的 Chrome")
        return

    print(f"\n启动 Chrome（调试端口: {debug_port}）...")
    chrome_process, user_data_dir = start_chrome(debug_port)
    print(f"Chrome 用户数据目录: {user_data_dir}")

    if chrome_process:
        print(f"Chrome 进程 PID: {chrome_process.pid}")

        # 等待一段时间
        print("\n等待 5 秒...")
        time.sleep(5)

        # 关闭 Chrome
        print("\n关闭 Chrome...")
        shutdown_chrome(chrome_process, f"http://localhost:{debug_port}")
        print("Chrome 已关闭")
    else:
        print("Chrome 已在运行")


def example_connect_to_chrome_with_playwright():
    """使用 Playwright 连接到已启动的 Chrome"""
    from playwright.sync_api import sync_playwright

    debug_port = 9222

    # 启动 Chrome
    print("启动 Chrome...")
    chrome_process, _ = start_chrome(debug_port)

    # 等待 Chrome 启动
    time.sleep(2)

    # 使用 Playwright 连接
    print("使用 Playwright 连接到 Chrome...")
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(f"http://localhost:{debug_port}")

        # 获取默认上下文和页面
        contexts = browser.contexts
        if len(contexts) > 0:
            context = contexts[0]
            pages = context.pages
            if len(pages) > 0:
                page = pages[0]
            else:
                page = context.new_page()
        else:
            context = browser.new_context()
            page = context.new_page()

        # 导航到网页
        page.goto("https://example.com")
        print(f"页面标题: {page.title()}")

        # 关闭 Playwright 连接（但不关闭 Chrome）
        browser.close()

    # 关闭 Chrome
    print("\n关闭 Chrome...")
    shutdown_chrome(chrome_process, f"http://localhost:{debug_port}")
    print("Chrome 已关闭")


def example_custom_chrome_path():
    """使用自定义 Chrome 路径"""
    import os

    # 查找 Chrome
    chrome_path = find_chrome_path()
    print(f"自动找到的 Chrome 路径: {chrome_path}")

    # 或者手动指定
    custom_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if os.path.exists(custom_path):
        print(f"自定义 Chrome 路径存在: {custom_path}")


if __name__ == "__main__":
    print("=== Chrome 管理示例 ===\n")

    print("1. 启动和关闭 Chrome:")
    example_start_and_shutdown_chrome()

    print("\n" + "="*50 + "\n")

    print("2. 使用 Playwright 连接到 Chrome:")
    example_connect_to_chrome_with_playwright()

    print("\n" + "="*50 + "\n")

    print("3. 自定义 Chrome 路径:")
    example_custom_chrome_path()
