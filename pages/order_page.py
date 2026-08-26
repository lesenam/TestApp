from selenium.webdriver.common.by import By

from base.base_page import PageBase


class OrderPage(PageBase):
    """订单页面"""
    def __init__(self,driver):
        super().__init__(driver)
        # 点击购物图标
        self.cart_icon_loc = (By.XPATH,'//android.widget.TextView[@resource-id="com.netease.yanxuan:id/txt_mainpage_tab_title" and @text="购物车"]')
        # 点击结算按钮
        self.settlement_bth_loc = (By.XPATH,"//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/android.view.View[5]")
        # 写法二：局部属性值 --> //*[contains(@属性名,"局部属性值")]
        # self.settlement_btn_loc = (AppiumBy.XPATH,'//android.widget.TextView[contains(@text,"结算")]')
        # 点击提交按钮
        self.order_bth_loc = (By.ID,"com.netease.yanxuan:id/right")

    def order(self):
        """提交订单"""
        self.base_click(self.cart_icon_loc)
        self.base_click(self.settlement_bth_loc)
        self.base_click(self.order_bth_loc)