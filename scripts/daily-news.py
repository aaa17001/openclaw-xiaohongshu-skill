#!/usr/bin/env python3
"""
每日 AI 新闻自动发布脚本

用法:
    python3 daily-news.py --time morning   # 早间版
    python3 daily-news.py --time evening   # 晚间版

功能:
    1. 收集今日 AI 热点新闻
    2. 生成小工具截图
    3. 编写文案
    4. 发布到小红书
    5. 提交到 GitHub 备份
"""

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path


# 小工具类型轮换
TOOL_TYPES = [
    "calculator", "todo", "weather", "timer", "notes",
    "calendar", "pomodoro", "converter", "expense", "habit"
]


def get_today_tool_type() -> str:
    """根据日期选择今日小工具类型"""
    today = datetime.now()
    day_of_year = today.timetuple().tm_yday
    return TOOL_TYPES[day_of_year % len(TOOL_TYPES)]


def collect_ai_news(limit: int = 5) -> list:
    """
    收集 AI 热点新闻
    
    使用 Jina Reader 搜索新闻
    """
    print("📰 收集 AI 热点新闻...")
    
    # 使用 Jina Reader 搜索
    search_query = "AI 人工智能 大模型 新闻 today"
    result = subprocess.run(
        f'curl -s "https://s.jina.ai/{search_query}" -H "Accept: text/markdown"',
        shell=True,
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"⚠️  搜索失败：{result.stderr}")
        return []
    
    # 解析搜索结果（简化版）
    news_list = []
    lines = result.stdout.split("\n")
    for i, line in enumerate(lines[:limit*2]):
        if line.startswith("#") or line.startswith("http"):
            news_list.append({
                "title": line.strip("# ").strip(),
                "url": line if line.startswith("http") else "",
                "summary": lines[i+1] if i+1 < len(lines) else ""
            })
    
    print(f"✅ 收集到 {len(news_list)} 条新闻")
    return news_list


def generate_content(tool_type: str, output_path: str) -> str:
    """
    生成小工具内容截图
    
    调用 daily_tool_generator.py
    """
    print(f"🎨 生成小工具内容：{tool_type}")
    
    generator_script = Path("/home/admin/openclaw/workspace/temp/daily_tool_generator.py")
    
    if not generator_script.exists():
        print(f"⚠️  生成器脚本不存在：{generator_script}")
        # 创建占位图片
        subprocess.run(f"convert -size 1080x1440 xc:white {output_path}", shell=True)
        return output_path
    
    result = subprocess.run(
        f"python3 {generator_script} --type {tool_type} --output {output_path}",
        shell=True,
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"⚠️  生成失败：{result.stderr}")
        # 创建占位图片
        subprocess.run(f"convert -size 1080x1440 xc:white {output_path}", shell=True)
    
    print(f"✅ 内容已生成：{output_path}")
    return output_path


def add_cover_text(image_path: str, text: str) -> str:
    """
    添加封面文字
    
    使用 ImageMagick
    """
    output_path = image_path.replace(".png", "_cover.png")
    
    command = f'''convert {image_path} \
        -gravity center \
        -pointsize 48 \
        -fill white \
        -stroke black \
        -strokewidth 2 \
        -annotate 0 "{text}" \
        {output_path}'''
    
    subprocess.run(command, shell=True)
    print(f"✅ 已添加封面文字：{text}")
    return output_path


def generate_copy(news_list: list, tool_type: str, time_of_day: str) -> dict:
    """
    生成小红书文案
    
    Args:
        news_list: 新闻列表
        tool_type: 小工具类型
        time_of_day: morning/evening
    
    Returns:
        {"title": str, "content": str, "tags": list}
    """
    print("✍️  编写文案...")
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    # 标题
    if time_of_day == "morning":
        title = f"🔥今日 AI 大事件！{today} 早间版"
    else:
        title = f"🔥今日 AI 大事件！{today}"
    
    # 正文
    content = f"📅 日期：{today}\n\n"
    content += f"🤖 今日重点：\n"
    
    for i, news in enumerate(news_list[:3], 1):
        content += f"{i}. {news.get('title', 'AI 新闻')}\n"
        if news.get('summary'):
            content += f"   {news['summary'][:50]}...\n\n"
    
    content += f"\n💡 工具推荐：\n"
    content += f"今日小工具：{tool_type}\n"
    content += f"9.9~19.9 定制小工具、小应用、简单程序\n"
    content += f"有需要的私～\n\n"
    
    # 标签
    tags = ["AI", "人工智能", "科技资讯", "大模型", "AIGC", "效率工具"]
    
    print(f"✅ 文案已生成")
    print(f"   标题：{title}")
    print(f"   标签：{', '.join(tags)}")
    
    return {
        "title": title,
        "content": content,
        "tags": tags
    }


def submit_to_github(image_path: str, tool_type: str) -> bool:
    """
    提交到 GitHub 备份
    
    创建文件夹并提交到 DatTools 仓库
    """
    print("📦 提交到 GitHub...")
    
    today = datetime.now().strftime("%Y%m%d")
    folder_name = f"{today}_{tool_type}"
    repo_path = Path("/home/admin/openclaw/workspace/DatTools")
    
    if not repo_path.exists():
        print(f"⚠️  仓库不存在：{repo_path}")
        return False
    
    # 创建文件夹
    target_folder = repo_path / folder_name
    target_folder.mkdir(exist_ok=True)
    
    # 复制图片
    import shutil
    shutil.copy(image_path, target_folder / "cover.png")
    
    # 创建 README
    readme_content = f"""# {folder_name}

生成日期：{datetime.now().strftime("%Y-%m-%d %H:%M")}
工具类型：{tool_type}

## 封面

![cover](cover.png)

## 说明

每日 AI 新闻配套小工具封面
"""
    (target_folder / "README.md").write_text(readme_content)
    
    # Git 提交
    subprocess.run(f"cd {repo_path} && git add .", shell=True)
    subprocess.run(f'cd {repo_path} && git commit -m "发布：{folder_name}"', shell=True)
    subprocess.run(f"cd {repo_path} && git push origin main", shell=True)
    
    print(f"✅ 已提交到 GitHub: {folder_name}")
    return True


def main():
    parser = argparse.ArgumentParser(description="每日 AI 新闻自动发布")
    parser.add_argument("--time", choices=["morning", "evening"], default="evening",
                       help="发布时间段")
    parser.add_argument("--no-publish", action="store_true", help="仅生成，不发布")
    parser.add_argument("--output-dir", default="/tmp", help="输出目录")
    
    args = parser.parse_args()
    
    print(f"🚀 开始执行每日 AI 新闻发布（{args.time}）")
    print("=" * 50)
    
    # 1. 选择小工具类型
    tool_type = get_today_tool_type()
    print(f"🔧 今日小工具：{tool_type}")
    
    # 2. 生成内容
    output_path = f"{args.output_dir}/daily_tool_{tool_type}.png"
    generate_content(tool_type, output_path)
    
    # 3. 添加封面文字
    cover_path = add_cover_text(output_path, "9.9~19.9 定制小工具、小应用、简单程序")
    
    # 4. 收集新闻
    news_list = collect_ai_news(limit=5)
    
    # 5. 生成文案
    copy = generate_copy(news_list, tool_type, args.time)
    
    # 6. 提交到 GitHub
    submit_to_github(cover_path, tool_type)
    
    if args.no_publish:
        print("⏭️  跳过发布（--no-publish）")
        print(f"📁 输出文件：{cover_path}")
        return
    
    # 7. 发布到小红书
    print("\n📤 发布到小红书...")
    from scripts.publish import publish_content
    
    result = publish_content(
        title=copy["title"],
        content=copy["content"],
        images=[cover_path],
        tags=copy["tags"]
    )
    
    if result["success"]:
        print("\n🎉 发布完成！")
    else:
        print(f"\n❌ 发布失败：{result.get('error', '未知错误')}")
        sys.exit(1)


if __name__ == "__main__":
    main()
