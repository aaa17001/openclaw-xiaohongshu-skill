# 创建 GitHub 仓库并推送技能

## 步骤 1: 在 GitHub 创建仓库

1. 访问 https://github.com/new
2. 仓库名：`openclaw-xiaohongshu-skill`
3. 描述：`OpenClaw 小红书自动发布技能 - 完整自动化流程：内容生成 → 新闻收集 → 文案编写 → 自动发布`
4. 公开仓库（Public）
5. **不要** 初始化 README/.gitignore（我们已经有了）
6. 点击 "Create repository"

## 步骤 2: 推送代码到 GitHub

```bash
cd /home/admin/openclaw/workspace/skills/xiaohongshu-auto-post

# 添加远程仓库（替换为你的 GitHub 用户名）
git remote add origin https://github.com/aaa17001/openclaw-xiaohongshu-skill.git

# 推送
git push -u origin main
```

## 步骤 3: 安装技能（给用户）

```bash
# 方式 1: 直接克隆
git clone https://github.com/aaa17001/openclaw-xiaohongshu-skill.git \
  ~/.openclaw/skills/xiaohongshu-auto-post

# 方式 2: 使用 clawhub（如果已发布）
clawhub install aaa17001/openclaw-xiaohongshu-skill
```

## 步骤 4: 配置小红书登录

```bash
# 启动登录脚本
~/.openclaw/skills/agent-reach/scripts/xiaohongshu-login-linux-amd64 \
  -bin /usr/bin/google-chrome

# 扫码登录后检查
mcporter call 'xiaohongshu.check_login_status()'
```

## 步骤 5: 设置定时任务

```bash
# 早间发布（每天 7:00）
openclaw cron add \
  --name "每日 AI 新闻 - 早间" \
  --schedule "0 7 * * *" \
  --message "python3 ~/.openclaw/skills/xiaohongshu-auto-post/scripts/daily-news.py --time morning"

# 晚间发布（每天 17:00）
openclaw cron add \
  --name "每日 AI 新闻 - 晚间" \
  --schedule "0 17 * * *" \
  --message "python3 ~/.openclaw/skills/xiaohongshu-auto-post/scripts/daily-news.py --time evening"
```

## 验证

```bash
# 查看任务列表
openclaw cron list

# 测试执行（仅生成不发布）
python3 ~/.openclaw/skills/xiaohongshu-auto-post/scripts/daily-news.py \
  --time evening --no-publish
```
