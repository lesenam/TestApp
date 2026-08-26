from base import logger
from conftest import app_driver
from pages.search_page import SearchPage


class TestSearch:
    """测试搜索"""

    def test_search_success(self, app_driver):
        # 这里的形参app_driver在里面conftest记录了"noReset": True,
        # 已经记录了登录的缓存， 所以这里不需要再记录 已经在首页了
     try:
        # 前置: 进入搜索页面
        # 1.创建对象
        search_page = SearchPage(app_driver)
        # 2. 调用方法
        search_page.search("毛巾")
        # 3. 获取结果 -->文本
        result = search_page.base_get_text(search_page.result_loc)
        # 4. 记录日志
        logger.info(f"搜索结果:{result}")
        # 5. 断言(包含断言)
        assert "毛巾" in result
        # 6. 截图
        search_page.base_get_shot("search_success")
     except Exception as e:
        logger.error(f"搜索异常:{e}")
        raise  # 抛出异常 --> 控制台可以看到