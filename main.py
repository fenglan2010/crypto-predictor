from data.binance_client import BinanceClient
from indicators.technical_analysis import TechnicalAnalysis
from models.prediction import TrendPredictor
from utils.helpers import TradingSuggestions, format_report
from config.settings import config
import time

class CryptoAnalysisEngine:
    """加密货币分析引擎"""
    
    def __init__(self):
        self.binance_client = BinanceClient()
        self.technical_analysis = TechnicalAnalysis()
        self.trend_predictor = TrendPredictor()
        
    def analyze_symbol(self, symbol, interval):
        """分析单个币种和时间框架"""
        print(f"📊 分析 {symbol} {interval}...")
        
        # 获取数据
        df = self.binance_client.get_klines(symbol, interval, config.DATA_LIMIT)
        if df is None or len(df) < 100:
            print(f"  ❌ {symbol} {interval} 数据不足")
            return None
        
        # 计算技术指标
        df = self.technical_analysis.calculate_all_indicators(df)
        if df is None:
            return None
        
        # 趋势分析
        trend_signals = self._analyze_trend_signals(df)
        
        # 趋势预测
        trend_prediction, confidence = self.trend_predictor.predict_trend(df)
        
        # 生成交易建议
        suggestions = TradingSuggestions.generate_suggestions(df, trend_prediction, confidence)
        
        return {
            'trend_signals': trend_signals,
            'prediction': trend_prediction,
            'confidence': confidence,
            'suggestions': suggestions
        }
    
    def _analyze_trend_signals(self, df):
        """分析趋势信号"""
        trend_signals = {}
        
        # 主要趋势
        current_price = df['close'].iloc[-1]
        sma_20 = df['sma_20'].iloc[-1]
        sma_50 = df['sma_50'].iloc[-1]
        
        if current_price > sma_20 > sma_50:
            trend_signals['primary_trend'] = '上涨'
        elif current_price < sma_20 < sma_50:
            trend_signals['primary_trend'] = '下跌'
        else:
            trend_signals['primary_trend'] = '震荡'
        
        # MACD信号
        macd_current = df['macd'].iloc[-1]
        macd_signal = df['macd_signal'].iloc[-1]
        
        if macd_current > macd_signal:
            trend_signals['macd_signal'] = '看涨'
        else:
            trend_signals['macd_signal'] = '看跌'
        
        # RSI信号
        rsi = df['rsi'].iloc[-1]
        if rsi > 70:
            trend_signals['rsi_signal'] = '超买'
        elif rsi < 30:
            trend_signals['rsi_signal'] = '超卖'
        else:
            trend_signals['rsi_signal'] = '中性'
        
        # 趋势强度
        adx = df['adx'].iloc[-1]
        if adx > 25:
            trend_signals['trend_strength'] = '强趋势'
        elif adx > 20:
            trend_signals['trend_strength'] = '中等趋势'
        else:
            trend_signals['trend_strength'] = '弱趋势'
        
        return trend_signals
    
    def generate_comprehensive_report(self, symbol):
        """生成综合分析报告"""
        analysis_results = {}
        
        # 分析所有时间框架
        for interval in config.INTERVALS:
            result = self.analyze_symbol(symbol, interval)
            if result:
                analysis_results[interval] = result
            time.sleep(0.5)  # 避免API限制
        
        return analysis_results
    
    def analyze_all_symbols(self):
        """分析所有币种"""
        results = {}
        for symbol in config.SYMBOLS:
            print(f"\n{'#'*50}")
            print(f"开始分析: {symbol}")
            print(f"{'#'*50}")
            
            analysis = self.generate_comprehensive_report(symbol)
            if analysis:
                results[symbol] = analysis
                # 显示报告
                print(format_report(symbol, analysis))
            
            time.sleep(1)  # 避免API限制
        
        return results

def main():
    """主函数"""
    print("🚀 加密货币趋势分析系统启动")
    print("="*50)
    
    # 显示配置信息
    print(f"代理状态: {'启用' if config.PROXY_ENABLED else '禁用'}")
    print(f"API KEY: {'已设置' if config.BINANCE_API_KEY else '未设置'}")
    print(f"分析币种: {', '.join(config.SYMBOLS)}")
    print(f"时间框架: {', '.join(config.INTERVALS)}")
    print("="*50)
    
    # 创建分析引擎
    engine = CryptoAnalysisEngine()
    
    # 开始分析
    engine.analyze_all_symbols()
    
    print("\n🎉 所有分析完成！")

if __name__ == "__main__":
    main()