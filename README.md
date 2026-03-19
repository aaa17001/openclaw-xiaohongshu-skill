# 小红书自动发布技能

## 🎯 功能概述

这是一个完整的 OpenClaw 技能，用于自动化发布小红书内容。适合：
- 每日 AI 新闻发布
- 工具/产品推荐
- 知识分享
- 内容营销

## 📦 安装步骤

### 1. 前置条件

确保已安装以下组件：

```bash
# OpenClaw 已安装
openclaw --version

# agent-reach 技能已安装
ls ~/.openclaw/skills/agent-reach/

# Google Chrome 已安装
google-chrome --version
```

### 2. 安装本技能

```bash
# 方式 1: 手动复制
cp -r xiaohongshu-auto-post ~/.openclaw/skills/

# 方式 2: 使用 clawhub（推荐）
clawhub install xiaohongshu-auto-post
```

### 3. 配置小红书登录

```bash
# 启动登录脚本
~/.openclaw/skills/agent-reach/scripts/xiaohongshu-login-linux-amd64 \
  -bin /usr/bin/google-chrome

# 扫码登录后检查状态
mcporter call 'xiaohongshu.check_login_status()'
```

## 🚀 使用示例

### 示例 1: 发布单篇笔记

```bash
# 使用 Python 脚本
python3 ~/.openclaw/skills/xiaohongshu-auto-post/scripts/publish.py \
  --title "🔥今日 AI 大事件！GPT-5.0 发布了" \
  --content "正文内容..." \
  --image /path/to/image.jpg \
  --tags "AI" "人工智能" "科技资讯"
```

### 示例 2: 每日 AI 新闻自动发布

```bash
# 使用定时任务脚本
python3 ~/.openclaw/skills/xiaohongshu-auto-post/scripts/daily-news.py \
  --time morning  # 或 evening
```

### 示例 3: 生成小工具内容

```bash
# 生成计算器工具截图
python3 ~/.openclaw/skills/xiaohongshu-auto-post/scripts/generate-content.py \
  --type calculator \
  --output /tmp/daily_tool.png \
  --text "9.9~19.9 定制小工具"
```

## 📁 文件说明

```
xiaohongshu-auto-post/
├── SKILL.md                 # 技能定义（OpenClaw 读取）
├── README.md                # 本文件
├── scripts/
│   ├── publish.py           # 发布脚本
│   ├── daily-news.py        # 每日新闻发布
│   ├── generate-content.py  # 内容生成
│   └── collect-news.py      # 新闻收集
├── templates/
│   └── note-template.md     # 文案模板
└── examples/
    └── daily-ai-news.md     # 示例输出
```

## ⏰ 设置定时任务

### 使用 OpenClaw Cron

```bash
# 添加早间发布任务（每天 7:00）
openclaw cron add \
  --name "每日 AI 新闻 - 早间" \
  --schedule "0 7 * * *" \
  --message "执行 scripts/daily-news.py --time morning"

# 添加晚间发布任务（每天 17:00）
openclaw cron add \
  --name "每日 AI 新闻 - 晚间" \
  --schedule "0 17 * * *" \
  --message "执行 scripts/daily-news.py --time evening"
```

### 查看任务列表

```bash
openclaw cron list
```

## 🔧 故障排查

### 检查登录状态

```bash
mcporter call 'xiaohongshu.check_login_status()'
```

### 重启 MCP 服务

```bash
pkill -f xiaohongshu-mcp
nohup ~/.openclaw/skills/agent-reach/scripts/xiaohongshu-mcp-linux-amd64 \
  -headless=false -bin /usr/bin/google-chrome > /tmp/xiaohongshu-mcp.log 2>&1 &
```

### 查看日志

```bash
tail -f /tmp/xiaohongshu-mcp.log
```

## 📞 支持

- GitHub Issues: https://github.com/aaa17001/openclaw-skills/issues
- 文档：https://docs.openclaw.ai

## 📄 许可证

MIT License
