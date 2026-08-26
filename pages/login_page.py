from selenium.webdriver.common.by import By
from base.base_page import PageBase


class LoginPage(PageBase):
    """登录页面"""
    def __init__(self, driver):
        super().__init__(driver)
        # 元素定位器
        # 个人按钮
        self.mian_loc = (By.XPATH, "//android.widget.TextView[@text='个人']")
        # 更多按钮
        self.more_loc = (By.XPATH, "(//android.widget.ImageView[@resource-id='com.netease.yanxuan:id/img_icon'])[2]")
        # 其他按钮
        self.other_loc = (By.ID,"com.netease.yanxuan:id/newOtherLoginTypes")
        # 勾选协议
        self.agree_loc = (By.ID,"com.netease.yanxuan:id/check_box")
        # 邮箱按钮
        self.email_loc = (By.XPATH, "(//android.widget.ImageView[@resource-id='com.netease.yanxuan:id/img_icon'])[4]")
        # 账号
        self.account_loc = (By.ID, "com.netease.yanxuan:id/account_edit")
        # 密码
        self.password_loc = (By.ID, "com.netease.yanxuan:id/password_edit")
        # 登录按钮
        self.login_loc = (By.ID, "com.netease.yanxuan:id/btn_login_content")
        # 关闭广告
        self.close_ad_loc = (By.CLASS_NAME, "android.widget.ImageView")
        # 成功结果元素定位
        self.success_result_loc = (By.ID, "com.netease.yanxuan:id/user_name")
        # 失败结果元素定位
        self.fail_result_loc = (By.XPATH, "//android.widget.Toast")

    # 点击按钮
    def enter_login(self):
        """进入登录页面"""
        self.base_click(self.mian_loc)
        self.base_click(self.more_loc)
        self.base_click(self.other_loc)
        self.base_click(self.agree_loc)
        self.base_click(self.email_loc)
    # 登录
    def input_account(self,username,password):
        """邮箱登录
        输入账号
        """
        self.base_input_text(self.account_loc,username)
        """输入密码"""
        self.base_input_text(self.password_loc,password)
        self.base_click(self.login_loc)

    # 关闭广告
    def close_ad(self):
        self.base_click(self.close_ad_loc)
