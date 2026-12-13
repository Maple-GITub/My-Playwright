import pytest
import yaml
import allure

with open("data/test_data.yaml", "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)
    keywords = data["bing_keywords"]

@allure.feature("必应搜索引擎测试")
class TestBingSearch:

    @allure.story("核心搜索功能")
    @allure.title("搜索关键词: {keyword}")
    @pytest.mark.parametrize("keyword", keywords)
    @pytest.mark.smoke
    def test_bing_search(self, bing_page, keyword):
        with allure.step("打开必应首页"):
            # 调用的是继承自 BasePage 的 navigate 方法
            bing_page.navigate()

        with allure.step(f"输入关键词并进行搜索: {keyword}"):
            # 调用子类特有的 search 方法
            bing_page.search(keyword)
            bing_page.page.wait_for_timeout(2000)

        with allure.step("验证搜索结果页面标题"):
            assert "Playwright" in bing_page.page.title() or keyword in bing_page.page.title() or "必应" in bing_page.page.title()