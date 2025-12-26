import hashlib

class ChangeDetector:
    def __init__(self, storage):
        self.storage = storage

    def check(self, name, current_content):
        old_content = self.storage.get_state(name)
        
        if old_content is None:
            # 第一次运行，保存状态但不触发通知
            self.storage.save_state(name, current_content)
            return False, None
        
        # 比较内容哈希或直接比较字符串
        if current_content != old_content:
            return True, old_content
        
        return False, old_content
