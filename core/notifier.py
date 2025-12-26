import requests
import logging
import json

logger = logging.getLogger(__name__)

class WebhookNotifier:
    def send(self, webhook_url, name, url, new_content, old_content):
        payload = {
            "msg_type": "text",
            "content": {
                "text": f"🔔 网页变更提醒\n\n目标: {name}\n链接: {url}\n\n最新内容摘要:\n{new_content[:200]}..."
            },
            # 兼容 Discord/Slack 的格式
            "text": f"🔔 **网页变更提醒**\n\n**目标**: {name}\n**链接**: {url}\n\n**最新内容摘要**:\n```\n{new_content[:500]}\n```"
        }
        
        try:
            response = requests.post(
                webhook_url, 
                data=json.dumps(payload),
                headers={'Content-Type': 'application/json'},
                timeout=10
            )
            response.raise_for_status()
            logger.info(f"通知已发送: {name}")
        except Exception as e:
            logger.error(f"发送通知失败: {str(e)}")
