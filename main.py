import time
import random
import yaml
import logging
from core.browser import BrowserManager
from core.detector import ChangeDetector
from core.notifier import WebhookNotifier
from core.storage import StateStorage

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def load_config():
    with open("config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
    config = load_config()
    global_cfg = config.get('global', {})
    targets = config.get('targets', [])

    storage = StateStorage()
    notifier = WebhookNotifier()
    browser_mgr = BrowserManager()

    logger.info(f"启动监控任务，共 {len(targets)} 个目标")

    try:
        while True:
            for target in targets:
                name = target['name']
                url = target['url']
                selector = target['selector']
                webhook_url = target['webhook_url']

                logger.info(f"正在检查: {name} ({url})")
                
                try:
                    content = browser_mgr.get_content(url, selector)
                    if content:
                        detector = ChangeDetector(storage)
                        is_changed, old_content = detector.check(name, content)
                        
                        if is_changed:
                            logger.info(f"检测到变更: {name}")
                            notifier.send(webhook_url, name, url, content, old_content)
                            storage.save_state(name, content)
                        else:
                            logger.info(f"未发现变更: {name}")
                    else:
                        logger.warning(f"未能获取内容: {name}")
                except Exception as e:
                    logger.error(f"检查 {name} 时出错: {str(e)}")

            # 随机抖动
            interval = global_cfg.get('check_interval', 60)
            jitter = global_cfg.get('random_jitter', 10)
            sleep_time = interval + random.uniform(-jitter, jitter)
            
            logger.info(f"等待 {sleep_time:.2f} 秒后进行下一次检查...")
            time.sleep(max(1, sleep_time))

    except KeyboardInterrupt:
        logger.info("监控程序已停止")
    finally:
        browser_mgr.close()

if __name__ == "__main__":
    main()
