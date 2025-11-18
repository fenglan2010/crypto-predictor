from main import CryptoAnalysisEngine
from utils.helpers import format_report
import time

def interactive_analysis():
    """交互式分析"""
    print("🚀 加密货币趋势分析系统")
    print("="*50)
    
    engine = CryptoAnalysisEngine()
    
    while True:
        print("\n请选择分析模式:")
        print("1. 分析所有币种")
        print("2. 分析单个币种")
        print("3. 测试API连接")
        print("4. 退出")
        
        choice = input("\n请输入选择 (1-4): ").strip()
        
        if choice == '1':
            print("\n开始分析所有币种...")
            engine.analyze_all_symbols()
            
        elif choice == '2':
            print("\n请选择要分析的币种:")
            symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'SOLUSDT', 'XRPUSDT', 'HYPEUSDT']
            for i, symbol in enumerate(symbols, 1):
                print(f"{i}. {symbol}")
            print("7. 自定义币种")
            
            symbol_choice = input("请输入选择 (1-7): ").strip()
            
            if symbol_choice in ['1', '2', '3', '4', '5', '6']:
                symbol = symbols[int(symbol_choice) - 1]
                analysis = engine.generate_comprehensive_report(symbol)
                if analysis:
                    print(format_report(symbol, analysis))
            elif symbol_choice == '7':
                custom_symbol = input("请输入币种符号 (如: BTCUSDT): ").strip().upper()
                analysis = engine.generate_comprehensive_report(custom_symbol)
                if analysis:
                    print(format_report(custom_symbol, analysis))
            else:
                print("❌ 无效选择")
                
        elif choice == '3':
            print("\n测试API连接...")
            # 测试连接
            test_df = engine.binance_client.get_klines('BTCUSDT', '1h', 10)
            if test_df is not None:
                print("✅ API连接正常")
            else:
                print("❌ API连接失败")
                
        elif choice == '4':
            print("👋 再见！")
            break
            
        else:
            print("❌ 无效选择，请重新输入")

if __name__ == "__main__":
    interactive_analysis()