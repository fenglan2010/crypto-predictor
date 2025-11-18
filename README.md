# Crypto Predictor — 加密货币趋势分析系统

这是一个用于从币安（Binance）获取历史K线数据、计算技术指标并生成趋势预测与交易建议的轻量化 Python 工具箱。该项目把数据获取、技术指标计算、趋势预测、报告格式化和代理管理分离为独立模块，便于扩展与测试。

**主要功能**
- 从币安获取K线（Kline / candlestick）数据
- 计算常用技术指标：SMA/EMA、MACD、RSI、ADX、布林带、ATR、OBV 等
- 简单的规则化趋势评分与趋势预测（`models/prediction.py`）
- 基于预测结果生成交易建议（止损/止盈）
- 支持 HTTP 代理以绕过网络限制（`utils/proxy_manager.py`）

**仓库结构（简介）**
- `main.py` — 程序入口，包含 `CryptoAnalysisEngine` 的示例使用与主流程
- `run_analysis.py` — 交互式运行脚本，提供菜单式分析操作
- `config/settings.py` — 全局配置类（环境变量加载）
- `data/binance_client.py` — 与币安 REST API 交互、处理 K 线数据
- `indicators/technical_analysis.py` — 使用 `ta` 库计算技术指标
- `models/prediction.py` — 基于指标的简单趋势预测逻辑
- `utils/helpers.py` — 报告格式化与交易建议生成器
- `utils/proxy_manager.py` — 代理初始化、获取与测试
- `.env.example` — 示例环境变量文件（请勿使用示例中的真实密钥）
- `requirements.txt` — 依赖列表

## 快速开始

1. 克隆或获取代码后，进入项目根目录：

```
cd c:\Users\luobovip\Desktop\crypto-predictor
```

2. 建议在虚拟环境中安装依赖（Windows PowerShell 示例）：

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. 添加环境变量：复制 `.env.example` 为 `.env` 并填写真实的 `BINANCE_API_KEY` / `BINANCE_API_SECRET`（如果需要私有接口）。示例：

```
copy .env.example .env
# 然后编辑 .env，替换或清理示例密钥
```

注意：不要把真实密钥提交到版本控制系统。

4. 运行示例（命令行）：

```
python main.py
```

或运行交互式脚本：

```
python run_analysis.py
```

## 配置说明（`config/settings.py`）

- `BINANCE_API_KEY`, `BINANCE_API_SECRET`：币安 API Key/Secret（可选，获取账户信息或下单时需要）
- `PROXY_ENABLED`, `PROXY_HTTP`, `PROXY_HTTPS`：是否启用代理与代理地址
- `SYMBOLS`：默认分析的交易对列表
- `INTERVALS`：默认时间框架（例如 `['15m','30m','1h']`）
- `DATA_LIMIT`：单次获取 K 线的长度上限
- `STOP_LOSS_PCT` / `TAKE_PROFIT_PCT`：交易建议中使用的止损/止盈比例

这些设置可以通过环境变量覆盖（参见 `.env.example`）。

## 模块说明（详细）

- `data/binance_client.py`:
  - `BinanceClient.get_klines(symbol, interval, limit)`：返回一个带有 `open, high, low, close, volume` 列的 `pandas.DataFrame`，索引为时间戳。
  - 内部自动对返回的 JSON 做 DataFrame 转换并类型转换。
  - 使用 `utils.proxy_manager.ProxyManager` 获取代理配置并在请求失败时尝试切换代理。

- `indicators/technical_analysis.py`:
  - 使用 `ta` 库计算 MACD、RSI、ADX、布林带、ATR、OBV 等指标。
  - `calculate_all_indicators(df)` 返回带有指标列的 `DataFrame`（执行 `dropna()` 清理）。
  - 提供 `calculate_support_resistance(df, window=20)` 用于计算支撑/阻力。

- `models/prediction.py`:
  - `TrendPredictor.predict_trend(df)`：基于最新指标计算看涨/看跌得分并返回趋势（`上涨`/`下跌`/`震荡`）与置信度。
  - 这是一个规则驱动的简单打分器，便于替换为 ML 模型或增强逻辑。

- `utils/helpers.py`:
  - `TradingSuggestions.generate_suggestions(df, trend_prediction, confidence)`：根据预测与当前价格生成交易建议（`做多`/`做空`/`观望`）及止损/止盈点。
  - `format_report(symbol, analysis_results)`：把分析结果格式化为可读的文本报告。

- `utils/proxy_manager.py`:
  - 管理当前代理配置并提供 `get_proxies()`、`rotate_proxy()`、`test_proxy()` 等方法。

- `main.py` / `run_analysis.py`:
  - 提供示例运行流程与交互菜单，演示如何使用 `CryptoAnalysisEngine` 批量或单独分析交易对并输出报告。

## 使用示例

- 分析单个交易对的 1 小时线并打印报告（简化伪代码）:

```python
from main import CryptoAnalysisEngine

engine = CryptoAnalysisEngine()
report = engine.analyze_symbol('BTCUSDT', '1h')
print(report)
```

- 运行全部默认币种分析并在控制台打印简易报告：

```
python main.py
```

## 常见问题与调试

- 如果无法获取数据：
  - 确认网络是否能访问 `https://api.binance.com`。
  - 如果使用代理，请检查 `.env` 中 `PROXY_ENABLED` 是否为 `true`，并确认 `PROXY_HTTP`/`PROXY_HTTPS` 可用。
  - 查看终端输出的错误信息（模块里有基本的打印日志）。

- 指标计算报错或空数据：
  - 确认 `DATA_LIMIT` 足够大（例如 > 100），以保证滚动窗口计算不会全部为 NaN。
  - `ta` 库版本兼容问题：推荐使用 `ta>=0.10.0`。

## 安全与隐私

- 严禁在公共仓库中提交真实的 `BINANCE_API_SECRET`。
- 建议使用只读 API Key，或将敏感操作限制在安全环境下运行。

## 贡献与扩展方向

- 可替换 `models/prediction.py` 为机器学习模型（例如使用历史特征训练分类器或回归模型）。
- 添加单元测试覆盖关键功能（`data/` 与 `indicators/`）并集成 CI（GitHub Actions）。
- 增加多代理池与重试策略以提高请求稳定性。

## 许可 & 联系

此仓库当前未包含许可证文件。若需开源发布，请添加合适的 `LICENSE`（例如 MIT）。

如需帮助或定制开发，请在仓库中打开 issue 或联系维护者（项目维护者信息在仓库根目录或 README 中更新）。

---

生成说明：本 `README.md` 基于仓库中模块与脚本代码自动整理而成，包含安装、配置、模块说明与运行示例。如需我把 README 翻译为英文、补充 API 示例或添加 CI 配置，我可以继续处理。
