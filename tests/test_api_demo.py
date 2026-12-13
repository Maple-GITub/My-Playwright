import allure
import requests

@allure.feature("接口自动化测试")
class TestAPI:

    @allure.story("查询用户信息")
    @allure.title("测试获取ID为1的用户信息")
    def test_get_user_info(self):
        url = "http://jsonplaceholder.typicode.com/users/1"

        with allure.step("发送 GET 请求获取用户信息"):
            response = requests.get(url)

        with allure.step("验证 HTTP 状态码为 200"):
            assert response.status_code == 200

        with allure.step("验证返回的 JSON 数据内容"):
            user_data = response.json()
            print("\n状态码:", response.status_code)
            print("返回的数据:", user_data)
            assert user_data["id"] == 1
            assert user_data["username"] == "Bret"