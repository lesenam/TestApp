from selenium.webdriver.common.by import By
from base.base_page import PageBase


class CartPage(PageBase):
    """购物车页面"""

    def __init__(self, driver):
        super().__init__(driver)
        # 第一个商品图
        self.goods_img = (By.XPATH, "//(android.widget.TextView[@resource-id='com.netease.yanxuan:id/tv_goods_name'])[1]")
        # 位置权限
        self.location_bth = (By.ID, "com.netease.yanxuan:id/btn_alert_positive")
        self.allow_bth = (By.ID, "com.android.permissioncontroller:id/permission_allow_foreground_only_button")
        # 点击加入购物车按钮
        self.cart_add1 = (By.XPATH, '//android.widget.TextView[@resource-id="com.netease.yanxuan:id/button" and @text="加入购物车"]')
        self.cart_add2 = (By.ID, "com.netease.yanxuan:id/button")
        # 加入购物车提示结果
        self.result_loc = (By.XPATH, "//android.widget.Toast")
        # 返回首页 : 3次操作
        self.back_loc1 = (By.ID, "com.netease.yanxuan:id/nav_left_img")
        self.back_loc2 = (By.ID, "com.netease.yanxuan:id/search_bar_return")

    def enter_goods_detail(self):
        """进入商品详情页"""
        self.base_click(self.goods_img)
        # 位置权限
        # 位置权限
        if self.is_element_exist(self.location_bth):
            self.base_click(self.location_bth)
        if self.is_element_exist(self.allow_bth):
            self.base_click(self.allow_bth)
    def add_cart(self):
        """加入购物车"""
        self.base_click(self.cart_add1)
        self.base_click(self.cart_add2)

    def back_home(self):
        """返回首页"""
        self.base_click(self.back_loc1)
        self.base_click(self.back_loc2)
        self.base_click(self.back_loc2)