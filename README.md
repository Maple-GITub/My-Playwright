# 个人自动化测试实践项目（Pytest + Playwright + Requests + CAN）

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Pytest](https://img.shields.io/badge/Pytest-8.x-brightgreen.svg)
![Playwright](https://img.shields.io/badge/Playwright-1.40+-green.svg)
![Allure](https://img.shields.io/badge/Report-Allure-orange.svg)

## 📖 项目简介
本项目是一个基于 Python + Pytest + Playwright + Requests 的个人自动化测试练习项目，用于熟悉 UI 自动化、接口测试与 CAN 虚拟总线仿真的基本流程。
项目参照 POM 模式拆分页面类与测试脚本，使用 `conftest.py` 管理浏览器 Fixture，结合 PyYAML 与 `@pytest.mark.parametrize` 做参数化数据驱动，并集成 Allure 生成测试报告。代码已开源，便于回顾与继续补充练习。
框架采用经典的 **POM (Page Object Model)** 设计模式，将页面元素定位与测试业务逻辑分离。结合 YAML 实现数据驱动测试（DDT），并集成 Allure 生成可视化的测试报告，旨在提供一套高复用、易维护、可持续集成的自动化测试解决方案。

## 🛠️ 技术栈
*   **编程语言**: Python 3.x
*   **测试框架**: Pytest
*   **UI 自动化**: Playwright (自带自动等待机制，稳定性极高)
*   **接口自动化**: Requests
*   **车载通信**: python-can (虚拟总线仿真)
*   **数据驱动**: PyYAML
*   **测试报告**: Allure
*   **设计模式**: POM (Page Object Model)

## 📁 项目目录结构
```text
├── data/                   # 测试数据目录
│   └── test_data.yaml      # YAML 格式的测试数据（如搜索关键词）
├── pages/                  # POM 页面对象层
│   ├── __init__.py
│   ├── base_page.py        # 基础页类（封装click、fill、navigate等通用动作）
│   └── bing_page.py        # 具体业务页面类（继承BasePage，封装搜索业务逻辑）
├── tests/                  # 测试用例层
│   ├── __init__.py
│   ├── conftest.py         # Pytest 全局夹具配置（浏览器启动、页面初始化、失败截图）
│   ├── test_api_demo.py    # 接口自动化测试用例 (GET请求)
│   ├── test_api_post.py    # 接口自动化测试用例 (POST请求)
│   ├── test_bing_pom.py    # UI 自动化测试用例 (结合YAML数据驱动)
│   └── test_can_bus.py     # 车载CAN总线虚拟仿真测试用例
├── pytest.ini              # Pytest 全局配置文件
├── requirements.txt        # 项目依赖清单
└── README.md               # 项目说明文档
```

## 📸 测试报告展示
<img width="1280" height="800" alt="allure report" src="https://github.com/user-attachments/assets/e7843f3c-2d3e-4289-a0d3-1a7d811afbcf" />

## 🚀 快速开始

### 1. 环境准备
确保你已安装 Python 3.8+ 环境。

### 2. 安装依赖
```bash
pip install -r requirements.txt
