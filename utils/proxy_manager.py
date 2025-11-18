import requests
from config.settings import config

class ProxyManager:
    """代理管理器"""
    
    def __init__(self):
        self.current_proxy = None
        self._init_proxy()
    
    def _init_proxy(self):
        """初始化代理"""
        if config.PROXY_ENABLED:
            self.current_proxy = {
                'http': config.PROXY_HTTP,
                'https': config.PROXY_HTTPS
            }
            print(f"🔌 代理已启用: {self.current_proxy}")
        else:
            self.current_proxy = None
            print("🔌 代理未启用")
    
    def get_proxies(self):
        """获取当前代理"""
        return self.current_proxy
    
    def rotate_proxy(self):
        """切换代理（如果需要多个代理轮换）"""
        # 这里可以扩展为多代理轮换逻辑
        print("🔄 切换代理...")
        return self.current_proxy
    
    def test_proxy(self):
        """测试代理连接"""
        if not self.current_proxy:
            return False
            
        try:
            response = requests.get(
                "https://httpbin.org/ip",
                proxies=self.current_proxy,
                timeout=10
            )
            if response.status_code == 200:
                print(f"✅ 代理测试成功: {response.json()}")
                return True
        except Exception as e:
            print(f"❌ 代理测试失败: {e}")
        
        return False

# 确保这里没有其他代码，特别是不要有同名的变量