import pandas as pd
import numpy as np
from config.settings import config

class TrendPredictor:
    """趋势预测模型"""
    
    def __init__(self):
        pass
    
    def predict_trend(self, df):
        """预测趋势"""
        if df is None or len(df) < 50:
            return "未知", 0.5
        
        # 获取最新指标值
        current_data = self._get_current_indicators(df)
        
        # 计算趋势得分
        bullish_score, bearish_score = self._calculate_trend_score(current_data)
        
        # 判断趋势
        return self._determine_trend(bullish_score, bearish_score)
    
    def _get_current_indicators(self, df):
        """获取当前指标值"""
        return {
            'price': df['close'].iloc[-1],
            'rsi': df['rsi'].iloc[-1],
            'macd': df['macd'].iloc[-1],
            'macd_signal': df['macd_signal'].iloc[-1],
            'adx': df['adx'].iloc[-1],
            'dmi_plus': df['dmi_plus'].iloc[-1],
            'dmi_minus': df['dmi_minus'].iloc[-1],
            'sma_20': df['sma_20'].iloc[-1],
            'sma_50': df['sma_50'].iloc[-1],
            'volume_ratio': df['volume_ratio'].iloc[-1]
        }
    
    def _calculate_trend_score(self, data):
        """计算趋势得分"""
        bullish_score = 0
        bearish_score = 0
        
        # RSI评分
        if data['rsi'] < 40:
            bullish_score += 2
        elif data['rsi'] > 60:
            bearish_score += 2
        
        # MACD评分
        if data['macd'] > data['macd_signal']:
            bullish_score += 2
        else:
            bearish_score += 2
        
        # DMI评分
        if data['dmi_plus'] > data['dmi_minus']:
            bullish_score += 1
        else:
            bearish_score += 1
        
        # 价格位置评分
        if data['price'] > data['sma_20']:
            bullish_score += 1
        else:
            bearish_score += 1
        
        # 成交量确认
        if data['volume_ratio'] > 1.2:
            if bullish_score > bearish_score:
                bullish_score += 1
            else:
                bearish_score += 1
        
        # ADX趋势强度
        if data['adx'] > 25:
            if bullish_score > bearish_score:
                bullish_score += 1
            else:
                bearish_score += 1
        
        return bullish_score, bearish_score
    
    def _determine_trend(self, bullish_score, bearish_score):
        """确定趋势方向"""
        total_score = bullish_score + bearish_score
        if total_score == 0:
            return "震荡", 0.5
        
        if bullish_score > bearish_score + 2:
            confidence = bullish_score / total_score
            return "上涨", round(confidence, 2)
        elif bearish_score > bullish_score + 2:
            confidence = bearish_score / total_score
            return "下跌", round(confidence, 2)
        else:
            confidence = max(bullish_score, bearish_score) / total_score
            return "震荡", round(confidence, 2)