# 群晖 NAS 部署指南

---

## 方案选择

你有两种部署方式：

### 方案 A: 全部在 NAS（简单）

```
NAS 生成 report.json
       ↓
NAS 的 Web Station 托管 HTML
       ↓
你的域名 CNAME → NAS 的 DDNS
```

**优点**: 一台机器搞定
**缺点**: 需要 NAS 有公网访问（DDNS 或端口映射）

### 方案 B: NAS 生成 + 外部托管（推荐）

```
NAS 生成 report.json
       ↓
自动同步到 GitHub/Vercel/你的服务器
       ↓
外部服务托管 HTML
```

**优点**: 不用暴露 NAS，外部访问更稳定
**缺点**: 多一步同步

---

## 方案 A: 全部在 NAS

### 1. 安装依赖

SSH 登录 NAS：

```bash
# 群晖默认有 Python3
python3 --version

# 安装 requests
pip3 install requests
```

### 2. 上传文件

把 `自动化/` 文件夹上传到 NAS，比如：
```
/volume1/projects/LOST/自动化/
```

### 3. 测试脚本

```bash
cd /volume1/projects/LOST/自动化
cp config.example.py config.py
# 编辑 config.py，填入 MiniMax API Key

python3 check_status.py
```

### 4. 配置 Web Station

1. 打开群晖 **Web Station**
2. 新建虚拟主机
3. 文档根目录指向: `/volume1/projects/LOST/自动化/web`
4. 端口: 比如 8080

### 5. 配置域名

在你的域名 DNS 设置：
```
lost.yourdomain.com  CNAME  your-nas-ddns.synology.me
```

或者用 A 记录指向你的公网 IP。

### 6. 设置定时任务

群晖 **控制面板** → **任务计划** → **新增** → **计划的任务** → **用户自定义脚本**

```bash
cd /volume1/projects/LOST/自动化 && python3 check_status.py >> /var/log/lost_check.log 2>&1
```

时间: 每天 09:00

---

## 方案 B: NAS 生成 + GitHub Pages（推荐）

### 1. 在 NAS 上完成步骤 1-3（同上）

### 2. 创建 GitHub 仓库

创建一个仓库，比如 `lost-dashboard`

### 3. 修改脚本，自动推送

在 `check_status.py` 末尾添加：

```python
import subprocess

def push_to_github():
    """生成报告后自动推送到 GitHub"""
    web_dir = Path(__file__).parent / "web"
    os.chdir(web_dir)
    subprocess.run(["git", "add", "report.json"])
    subprocess.run(["git", "commit", "-m", f"Update report {datetime.now().strftime('%Y-%m-%d %H:%M')}"])
    subprocess.run(["git", "push"])

# 在 main() 末尾调用
# push_to_github()
```

### 4. 启用 GitHub Pages

仓库 Settings → Pages → 选择 main 分支

访问: `https://yourusername.github.io/lost-dashboard/`

### 5. 绑定自定义域名

在 GitHub Pages 设置中添加你的域名，然后在 DNS 设置：
```
lost.yourdomain.com  CNAME  yourusername.github.io
```

---

## 方案 C: 用 Vercel（最简单的外部托管）

1. 把 `web/` 文件夹推到 GitHub
2. 在 Vercel 导入仓库
3. 自动部署，自动 HTTPS
4. 绑定你的域名

NAS 只负责生成 `report.json` 并 git push。

---

## 同步脚本（方案 B/C 用）

创建 `/volume1/projects/LOST/自动化/sync.sh`:

```bash
#!/bin/bash

# 生成报告
cd /volume1/projects/LOST/自动化
python3 check_status.py

# 推送到 GitHub
cd /volume1/projects/LOST/自动化/web
git add report.json
git commit -m "Update $(date '+%Y-%m-%d %H:%M')"
git push

echo "Done at $(date)"
```

定时任务运行这个脚本即可。

---

## 常见问题

### Q: NAS 没有公网 IP？

用方案 B 或 C，不需要暴露 NAS。

### Q: MiniMax API 调用失败？

检查网络，群晖可能需要设置代理。或者先不用 AI，纯静态报告也能用。

### Q: Git push 需要密码？

设置 SSH key 或使用 GitHub Token：
```bash
git remote set-url origin https://TOKEN@github.com/username/repo.git
```

---

## 验证

1. 手动运行 `python3 check_status.py`
2. 检查 `web/report.json` 是否生成
3. 打开 `index.html` 看是否正确显示
4. 等定时任务触发，看是否自动更新

---

*部署完成后，团队成员访问你的域名就能看到关系状态了！*
