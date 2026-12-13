import requests
import allure
import pytest

@allure.feature("接口自动化:数据交互")
class TestPostAPI:

    @allure.story("发布帖子")
    @allure.title("模拟用户发布新帖子")
    def test_create_post(self):
        url = "https://jsonplaceholder.typicode.com/posts"

        payload = {
            "title": "自动化测试学习",
            "body": "正在学习POST请求",
            "userId": 999
        }

        with allure.step("向服务器发送POST请求，创建帖子"):

            response = requests.post(url, json=payload)

        with allure.step("验证状态码为201（代表创建成功）"):

            assert response.status_code == 201

        with allure.step("验证服务器返回的数据与我们发送的一致"):

            res_data = response.json()
            print('\n服务器返回的数据',res_data)

            assert res_data["title"] == "自动化测试学习"
            assert res_data["userId"] == 999
            assert "id" in res_data