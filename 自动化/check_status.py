#!/usr/bin/env python3
"""
迷茫展 - 关系状态自动检查脚本
部署在群晖 NAS 上，定时运行
"""

import json
import os
import re
from datetime import datetime, timedelta
from pathlib import Path

# 尝试导入 requests，如果没有则提示安装
try:
    import requests
except ImportError:
    print("请先安装 requests: pip3 install requests")
    exit(1)

# ============ 配置 ============
# 从 config.py 导入，或使用环境变量
try:
    from config import MINIMAX_API_KEY, MINIMAX_GROUP_ID
except ImportError:
    MINIMAX_API_KEY = os.environ.get("MINIMAX_API_KEY", "")
    MINIMAX_GROUP_ID = os.environ.get("MINIMAX_GROUP_ID", "")

# 项目根目录（相对于此脚本）
PROJECT_ROOT = Path(__file__).parent.parent
KANBAN_PATH = PROJECT_ROOT / "关系" / "看板.md"
CONTACTS_DIR = PROJECT_ROOT / "关系" / "联系人"
OUTPUT_PATH = Path(__file__).parent / "web" / "report.json"

# ============ 核心逻辑 ============

def read_kanban():
    """读取看板内容"""
    if not KANBAN_PATH.exists():
        return None
    return KANBAN_PATH.read_text(encoding="utf-8")

def parse_pending_items(kanban_content):
    """解析 pending 追踪表，找出超时的"""
    pending_items = []

    # 简单的正则解析表格
    # 格式: | 联系人 | 在等什么 | 等待开始 | 超时提醒 |
    lines = kanban_content.split("\n")
    in_pending_table = False

    for line in lines:
        if "Pending 追踪" in line:
            in_pending_table = True
            continue
        if in_pending_table and line.startswith("|") and "联系人" not in line and "----" not in line:
            parts = [p.strip() for p in line.split("|")[1:-1]]
            if len(parts) >= 4:
                pending_items.append({
                    "name": parts[0],
                    "waiting_for": parts[1],
                    "start": parts[2],
                    "deadline": parts[3]
                })
        if in_pending_table and line.startswith("---"):
            break

    return pending_items

def check_overdue(pending_items):
    """检查哪些 pending 已超时"""
    today = datetime.now()
    overdue = []

    for item in pending_items:
        try:
            # 解析日期格式 2025-02-14
            deadline = datetime.strptime(item["deadline"], "%Y-%m-%d")
            if today > deadline:
                item["overdue_days"] = (today - deadline).days
                overdue.append(item)
        except:
            pass

    return overdue

def parse_status_summary(kanban_content):
    """解析状态总览"""
    status_summary = {}
    lines = kanban_content.split("\n")

    for line in lines:
        if line.startswith("|") and ("active" in line or "pending" in line or "稳定" in line or "观察" in line):
            # 解析: | 🟢 active | 7 | 梦平, 阿俊, ... |
            parts = [p.strip() for p in line.split("|")[1:-1]]
            if len(parts) >= 3:
                status = parts[0]
                count = parts[1]
                people = parts[2]
                status_summary[status] = {
                    "count": count,
                    "people": people
                }

    return status_summary

def call_minimax_api(prompt, content):
    """调用 MiniMax API 生成建议"""
    if not MINIMAX_API_KEY:
        return "⚠️ 未配置 MiniMax API Key，跳过 AI 分析"

    url = f"https://api.minimax.chat/v1/text/chatcompletion_v2"

    headers = {
        "Authorization": f"Bearer {MINIMAX_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "abab6.5s-chat",
        "messages": [
            {"role": "system", "content": "你是一个关系管理助手，帮助分析外部关系状态并给出简洁的建议。"},
            {"role": "user", "content": f"{prompt}\n\n数据：\n{content}"}
        ],
        "max_tokens": 500
    }

    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        result = response.json()
        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        else:
            return f"API 返回异常: {result}"
    except Exception as e:
        return f"API 调用失败: {str(e)}"

def generate_report():
    """生成完整报告"""
    kanban_content = read_kanban()
    if not kanban_content:
        return {"error": "无法读取看板文件"}

    # 解析数据
    status_summary = parse_status_summary(kanban_content)
    pending_items = parse_pending_items(kanban_content)
    overdue_items = check_overdue(pending_items)

    # AI 分析（如果配置了 API）
    ai_prompt = """基于以下关系状态数据，给出今日关系管理建议（3-5条，简洁有力）：
1. 哪些人需要优先联系？
2. 有什么需要注意的？
3. 本周重点是什么？"""

    ai_advice = call_minimax_api(ai_prompt, kanban_content[:2000])  # 截取前2000字

    # 组装报告
    report = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status_summary": status_summary,
        "pending_count": len(pending_items),
        "overdue_items": overdue_items,
        "ai_advice": ai_advice,
        "raw_kanban_excerpt": kanban_content[:500] + "..."
    }

    return report

def save_report(report):
    """保存报告到 JSON"""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"报告已保存到: {OUTPUT_PATH}")

def main():
    print(f"[{datetime.now()}] 开始检查关系状态...")
    report = generate_report()
    save_report(report)

    # 打印摘要
    if "error" not in report:
        print(f"✅ 状态总览: {len(report['status_summary'])} 种状态")
        print(f"⏳ Pending: {report['pending_count']} 人")
        print(f"🔴 超时: {len(report['overdue_items'])} 人")
        if report['overdue_items']:
            for item in report['overdue_items']:
                print(f"   - {item['name']}: 超时 {item['overdue_days']} 天")
    else:
        print(f"❌ 错误: {report['error']}")

if __name__ == "__main__":
    main()
