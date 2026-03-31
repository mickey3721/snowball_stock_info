#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
自动获取雪球API Token
使用Playwright从浏览器Cookie中提取
"""

import sys
from pathlib import Path
from playwright.sync_api import sync_playwright


def get_token():
    """从已登录的浏览器获取token"""

    token_file = Path(__file__).parent / "xueqiu_token.txt"

    with sync_playwright() as p:
        print("启动浏览器...")
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # 访问雪球
        page.goto("https://xueqiu.com/")
        page.wait_for_load_state(timeout=5000)

        # 获取cookies
        cookies = context.cookies()

        # 查找token
        xq_a_token = None
        xq_r_token = None
        u = None

        for c in cookies:
            if c["name"] == "xq_a_token":
                xq_a_token = c["value"]
            elif c["name"] == "xq_r_token":
                xq_r_token = c["value"]
            elif c["name"] == "u":
                u = c["value"]

        browser.close()

        if xq_a_token:
            token = f"xq_a_token={xq_a_token}"
            if xq_r_token:
                token += f";xq_r_token={xq_r_token}"
            if u:
                token += f";u={u}"

            # 保存到文件
            token_file.write_text(token)
            print(f"Token已保存到: {token_file}")
            return token
        else:
            print("未找到token，请确认浏览器已登录雪球账号")
            return None


if __name__ == "__main__":
    # 检查依赖
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("正在安装playwright...")
        import subprocess

        subprocess.run([sys.executable, "-m", "pip", "install", "playwright"])
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"])

    token = get_token()
    if token:
        print(f"\n获取成功!")
        print(f"Token: {token[:50]}...")
