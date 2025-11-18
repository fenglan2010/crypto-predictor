import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """配置类"""
    
    # 币安API配置
    BINANCE_API_KEY = os.getenv('BINANCE_API_KEY', '')
    BINANCE_API_SECRET = os.getenv('BINANCE_API_SECRET', '')
    
    # 代理配置
    PROXY_ENABLED = os.getenv('PROXY_ENABLED', 'False').lower() == 'true'
    PROXY_HTTP = os.getenv('PROXY_HTTP', 'http://127.0.0.1:7890')
    PROXY_HTTPS = os.getenv('PROXY_HTTPS', 'http://127.0.0.1:7890')
    
    # 数据配置
    SYMBOLS = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'SOLUSDT', 'XRPUSDT', 'HYPEUSDT']
    INTERVALS = ['15m', '30m', '1h']
    DATA_LIMIT = int(os.getenv('DATA_LIMIT', '500'))
    
    # 交易参数
    STOP_LOSS_PCT = float(os.getenv('STOP_LOSS_PCT', '0.02'))
    TAKE_PROFIT_PCT = float(os.getenv('TAKE_PROFIT_PCT', '0.04'))
    
    # 请求配置
    TIMEOUT = int(os.getenv('TIMEOUT', '15'))
    MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
    
    @property
    def proxies(self):
        """获取代理配置"""
        if self.PROXY_ENABLED:
            return {
                'http': self.PROXY_HTTP,
                'https': self.PROXY_HTTPS
            }
        return None

# 全局配置实例
config = Config()