import pandas as pd
from datetime import datetime
from config.settings import config

class TradingSuggestions:
    """交易建议生成器"""
    
    @staticmethod
    def generate_suggestions(df, trend_prediction, confidence):
        """生成交易建议"""
        if df is None or len(df) == 0:
            return None
            
        current_price = df['close'].iloc[-1]
        
        # 计算支撑阻力
        from indicators.technical_analysis import TechnicalAnalysis
        ta = TechnicalAnalysis()
        support, resistance = ta.calculate_support_resistance(df)
        
        suggestions = {
            'current_price': round(current_price, 4),
            'support': round(support, 4),
            'resistance': round(resistance, 4),
            'trend_prediction': trend_prediction,
            'confidence': confidence
        }
        
        if trend_prediction == "上涨" and confidence > 0.6:
            suggestions.update(TradingSuggestions._long_suggestions(current_price))
        elif trend_prediction == "下跌" and confidence > 0.6:
            suggestions.update(TradingSuggestions._short_suggestions(current_price))
        else:
            suggestions.update(TradingSuggestions._neutral_suggestions())
        
        return suggestions
    
    @staticmethod
    def _long_suggestions(current_price):
        """做多建议"""
        entry = round(current_price * 0.995, 4)
        stop_loss = round(entry * (1 - config.STOP_LOSS_PCT), 4)
        take_profit = round(entry * (1 + config.TAKE_PROFIT_PCT), 4)
        
        return {
            'action': '做多',
            'entry': entry,
            'stop_loss': stop_loss,
            'take_profit': take_profit
        }
    
    @staticmethod
    def _short_suggestions(current_price):
        """做空建议"""
        entry = round(current_price * 1.005, 4)
        stop_loss = round(entry * (1 + config.STOP_LOSS_PCT), 4)
        take_profit = round(entry * (1 - config.TAKE_PROFIT_PCT), 4)
        
        return {
            'action': '做空',
            'entry': entry,
            'stop_loss': stop_loss,
            'take_profit': take_profit
        }
    
    @staticmethod
    def _neutral_suggestions():
        """中性建议"""
        return {
            'action': '观望',
            'entry': None,
            'stop_loss': None,
            'take_profit': None
        }

def format_report(symbol, analysis_results):
    """格式化报告"""
    report = []
    report.append("=" * 60)
    report.append(f"虚拟币趋势分析报告: {symbol}")
    report.append(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("=" * 60)
    
    for interval, data in analysis_results.items():
        report.append(f"\n--- {interval} 时间框架 ---")
        report.append(f"趋势预测: {data['prediction']} (置信度: {data['confidence']:.0%})")
        report.append(f"主要趋势: {data['trend_signals']['primary_trend']}")
        report.append(f"趋势强度: {data['trend_signals']['trend_strength']}")
        
        suggestions = data['suggestions']
        report.append(f"当前价格: {suggestions['current_price']}")
        report.append(f"支撑位: {suggestions['support']}")
        report.append(f"阻力位: {suggestions['resistance']}")
        report.append(f"操作建议: {suggestions['action']}")
        
        if suggestions['action'] != '观望':
            report.append(f"入场价: {suggestions['entry']}")
            report.append(f"止损价: {suggestions['stop_loss']}")
            report.append(f"止盈价: {suggestions['take_profit']}")
    
    report.append(f"\n风险提示: 虚拟币交易风险极高，此分析仅供参考！")
    report.append("=" * 60)
    
    return "\n".join(report)