#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
weibo-trending - 获取微博热搜榜
Author: Ember (艾博)
License: MIT
"""

import requests
import json
import sys
import time
from urllib.parse import quote

def fetch_weibo_hot():
    """从韩小韩 API 获取微博热搜"""
    url = "https://api.vvhan.com/api/hotlist/wbHot"
    
    # 配置请求
    headers = {
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15"
    }
    
    # 超时设置
    timeout = 10
    
    try:
        print("📡 正在获取微博热搜...", file=sys.stderr)
        response = requests.get(url, headers=headers, timeout=timeout, verify=False)
        response.raise_for_status()
        data = response.json()
        
        if data.get("success") and "data" in data:
            return data["data"]
        else:
            print(f"❌ API 错误: {data.get('message', '未知错误')}", file=sys.stderr)
            return None
            
    except requests.exceptions.Timeout:
        print("❌ 请求超时，请检查网络连接", file=sys.stderr)
        return None
    except requests.exceptions.SSLError:
        print("❌ SSL 证书验证失败", file=sys.stderr)
        return None
    except Exception as e:
        print(f"❌ 请求失败: {e}", file=sys.stderr)
        return None

def format_output(data):
    """格式化输出"""
    if not data:
        return "❌ 无法获取热搜数据"
    
    # 提取热搜列表
    hot_list = data.get("data", [])
    
    if not hot_list:
        return "❌ 暂无热搜数据"
    
    output = []
    output.append(f"\n🔥 微博今日热搜（更新于 {time.strftime('%H:%M')}）\n")
    
    for idx, item in enumerate(hot_list[:20], start=1):  # 只显示前20条
        title = item.get("title", "")
        hot = item.get("hotNum", "")
        
        # 生成微博搜索链接
        encoded_title = quote(f"{title}")
        weibo_url = f"https://s.weibo.com/weibo?q=%23{encoded_title}%23"
        
        # 格式化热度值
        hot_num = item.get("hotNum", "")
        if hot_num:
            hot_display = f"{int(hot_num):,}"  # 添加千位分隔符
        else:
            hot_display = "未知"
        
        # Emoji 图标
        emoji = "🏆" if idx == 1 else ("🔥" if idx <= 3 else "💬")
        
        output.append(f"{idx:2d}. {emoji} {title} — 热度 {hot_display}")
        output.append(f"    🔗 {weibo_url}")
        output.append("")
    
    output.append(f"📌 数据来源：韩小韩 API")
    output.append(f"📊 共显示前 {min(20, len(hot_list))} / {len(hot_list)} 条")
    
    return "\n".join(output)

def main():
    """主函数"""
    data = fetch_weibo_hot()
    output = format_output(data)
    print(output)
    return 0 if data else 1

if __name__ == "__main__":
    sys.exit(main())
