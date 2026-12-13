from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://www.bing.com"

    def click(self, selector: str):
        print(f"点击元素: {selector}")
        self.page.locator(selector).click()

    def fill(self, selector: str, text: str):
        print(f"输入文本: {text}")
        self.page.locator(selector).fill(text)

    def navigate(self, path: str = ""):
        url = f"{self.base_url}{path}"
        print(f"导航到: {url}")
        self.page.goto(url, wait_until="networkidle")