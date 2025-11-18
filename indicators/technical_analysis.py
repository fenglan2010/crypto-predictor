import pandas as pd
import numpy as np
import ta

class TechnicalAnalysis:
    """技术指标分析"""
    
    def __init__(self):
        pass
    
    def calculate_all_indicators(self, df):
        """计算所有技术指标"""
        if df is None or len(df) == 0:
            return None
            
        try:
            # 趋势指标
            df = self._calculate_trend_indicators(df)
            
            # 动量指标
            df = self._calculate_momentum_indicators(df)
            
            # 波动率指标
            df = self._calculate_volatility_indicators(df)
            
            # 成交量指标
            df = self._calculate_volume_indicators(df)
            
            return df.dropna()
        except Exception as e:
            print(f"❌ 计算技术指标时出错: {e}")
            return df
    
    def _calculate_trend_indicators(self, df):
        """计算趋势指标"""
        # MACD
        try:
            macd = ta.trend.MACD(df['close'])
            df['macd'] = macd.macd()
            df['macd_signal'] = macd.macd_signal()
            df['macd_histogram'] = macd.macd_diff()
        except Exception as e:
            print(f"⚠️  MACD计算失败: {e}")
        
        # 移动平均线
        df['sma_20'] = df['close'].rolling(window=20).mean()
        df['sma_50'] = df['close'].rolling(window=50).mean()
        df['ema_12'] = df['close'].ewm(span=12).mean()
        df['ema_26'] = df['close'].ewm(span=26).mean()
        
        # 布林带
        try:
            bollinger = ta.volatility.BollingerBands(df['close'])
            df['bb_upper'] = bollinger.bollinger_hband()
            df['bb_lower'] = bollinger.bollinger_lband()
            df['bb_middle'] = bollinger.bollinger_mavg()
            df['bb_width'] = (df['bb_upper'] - df['bb_lower']) / df['bb_middle']
        except Exception as e:
            print(f"⚠️  布林带计算失败: {e}")
        
        return df
    
    def _calculate_momentum_indicators(self, df):
        """计算动量指标"""
        # RSI
        try:
            df['rsi'] = ta.momentum.RSIIndicator(df['close']).rsi()
        except Exception as e:
            print(f"⚠️  RSI计算失败: {e}")
        
        # Stochastic
        try:
            stoch = ta.momentum.StochasticOscillator(df['high'], df['low'], df['close'])
            df['stoch_k'] = stoch.stoch()
            df['stoch_d'] = stoch.stoch_signal()
        except Exception as e:
            print(f"⚠️  随机指标计算失败: {e}")
        
        # Williams %R
        try:
            df['williams_r'] = ta.momentum.WilliamsRIndicator(df['high'], df['low'], df['close']).williams_r()
        except Exception as e:
            print(f"⚠️  Williams %R计算失败: {e}")
        
        return df
    
    def _calculate_volatility_indicators(self, df):
        """计算波动率指标"""
        # ATR
        try:
            df['atr'] = ta.volatility.AverageTrueRange(df['high'], df['low'], df['close']).average_true_range()
        except Exception as e:
            print(f"⚠️  ATR计算失败: {e}")
        
        # ADX - 这个通常可用
        try:
            adx = ta.trend.ADXIndicator(df['high'], df['low'], df['close'])
            df['adx'] = adx.adx()
            df['adx_pos'] = adx.adx_pos()
            df['adx_neg'] = adx.adx_neg()
            
            # 使用ADX作为DMI的替代
            df['dmi_plus'] = df['adx_pos']
            df['dmi_minus'] = df['adx_neg']
            df['dmi'] = df['adx']
            
        except Exception as e:
            print(f"⚠️  ADX计算失败: {e}")
            # 手动设置默认值
            df['adx'] = 0
            df['adx_pos'] = 0
            df['adx_neg'] = 0
            df['dmi_plus'] = 0
            df['dmi_minus'] = 0
            df['dmi'] = 0
        
        return df
    
    def _calculate_volume_indicators(self, df):
        """计算成交量指标"""
        # 成交量SMA
        df['volume_sma_20'] = df['volume'].rolling(window=20).mean()
        df['volume_ratio'] = df['volume'] / df['volume_sma_20']
        
        # OBV
        try:
            df['obv'] = ta.volume.OnBalanceVolumeIndicator(df['close'], df['volume']).on_balance_volume()
        except Exception as e:
            print(f"⚠️  OBV计算失败: {e}")
        
        return df
    
    def calculate_support_resistance(self, df, window=20):
        """计算支撑位和阻力位"""
        try:
            df['resistance'] = df['high'].rolling(window=window).max()
            df['support'] = df['low'].rolling(window=window).min()
            
            current_support = df['support'].iloc[-1]
            current_resistance = df['resistance'].iloc[-1]
            
            return current_support, current_resistance
        except Exception as e:
            print(f"❌ 计算支撑阻力失败: {e}")
            return 0, 0