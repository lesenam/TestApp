from appium.webdriver.common.appiumby import By
from base.base_page import PageBase


class EnterHomePage(PageBase):
    """进入首页"""
    # 方法重写 super().方法名()
    def __init__(self, driver):
        super().__init__(driver)
        # 元素定位器
        self.agree_loc = (By.ID, "com.netease.yanxuan:id/btn_alert_positive")
        self.allow_loc = (By.ID, "com.android.permissioncontroller:id/permission_allow_button")
        self.skip_loc =  (By.XPATH,"//android.widget.TextView[@text='跳过']")


    def enter_home_page(self):
        def enter_home_page(self):
            """进入首页"""
            # 如果“同意”弹窗出现则点击
            if self.is_element_present(self.agree_loc):
                self.base_click(self.agree_loc)
            # 如果“允许”弹窗出现则点击
            if self.is_element_present(self.allow_loc):
                self.base_click(self.allow_loc)
            # 如果“跳过”弹窗出现则点击
            if self.is_element_present(self.skip_loc):
                self.base_click(self.skip_loc)
