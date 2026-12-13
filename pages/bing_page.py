from pages.base_page import BasePage

class Bingpage(BasePage):
    def __init__(self, page):
        super().__init__(page) # 继承父类的属性
        self.search_input = self.page.locator("#sb_form_q")

    def search(self, keyword):
        # 调用父类的 fill 方法
        self.fill("#sb_form_q", keyword)
        # 输入完后，敲击回车进行搜索
        self.search_input.press("Enter")