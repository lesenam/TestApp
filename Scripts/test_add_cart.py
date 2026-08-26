from base import logger
from pages.cart_page import CartPage


class TestCart:
    """购物车测试"""

    def test_add_cart(self,login_ok,search_ok):
        # 前置 : 搜索
        # 创建购物车对象
        catr_page = CartPage(search_ok)
        # 调用添加购物车的方法
        catr_page.enter_goods_detail()
        catr_page.add_cart()
        # 获取加入购物车的结果
        result = catr_page.base_get_toast(catr_page.result_loc)
        logger.info(f"添加购物车结果:{result}")
        # 断言
        assert "加入购物车成功" in result
        # 截图
        catr_page.base_get_shot("add_cart")
        # 返回首页
        catr_page.back_home()