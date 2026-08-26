from conftest import app_driver
from pages.enter_home_page import EnterHomePage


class TestHomePage:
    """测试首页"""

    def test_enter_home(self, app_driver):
        """测试进入首页"""
        # 前置: 需要APP驱动
        # 1.创建对象  --> 随便定义一个变量 = 类名()
        home = EnterHomePage(app_driver)
        # 2.调用方法
        home.enter_home_page()
        # 后置: 关闭驱动
