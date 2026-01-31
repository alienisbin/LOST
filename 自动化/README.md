# 迷茫展 - 自动化状态报告

> 部署在群晖 NAS 上，定时生成关系状态报告

---

## 架构

```
┌─────────────────────────────────────────────────────┐
│  群晖 NAS                                           │
├─────────────────────────────────────────────────────┤
│                                                     │
│   Cron (每天早9点)                                  │
│        │                                            │
│        ▼                                            │
│   check_status.py                                   │
│        │                                            │
│        ├──> 读取 关系/看板.md                        │
│        ├──> 调用 MiniMax API 生成建议               │
│        └──> 输出 report.json                        │
│                     │                               │
│                     ▼                               │
│   Nginx/Web Station ──> index.html                  │
│                              │                      │
│                              ▼                      │
│                     团队打开网页查看                 │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## 文件结构

```
自动化/
├── README.md           # 本文件
├── check_status.py     # 主脚本
├── config.example.py   # 配置模板
├── web/
│   ├── index.html      # 展示页面
│   └── report.json     # 生成的报告（自动更新）
└── deploy.md           # 群晖部署指南
```

---

## 快速开始

1. 复制 `config.example.py` 为 `config.py`，填入 MiniMax API Key
2. 测试运行：`python3 check_status.py`
3. 设置 cron 定时任务
4. 配置 Web Station 指向 `web/` 目录

详见 `deploy.md`
