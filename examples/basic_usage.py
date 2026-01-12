"""
基本使用示例

演示如何使用 py-playwright 进行基本的浏览器自动化操作
"""

from playwright.sync_api import sync_playwright


def example_basic_usage():
    """基本使用示例"""
    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # 访问网页
        page.goto("https://example.com")

        # 获取页面标题
        print(f"页面标题: {page.title()}")

        # 获取页面内容
        print(f"页面 URL: {page.url}")

        # 关闭浏览器
        browser.close()


def example_with_locator():
    """使用定位器的示例"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://example.com")

        # 使用定位器查找元素
        h1 = page.locator("h1")
        print(f"H1 文本: {h1.inner_text()}")

        # 查找所有链接
        links = page.locator("a")
        print(f"链接数量: {links.count()}")

        browser.close()


def example_with_wait():
    """使用等待的示例"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://example.com")

        # 等待元素可见
        page.wait_for_selector("h1", state="visible")

        # 等待页面加载完成
        page.wait_for_load_state("load")

        browser.close()


if __name__ == "__main__":
    print("基本使用示例:")
    example_basic_usage()

    print("\n使用定位器的示例:")
    example_with_locator()

    print("\n使用等待的示例:")
    example_with_wait()