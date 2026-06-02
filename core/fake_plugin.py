# core/fake_plugin.py


class head:
    """Fake cheating plugin that only warns the user."""
    
    def __init__(self):
        self.enabled = False
        print("[human detect] 被阻止")
    
    def enable(self):
        """Enable the fake plugin (no actual cheating)."""
        self.enabled = True
        print("[human detect] 功能模拟启动 - 实际无任何能力")
    
    def disable(self):
        """Disable the fake plugin."""
        self.enabled = False
    
    def get_target_position(self):
        """Return invalid coordinates always."""
        return None
