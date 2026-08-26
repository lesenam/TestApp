from base import logger
from pages.enter_home_page import EnterHomePage
from pages.login_page import LoginPage
import pytest
from utils.tools import read_json


class TestLogin:

    # 数据驱动
    args_names = "username,password,expected_result,img"
    @pytest.mark.parametrize(args_names,read_json("login_data.json"))

    def test_login_success(self, first_app_driver,username,password,expected_result,img):
        """测试登录"""
        try:
            # 前置: 进入首页
            EnterHomePage(first_app_driver).enter_home_page()
            # 1.创建对象
            login_page = LoginPage(first_app_driver)
            # 2.调用方法
            login_page.enter_login()
            login_page.input_account(username, password)
            # 记录日志
            # 判断
            if img == "login_success":
                result = login_page.base_get_text(login_page.success_result_loc)
            else:
                result = login_page.base_get_toast(login_page.fail_result_loc)
            logger.info(f"登录结果: {result}")
            # 3. 断言
            assert expected_result in result
            # 4. 截图
            login_page.base_get_shot(img)
        except Exception as e:
            logger.error(e)
            raise 

