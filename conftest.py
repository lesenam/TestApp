# 导包
import time
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from config import *   # 导入 BASE_DIR, APPIUM_SERVER, DEVICE_CONFIG, APP_CONFIG, FIRST_APP_CONFIG
from pages.enter_home_page import EnterHomePage
from pages.login_page import LoginPage
from pages.search_page import SearchPage


@pytest.fixture(scope="function")
def first_app_driver():
    """
    无缓存的前后置
    创建首次启动 App 驱动（使用 FIRST_APP_CONFIG，无 noReset）
    【冷启动-清除缓存】用于首次安装/引导页/授权弹窗测试
    特点：没有 noReset 参数（默认 False），APP 如同第一次打开，必定出现引导页
    """
    # 前置：创建APP驱动
    # 配置移动端设备
    des_caps = {**DEVICE_CONFIG, **FIRST_APP_CONFIG}   # 合并设备配置和首次启动配置
    # 初始化设备配置信息
    option = UiAutomator2Options().load_capabilities(des_caps)
    # 创建app驱动对象
    driver = webdriver.Remote(APPIUM_SERVER, options=option)
    # 返回值
    yield driver
    # 后置：与 app_driver 相同
    time.sleep(3)
    # 关闭app
    # 注意：这里用 FIRST_APP_CONFIG 包名，因为 FIRST_APP_CONFIG 有 noReset=False
    try:
        driver.terminate_app(FIRST_APP_CONFIG['appPackage'])
    except Exception:
        pass
    # 关闭驱动
    try:
        driver.quit()
    except Exception:
        pass

@pytest.fixture
def app_driver():
    """
    有缓存的前后置
    【热启动-保留登录状态】用于常规功能测试（如购物车、个人中心）
    特点：配置了 noReset=True，APP 数据不重置，直接进入主界面
    创建常规 App 驱动（使用 APP_CONFIG，保留登录状态）
    """
    # 前置：创建APP驱动
    # 配置移动端设备信息（合并设备配置和应用配置）
    des_caps = {**DEVICE_CONFIG, **APP_CONFIG}   # 注意：正确写法是双星号解包
    # 初始化设备配置信息
    option = UiAutomator2Options().load_capabilities(des_caps)
    # 创建app驱动对象
    driver = webdriver.Remote(APPIUM_SERVER, options=option)
    # 返回app驱动对象（供测试用例使用）
    yield driver
    # 后置：退出APP驱动
    time.sleep(3)   # 暂停3秒，确保操作完成
    try:
        driver.terminate_app(APP_CONFIG['appPackage'])  # 关闭APP
    except Exception:
        pass
    try:
        driver.quit()   # 关闭驱动会话
    except Exception:
        pass


@pytest.fixture(scope="function")
def login_ok(first_app_driver):
    """登录成功前置"""
    # 进入首页
    EnterHomePage(first_app_driver).enter_home_page()
    # 1.创建对象
    login_page = LoginPage(first_app_driver)
    # 2.调用方法
    login_page.enter_login()
    login_page.input_account("dingcaoliang@163.com","Li@251549")
    # login_page.close_ad()
    # 3.退出app
    time.sleep(2)


@pytest.fixture
def search_ok(app_driver):
    """搜索成功前置"""
    SearchPage(app_driver).search("毛巾")
    return app_driver   #这里返回了app_driver 在test_add_cart 里面的CartPage() 括号就不用传app_driver