#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
雪球API客户端封装
统一处理token、请求、错误
"""

import sys
import time
from pathlib import Path

# 确保能找到pysnowball
sys.path.insert(0, str(Path(__file__).parent))

try:
    import pysnowball as ball
except ImportError:
    print("请先安装: pip install pysnowball")
    sys.exit(1)


class XueQiuClient:
    """雪球API客户端"""

    def __init__(self, token_file=None):
        if token_file is None:
            token_file = Path(__file__).parent / "xueqiu_token.txt"
        self.token_file = Path(token_file)
        self._load_token()

    def _load_token(self):
        """加载token"""
        if not self.token_file.exists():
            print(f"Token文件不存在: {self.token_file}")
            print("请先运行: python get_token.py")
            sys.exit(1)

        token = self.token_file.read_text().strip()
        if not token:
            print("Token文件为空，请先获取token")
            sys.exit(1)

        ball.set_token(token)
        print("Token已加载")

    def _call_api(self, func, *args, **kwargs):
        """调用API并处理错误"""
        try:
            result = func(*args, **kwargs)
            if isinstance(result, dict):
                if result.get("error_code") != 0:
                    print(f"API错误: {result.get('error_description')}")
                    return None
            return result
        except Exception as e:
            print(f"请求失败: {e}")
            return None

    def get_quote(self, symbols):
        """获取实时行情"""
        return self._call_api(ball.quotec, symbols)

    def get_detail(self, symbol):
        """获取股票详情"""
        return self._call_api(ball.quote_detail, symbol)

    def get_kline(self, symbol, period="day", count=30):
        """获取K线数据"""
        return self._call_api(ball.kline, symbol, period, count)

    def get_capital_flow(self, symbol):
        """获取资金流向"""
        return self._call_api(ball.capital_flow, symbol)

    def get_capital_history(self, symbol):
        """获取资金流向历史"""
        return self._call_api(ball.capital_history, symbol)

    def get_capital_assort(self, symbol):
        """获取资金成交分布"""
        return self._call_api(ball.capital_assort, symbol)

    def get_top_holders(self, symbol):
        """获取十大股东"""
        return self._call_api(ball.top_holders, symbol)

    def get_holders(self, symbol):
        """获取股东人数"""
        return self._call_api(ball.holders, symbol)

    def get_org_holding(self, symbol):
        """获取机构持仓"""
        return self._call_api(ball.org_holding_change, symbol)

    def get_indicator(self, symbol):
        """获取业绩指标"""
        return self._call_api(ball.indicator, symbol)

    def get_income(self, symbol):
        """获取利润表"""
        return self._call_api(ball.income, symbol)

    def get_balance(self, symbol):
        """获取资产负债表"""
        return self._call_api(ball.balance, symbol)

    def get_cash_flow(self, symbol):
        """获取现金流量表"""
        return self._call_api(ball.cash_flow, symbol)

    def get_business(self, symbol):
        """获取主营业务"""
        return self._call_api(ball.business, symbol)

    def get_bonus(self, symbol):
        """获取分红融资"""
        return self._call_api(ball.bonus, symbol)

    def get_margin(self, symbol):
        """获取融资融券"""
        return self._call_api(ball.margin, symbol)

    def get_blocktrans(self, symbol):
        """获取大宗交易"""
        return self._call_api(ball.blocktrans, symbol)

    def get_earningforecast(self, symbol):
        """获取业绩预告"""
        return self._call_api(ball.earningforecast, symbol)

    def get_report(self, symbol):
        """获取机构评级"""
        return self._call_api(ball.report, symbol)

    def get_industry_compare(self, symbol):
        """获取行业对比"""
        return self._call_api(ball.industry_compare, symbol)

    def get_watch_list(self):
        """获取自选股列表"""
        return self._call_api(ball.watch_list)

    def get_pankou(self, symbol):
        """获取实时分笔"""
        return self._call_api(ball.pankou, symbol)

    def test_api(self):
        """测试API"""
        result = self.get_quote("SH000001")
        if result and result.get("error_code") == 0:
            print("API测试成功!")
            return True
        print("API测试失败")
        return False


# 命令行入口
def main():
    import json

    if len(sys.argv) < 2:
        print("用法:")
        print("  python api_client.py quote <股票代码>")
        print("  python api_client.py detail <股票代码>")
        print("  python api_client.py kline <股票代码> [周期] [数量]")
        print("  python api_client.py test")
        sys.exit(1)

    client = XueQiuClient()
    cmd = sys.argv[1]

    if cmd == "quote":
        symbols = sys.argv[2] if len(sys.argv) > 2 else "SH600000"
        result = client.get_quote(symbols)
    elif cmd == "detail":
        symbol = sys.argv[2] if len(sys.argv) > 2 else "SH600000"
        result = client.get_detail(symbol)
    elif cmd == "kline":
        symbol = sys.argv[2] if len(sys.argv) > 2 else "SH600000"
        period = sys.argv[3] if len(sys.argv) > 3 else "day"
        count = int(sys.argv[4]) if len(sys.argv) > 4 else 30
        result = client.get_kline(symbol, period, count)
    elif cmd == "flow":
        symbol = sys.argv[2] if len(sys.argv) > 2 else "SH600000"
        result = client.get_capital_flow(symbol)
    elif cmd == "test":
        result = client.test_api()
        print(result)
        sys.exit(0)
    else:
        print(f"未知命令: {cmd}")
        sys.exit(1)

    if result:
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
