import pytest
import yaml
import allure  # 1. 导入 allure 库
from pages.bing_page import Bingpage

# 读取 YAML
with open("data/test_data.yaml", "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)
    keywords = data["bing_keywords"]


# 2. 在类/函数外面加上大分类和模块名
@allure.feature("必应搜索引擎测试")
class TestBingSearch:

    # 3. 加上用例标题，并且动态带入关键字
    @allure.story("核心搜索功能")
    @allure.title("搜索关键词: {keyword}")
    @pytest.mark.parametrize("keyword", keywords)
    @pytest.mark.smoke
    def test_bing_search(self, page, keyword):
        # 4. 把每一步骤分开，报告里会显示出一段段的步骤！
        with allure.step("打开必应首页"):
            bing = Bingpage(page)
            bing.navigate()

        with allure.step(f"输入关键词并进行搜索: {keyword}"):
            bing.search(keyword)
            page.wait_for_timeout(2000)

        with allure.step("验证搜索结果页面标题"):
            assert "Playwright" in page.title() or keyword in page.title() or "必应" in page.title()