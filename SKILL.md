---
name: xiaohongshu-auto-post
description: >
  小红书自动发布技能。完整自动化流程：生成内容 → 收集 AI 新闻 → 编写文案 → 发布到小红书。
  适合每日定时发布 AI 新闻、工具推荐、知识分享等内容。
  使用当：用户需要自动发布小红书、设置定时发布任务、配置小红书发布流程。
  Triggers: "发布小红书", "自动发布", "小红书定时", "xiaohongshu", "rednote"
---

# 小红书自动发布技能

## 📋 功能说明

本技能提供完整的小红书自动发布能力：

1. **内容生成** - 自动生成小工具界面截图或知识卡片
2. **新闻收集** - 搜索并整理 AI 热点新闻
3. **文案编写** - 自动生成符合小红书风格的标题和正文
4. **自动发布** - 调用 MCP 服务发布到小红书
5. **GitHub 备份** - 自动提交内容到 GitHub 仓库

---

## 🚀 快速开始

### 步骤 1: 安装依赖

```bash
# 确保已安装 agent-reach 技能
# 检查小红书 MCP 服务
ps aux | grep xiaohongshu-mcp
```

### 步骤 2: 配置小红书登录

```bash
# 启动登录脚本（需要扫码）
~/.openclaw/skills/agent-reach/scripts/xiaohongshu-login-linux-amd64 -bin /usr/bin/google-chrome

# 检查登录状态
mcporter call 'xiaohongshu.check_login_status()'
```

### 步骤 3: 发布内容

```bash
# 调用发布工具
mcporter call 'xiaohongshu.publish_content(
  title="标题",
  content="正文内容",
  images=["/path/to/image.jpg"],
  tags=["标签 1", "标签 2"]
)'
```

---

## 📁 文件结构

```
xiaohongshu-auto-post/
├── SKILL.md                 # 技能说明（本文件）
├── README.md                # 使用文档
├── scripts/
│   ├── publish.py           # 发布脚本
│   ├── generate-content.py  # 内容生成脚本
│   └── collect-news.py      # 新闻收集脚本
├── templates/
│   └── note-template.md     # 文案模板
└── examples/
    └── daily-ai-news.md     # 示例：每日 AI 新闻
```

---

## 🔧 核心流程

### 1. 内容生成

```python
# 使用 daily_tool_generator.py 生成小工具截图
python3 /path/to/daily_tool_generator.py \
  --type calculator \
  --output /tmp/daily_tool.png
```

### 2. 收集 AI 新闻

```python
# 搜索今日 AI 热点新闻
from xiaohongshu_auto_post import collect_news

news = collect_news(
  keywords=["AI", "大模型", "GPT"],
  limit=5,
  date="today"
)
```

### 3. 编写文案

```python
# 自动生成小红书风格文案
from xiaohongshu_auto_post import generate_copy

copy = generate_copy(
  title_template="🔥今日 AI 大事件！{topic}",
  content=news,
  style="tech-news"  # tech-news, tool-recommend, knowledge-share
)
```

### 4. 发布到小红书

```python
# 调用 MCP 发布
import subprocess

subprocess.run([
  "mcporter", "call",
  f'xiaohongshu.publish_content(',
  f'  title="{copy["title"]}",',
  f'  content="{copy["content"]}",',
  f'  images=["{image_path}"],',
  f'  tags={copy["tags"]}',
  f')'
])
```

### 5. GitHub 备份

```bash
# 提交到 GitHub
cd /path/to/DatTools
git add .
git commit -m "发布：YYYYMMDD_工具名"
git push origin main
```

---

## ⏰ 定时任务配置

### 使用 OpenClaw Cron

```bash
# 添加每日发布任务（早 7 点）
openclaw cron add --schedule "0 7 * * *" \
  --message "执行小红书发布任务" \
  --session-target isolated
```

### Cron 任务示例

```json
{
  "name": "每日 AI 新闻 - 小红书发布",
  "schedule": {
    "kind": "cron",
    "expr": "0 17 * * *",
    "tz": "Asia/Shanghai"
  },
  "payload": {
    "kind": "agentTurn",
    "message": "执行每日 AI 新闻小红书发布任务"
  },
  "delivery": {
    "mode": "announce",
    "channel": "openim"
  }
}
```

---

## 📝 文案模板

### 每日 AI 新闻模板

```
标题：🔥今日 AI 大事件！{核心亮点}

正文：
📅 日期：YYYY-MM-DD

🤖 今日重点：
1. {新闻 1 标题}
   {简要说明}

2. {新闻 2 标题}
   {简要说明}

3. {新闻 3 标题}
   {简要说明}

💡 个人观点：
{简短点评}

🎁 福利：
9.9~19.9 定制小工具、小应用、简单程序
有需要的私～

#AI #人工智能 #大模型 #科技资讯 #AIGC
```

### 工具推荐模板

```
标题：✨打工人必备！这个{工具类型}太好用了

正文：
🔧 工具名称：{工具名}

💼 使用场景：
- 场景 1
- 场景 2
- 场景 3

🌟 核心功能：
1. {功能 1}
2. {功能 2}
3. {功能 3}

💰 价格：9.9~19.9 定制
📩 有需要的私～

#效率工具 #打工人 #职场必备 #小工具
```

---

## ⚠️ 注意事项

### 1. 登录状态维护

- Cookie 会过期，建议每周检查一次登录状态
- 检测命令：`mcporter call 'xiaohongshu.check_login_status()'`
- 如未登录，重新运行登录脚本

### 2. 内容合规

- 避免敏感话题
- 不要发布虚假信息
- 遵守小红书社区规范

### 3. 发布频率

- 建议每天 1-2 篇
- 避免短时间内大量发布
- 早晚各一篇效果较好（7:00 / 17:00）

### 4. 图片要求

- 分辨率：建议 1080x1440 或 1080x1080
- 格式：JPG 或 PNG
- 大小：单张不超过 10MB
- 数量：1-9 张

---

## 🔍 故障排查

### 问题 1: 发布失败

```bash
# 检查登录状态
mcporter call 'xiaohongshu.check_login_status()'

# 检查 MCP 服务
ps aux | grep xiaohongshu-mcp

# 重启 MCP 服务
pkill -f xiaohongshu-mcp
nohup ~/.openclaw/skills/agent-reach/scripts/xiaohongshu-mcp-linux-amd64 \
  -headless=false -bin /usr/bin/google-chrome > /tmp/xiaohongshu-mcp.log 2>&1 &
```

### 问题 2: 图片上传失败

- 检查图片路径是否正确
- 检查图片格式是否支持
- 检查网络连接

### 问题 3: 文案长度超限

- 标题：不超过 20 字
- 正文：不超过 1000 字
- 使用 `generate_copy` 时指定 `max_length` 参数

---

## 📚 参考资源

- [小红书创作者中心](https://creator.xiaohongshu.com/)
- [agent-reach 技能文档](https://github.com/Panniantong/agent-reach)
- [OpenClaw Cron 文档](https://docs.openclaw.ai)
- [GitHub 仓库示例](https://github.com/aaa17001/DatTools)

---

## 🎯 最佳实践

### 内容策略

1. **固定栏目** - 如「每日 AI 新闻」，培养读者习惯
2. **蹭热点** - 结合当下热门话题
3. **实用价值** - 提供工具、教程、资源
4. **互动引导** - 结尾引导评论、私信

### 发布时间

- **早高峰**: 7:00-9:00（通勤时间）
- **午休**: 12:00-13:00
- **晚高峰**: 17:00-19:00（下班时间）
- **睡前**: 21:00-23:00

### 标签选择

- 大流量标签：#AI #人工智能 #科技
- 垂直标签：#AIGC #大模型 #效率工具
- 长尾标签：#打工人必备 #职场技能

---

创建时间：2026-03-19
版本：1.0.0
作者：黑虾 · 严谨专业版
