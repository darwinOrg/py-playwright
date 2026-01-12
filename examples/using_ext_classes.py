"""
使用扩展类的示例

演示如何使用 py-playwright 的扩展类进行更高级的操作
"""

from ext_playwright import ExtPlaywrightOption, BrowserTypeNames
from ext_browser_context import ExtBrowserContext


def example_debug_mode():
    """调试模式示例"""
    # 创建扩展选项
    ext_pw_opt = ExtPlaywrightOption(
        headless=False,
        browser_type=BrowserTypeNames.Chrome,
        remote_debugging_port=9222
    )

    # 创建调试模式的浏览器上下文
    ext_bc = ExtBrowserContext.new_debug_ext_browser_context(ext_pw_opt)

    # 获取或创建页面
    ext_page = ext_bc.get_or_new_ext_page()

    # 导航到网页
    ext_page.navigate_with_loaded_state("https://example.com")

    print(f"页面标题: {ext_page.title()}")

    # 关闭
    ext_page.close_all()


def example_connect_to_existing():
    """连接到已存在的 Chrome 实例"""
    # 首先需要启动带调试端口的 Chrome
    # 可以使用: chrome.py 中的 start_chrome() 函数

    ext_pw_opt = ExtPlaywrightOption(
        remote_debugging_host="localhost",
        remote_debugging_port=9222
    )

    # 连接到已存在的 Chrome
    ext_bc = ExtBrowserContext.connect_debug_ext_browser_context(ext_pw_opt)

    # 获取页面
    ext_page = ext_bc.get_or_new_ext_page()

    print(f"当前页面 URL: {ext_page.url}")

    # 关闭但不退出浏览器（因为浏览器是外部启动的）
    ext_bc.close()


def example_with_ext_locator():
    """使用扩展定位器的示例"""
    from ext_playwright import ExtPlaywrightOption, BrowserTypeNames
    from ext_browser_context import ExtBrowserContext

    ext_pw_opt = ExtPlaywrightOption(
        headless=False,
        browser_type=BrowserTypeNames.Chrome
    )

    ext_bc = ExtBrowserContext.new_ext_browser_context(ext_pw_opt)
    ext_page = ext_bc.get_or_new_ext_page()

    ext_page.navigate_with_loaded_state("https://example.com")

    # 使用扩展定位器
    ext_locator = ext_page.ext_locator("h1")
    print(f"H1 文本: {ext_locator.must_inner_text()}")

    # 检查元素是否存在
    if ext_locator.exists():
        print("H1 元素存在")

    # 获取所有链接的文本
    all_links = ext_page.ext_locator("a")
    link_texts = all_links.must_all_inner_texts()
    print(f"链接文本: {link_texts}")

    ext_page.close_all()


def example_with_random_wait():
    """使用随机等待的示例"""
    from ext_playwright import ExtPlaywrightOption, BrowserTypeNames
    from ext_browser_context import ExtBrowserContext

    ext_pw_opt = ExtPlaywrightOption(
        headless=False,
        browser_type=BrowserTypeNames.Chrome
    )

    ext_bc = ExtBrowserContext.new_ext_browser_context(ext_pw_opt)
    ext_page = ext_bc.get_or_new_ext_page()

    ext_page.navigate_with_loaded_state("https://example.com")

    # 随机等待
    ext_page.random_wait_short()
    print("短等待结束")

    ext_page.random_wait_middle()
    print("中等等待结束")

    ext_page.random_wait_long()
    print("长等待结束")

    ext_page.close_all()


if __name__ == "__main__":
    print("调试模式示例:")
    example_debug_mode()

    print("\n连接到已存在的 Chrome 实例:")
    example_connect_to_existing()

    print("\n使用扩展定位器的示例:")
    example_with_ext_locator()

    print("\n使用随机等待的示例:")
    example_with_random_wait()