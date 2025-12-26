from playwright.sync_api import sync_playwright
import logging

logger = logging.getLogger(__name__)

class BrowserManager:
    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=True)
        self.context = self.browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        )

    def get_content(self, url, selector):
        page = self.context.new_page()
        try:
            # 设置超时
            page.goto(url, wait_until="networkidle", timeout=30000)
            # 等待选择器出现
            page.wait_for_selector(selector, timeout=10000)
            # 获取元素文本内容
            element = page.query_selector(selector)
            if element:
                return element.inner_text().strip()
            return None
        except Exception as e:
            logger.error(f"获取网页内容失败 {url}: {str(e)}")
            return None
        finally:
            page.close()

    def close(self):
        self.browser.close()
        self.playwright.stop()
