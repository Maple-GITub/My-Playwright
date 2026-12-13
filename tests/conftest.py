"""
pytest 配置文件（conftest.py）
=============================
这是 pytest 的特殊文件，pytest 会自动发现并加载它。
它定义了：
1. 自定义命令行选项
2. Fixtures（测试夹具）- 为测试提供浏览器、页面等资源
3. Hooks（钩子函数）- 在测试生命周期的特定节点执行逻辑

面试考点汇总：
---------------
Q1: conftest.py 是什么？作用范围是什么？
A: conftest.py 是 pytest 的"本地配置 + 插件"文件。
   作用范围是级联的 → 当前目录及所有子目录下的测试都能用。
   如果多级目录都有 conftest.py，内层的会覆盖外层的同名 fixture。

Q2: fixture 是什么？和 setup/teardown 有什么区别？
A: fixture 是 pytest 的"依赖注入"机制，比 setup/teardown 更灵活：
   - 可以嵌套引用（一个 fixture 依赖另一个）
   - 有 scope 级别（function/class/module/session）
   - 可以用 yield 实现 teardown（yield 前的代码是 setup，后的是 teardown）
   - 可以参数化

Q3: yield 在 fixture 中是什么意思？
A: yield 把 fixture 拆成两部分：
   - yield 之前 = setup（测试前执行）
   - yield 之后 = teardown（测试后执行，无论测试通过还是失败都会执行）

Q4: pytest_runtest_makereport 这个 hook 是什么？
A: 它是 pytest 提供的一个钩子函数，在 **每个测试阶段结束时** 被调用。
   三个阶段：setup / call / teardown。
   我们利用它在 call 阶段检查测试是否失败，失败就自动截图。

Q5: 为什么不自己写 browser fixture，而是用 pytest-playwright 的？
A: pytest-playwright 插件已经提供了 browser、context、page 等 fixture，
   并且支持 --browser、--headless 等命令行参数。
   我们只需要 "Override"（覆盖）部分 fixture 来注入自定义配置，
   而不是重新发明轮子。
"""

import pytest
from playwright.sync_api import sync_playwright
from pages.bing_page import Bingpage

@pytest.fixture(scope="session")
def browser():
    """整个测试会话只启动一次浏览器，提升速度"""
    with sync_playwright() as p:
        # headless=False 表示开启有头模式，让你能看到浏览器
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    """每个测试用例打开一个干净的新页面，跑完自动关闭"""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(scope="function")
def bing_page(page):
    bing = Bingpage(page)
    return bing