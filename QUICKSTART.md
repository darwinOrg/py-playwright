# 快速开始指南

## 安装

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 安装 Playwright 浏览器
playwright install --with-deps

# 3. 或使用脚本安装
bash scripts/shell/install.sh
```

## 基本使用

### 1. 简单的浏览器自动化

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")
    print(page.title())
    browser.close()
```

### 2. 使用扩展功能

```python
from ext_playwright import ExtPlaywrightOption, BrowserTypeNames
from ext_browser_context import ExtBrowserContext

# 创建选项
ext_pw_opt = ExtPlaywrightOption(
    headless=False,
    browser_type=BrowserTypeNames.Chrome
)

# 创建浏览器上下文
ext_bc = ExtBrowserContext.new_ext_browser_context(ext_pw_opt)

# 获取页面
ext_page = ext_bc.get_or_new_ext_page()

# 导航
ext_page.navigate_with_loaded_state("https://example.com")

# 使用扩展定位器
ext_locator = ext_page.ext_locator("h1")
print(f"H1: {ext_locator.must_inner_text()}")

# 关闭
ext_page.close_all()
```

### 3. Chrome 管理

```python
from chrome import start_chrome, shutdown_chrome

# 启动 Chrome
chrome_process, user_data_dir = start_chrome(9222)

# ... 使用 Chrome ...

# 关闭 Chrome
shutdown_chrome(chrome_process, "http://localhost:9222")
```

## 运行示例

```bash
# 基本使用示例
python examples/basic_usage.py

# 使用扩展类
python examples/using_ext_classes.py

# Chrome 管理
python examples/chrome_management.py
```

## 运行测试

```bash
# 使用 pytest
pytest test_chrome.py -v

# 或直接运行
python test_chrome.py
```

## 常见问题

### Q: 如何连接到已启动的 Chrome？

```python
from ext_playwright import ExtPlaywrightOption
from ext_browser_context import ExtBrowserContext

ext_pw_opt = ExtPlaywrightOption(
    remote_debugging_host="localhost",
    remote_debugging_port=9222
)

ext_bc = ExtBrowserContext.connect_debug_ext_browser_context(ext_pw_opt)
ext_page = ext_bc.get_or_new_ext_page()
```

### Q: 如何使用随机等待？

```python
ext_page.random_wait_short()   # 100-1000ms
ext_page.random_wait_middle()  # 3000-6000ms
ext_page.random_wait_long()    # 10000-20000ms
```

### Q: 如何等待元素可见？

```python
ext_page.wait_for_selector_state_visible("button#submit")
```

### Q: 如何获取所有匹配的元素？

```python
all_links = ext_page.ext_locator("a")
link_texts = all_links.must_all_inner_texts()
print(link_texts)
```

## 下一步

- 查看 [README.md](README.md) 了解完整文档
- 查看 [MIGRATION.md](MIGRATION.md) 了解从 Go 版本的迁移
- 查看 [examples/](examples/) 目录了解更多示例

## 支持

如有问题，请提交 Issue 或 Pull Request。