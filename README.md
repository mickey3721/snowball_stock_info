# 雪球API技能

获取雪球股票数据（行情、财务、K线等）

## 安装依赖

```bash
pip install pysnowball playwright
playwright install chromium
```

## 使用方法

### 1. 获取Token

首次使用需要获取token：
```bash
python get_token.py
```
会自动打开浏览器，确保雪球已登录后按回车确认。

### 2. 命令行使用

```bash
# 实时行情
python cli.py quote SH600000,SZ399001

# 股票详情
python cli.py detail SH600519

# K线数据
python cli.py kline SH600000 day 30

# 资金流向
python cli.py flow SH600000

# 财务数据
python cli.py income SH600000
python cli.py balance SH600000
python cli.py cash_flow SH600000

# 股东信息
python cli.py top_holders SH600000
python cli.py holders SH600000

# 测试连接
python cli.py test
```

### 3. 作为模块使用

```python
from api_client import XueQiuClient

client = XueQiuClient()

# 获取行情
quote = client.get_quote("SH600000")

# 获取详情
detail = client.get_detail("SH600519")

# 获取K线
kline = client.get_kline("SH600000", "day", 30)
```

## API列表

| 命令 | 说明 | 示例 |
|------|------|------|
| quote | 实时行情 | quote SH600000 |
| detail | 股票详情F10 | detail SH600519 |
| kline | K线数据 | kline SH600000 day 30 |
| flow | 资金流向 | flow SH600000 |
| flow_history | 资金流向历史 | flow_history SH600000 |
| top_holders | 十大股东 | top_holders SH600000 |
| holders | 股东人数 | holders SH600000 |
| org_holding | 机构持仓 | org_holding SH600000 |
| indicator | 业绩指标 | indicator SH600000 |
| income | 利润表 | income SH600000 |
| balance | 资产负债表 | balance SH600000 |
| cash_flow | 现金流量表 | cash_flow SH600000 |
| business | 主营业务 | business SH600000 |
| bonus | 分红融资 | bonus SH600000 |
| margin | 融资融券 | margin SH600000 |
| blocktrans | 大宗交易 | blocktrans SH600000 |
| earningforecast | 业绩预告 | earningforecast SH600000 |
| report | 机构评级 | report SH600000 |
| industry | 行业对比 | industry SH600000 |
| pankou | 实时分笔 | pankou SH600000 |
| watchlist | 自选股列表 | watchlist |

## 股票代码格式

- 上证股票: SH600000
- 深证股票: SZ000001
- 创业板: SZ399006
- 指数: SH000001 (上证指数), SZ399001 (深证成指)

## 注意事项

1. Token有效期约1个月，过期后重新运行 `get_token.py`
2. 请求频率建议控制，避免被封
3. 部分API需要登录账号
