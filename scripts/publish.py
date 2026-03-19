#!/usr/bin/env python3
"""
小红书自动发布脚本

用法:
    python3 publish.py \
        --title "标题" \
        --content "正文内容" \
        --image /path/to/image.jpg \
        --tags "标签 1" "标签 2"

示例:
    python3 publish.py \
        --title "🔥今日 AI 大事件！GPT-5.0 发布了" \
        --content "今天 OpenAI 发布了 GPT-5.0..." \
        --image /tmp/news.png \
        --tags "AI" "人工智能" "科技资讯"
"""

import argparse
import subprocess
import sys
import json
from pathlib import Path


def check_login_status() -> bool:
    """检查小红书登录状态"""
    result = subprocess.run(
        ["mcporter", "call", "xiaohongshu.check_login_status()"],
        capture_output=True,
        text=True
    )
    return "✅" in result.stdout or "已登录" in result.stdout


def publish_content(title: str, content: str, images: list, tags: list) -> dict:
    """
    发布内容到小红书
    
    Args:
        title: 笔记标题
        content: 笔记正文
        images: 图片路径列表
        tags: 标签列表
    
    Returns:
        发布结果
    """
    # 构建图片路径字符串
    images_json = json.dumps(images, ensure_ascii=False)
    tags_json = json.dumps(tags, ensure_ascii=False)
    
    # 构建 MCP 调用命令
    command = f'''mcporter call 'xiaohongshu.publish_content(
        title="{title}",
        content="{content}",
        images={images_json},
        tags={tags_json}
    )' '''
    
    print(f"📤 发布内容...")
    print(f"   标题：{title}")
    print(f"   图片：{len(images)} 张")
    print(f"   标签：{', '.join(tags)}")
    
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"❌ 发布失败：{result.stderr}")
        return {"success": False, "error": result.stderr}
    
    print(f"✅ 发布成功！")
    return {"success": True, "output": result.stdout}


def main():
    parser = argparse.ArgumentParser(description="小红书自动发布脚本")
    parser.add_argument("--title", required=True, help="笔记标题")
    parser.add_argument("--content", required=True, help="笔记正文")
    parser.add_argument("--image", required=True, action="append", help="图片路径（可多次）")
    parser.add_argument("--tags", nargs="+", default=[], help="标签列表")
    parser.add_argument("--check-login", action="store_true", help="仅检查登录状态")
    
    args = parser.parse_args()
    
    # 检查登录状态
    print("🔐 检查登录状态...")
    if not check_login_status():
        print("❌ 未登录，请先执行登录：")
        print("   ~/.openclaw/skills/agent-reach/scripts/xiaohongshu-login-linux-amd64 -bin /usr/bin/google-chrome")
        sys.exit(1)
    print("✅ 已登录")
    
    if args.check_login:
        return
    
    # 验证图片路径
    for img_path in args.image:
        if not Path(img_path).exists():
            print(f"❌ 图片不存在：{img_path}")
            sys.exit(1)
    
    # 发布内容
    result = publish_content(
        title=args.title,
        content=args.content,
        images=args.image,
        tags=args.tags
    )
    
    if not result["success"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
