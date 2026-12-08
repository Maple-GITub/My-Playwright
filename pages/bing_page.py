class Bingpage():
    def __init__(self,page):
        self.page = page
        self.url = "https://www.bing.com"
        self.search_input = self.page.locator("#sb_form_q")

    def navigate(self):
        self.page.goto(self.url)

    def search(self,keyword):
        self.search_input.fill(keyword)
        self.search_input.press("Enter")

