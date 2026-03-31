#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
雪球API命令行工具
使用方法:
  python cli.py quote SH600000
  python cli.py detail SH600519
  python cli.py kline SH600000 day 30
  python cli.py flow SH600000
  python cli.py test
"""

import sys
import json
from pathlib import Path

# 添加技能目录到路径
skill_dir = Path(__file__).parent
sys.path.insert(0, str(skill_dir))

from api_client import XueQiuClient


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]

    # 测试命令
    if cmd == "test":
        client = XueQiuClient()
        success = client.test_api()
        sys.exit(0 if success else 1)

    # 需要参数的命令
    if len(sys.argv) < 3:
        print(f"错误: {cmd} 需要股票代码参数")
        sys.exit(1)

    client = XueQiuClient()
    symbol = sys.argv[2]

    if cmd == "quote":
        result = client.get_quote(symbol)
    elif cmd == "detail":
        result = client.get_detail(symbol)
    elif cmd == "kline":
        period = sys.argv[3] if len(sys.argv) > 3 else "day"
        count = int(sys.argv[4]) if len(sys.argv) > 4 else 30
        result = client.get_kline(symbol, period, count)
    elif cmd == "flow":
        result = client.get_capital_flow(symbol)
    elif cmd == "flow_history":
        result = client.get_capital_history(symbol)
    elif cmd == "top_holders":
        result = client.get_top_holders(symbol)
    elif cmd == "holders":
        result = client.get_holders(symbol)
    elif cmd == "org_holding":
        result = client.get_org_holding(symbol)
    elif cmd == "indicator":
        result = client.get_indicator(symbol)
    elif cmd == "income":
        result = client.get_income(symbol)
    elif cmd == "balance":
        result = client.get_balance(symbol)
    elif cmd == "cash_flow":
        result = client.get_cash_flow(symbol)
    elif cmd == "business":
        result = client.get_business(symbol)
    elif cmd == "bonus":
        result = client.get_bonus(symbol)
    elif cmd == "margin":
        result = client.get_margin(symbol)
    elif cmd == "blocktrans":
        result = client.get_blocktrans(symbol)
    elif cmd == "earningforecast":
        result = client.get_earningforecast(symbol)
    elif cmd == "report":
        result = client.get_report(symbol)
    elif cmd == "industry":
        result = client.get_industry_compare(symbol)
    elif cmd == "pankou":
        result = client.get_pankou(symbol)
    elif cmd == "watchlist":
        result = client.get_watch_list()
    else:
        print(f"未知命令: {cmd}")
        print(__doc__)
        sys.exit(1)

    if result:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
