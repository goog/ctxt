#!/usr/bin/env python3
"""
单元测试 - color_reader.py
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

from color_reader import (
    Colors, THEMES, wrap_color, strip_ansi,
    MarkdownRenderer, read_file, get_file_extension
)


def test_colors_exist():
    """测试颜色定义存在"""
    assert hasattr(Colors, 'RED')
    assert hasattr(Colors, 'GREEN')
    assert hasattr(Colors, 'BLUE')
    assert hasattr(Colors, 'RESET')
    print("✓ 颜色定义存在")


def test_themes_exist():
    """测试主题定义存在"""
    assert 'dark' in THEMES
    assert 'light' in THEMES
    assert 'h1' in THEMES['dark']
    assert 'text' in THEMES['dark']
    print("✓ 主题定义存在")


def test_wrap_color():
    """测试文本着色"""
    colored = wrap_color("Hello", Colors.RED)
    assert Colors.RED in colored
    assert "Hello" in colored
    assert Colors.RESET in colored
    print("✓ wrap_color 函数正常")


def test_strip_ansi():
    """测试移除 ANSI 序列"""
    colored = f"{Colors.RED}Hello{Colors.RESET}"
    plain = strip_ansi(colored)
    assert "Hello" in plain
    assert Colors.RED not in plain
    assert Colors.RESET not in plain
    print("✓ strip_ansi 函数正常")


def test_markdown_renderer_init():
    """测试渲染器初始化"""
    renderer_dark = MarkdownRenderer(theme='dark')
    assert renderer_dark.theme == THEMES['dark']

    renderer_light = MarkdownRenderer(theme='light')
    assert renderer_light.theme == THEMES['light']
    print("✓ MarkdownRenderer 初始化正常")


def test_render_plain_text():
    """测试纯文本渲染"""
    renderer = MarkdownRenderer(theme='dark')
    content = "Hello World\nLine 2"
    output = renderer.render_plain_text(content)
    assert "Hello World" in output
    assert "Line 2" in output
    print("✓ render_plain_text 函数正常")


def test_render_markdown_simple():
    """测试简单 Markdown 渲染"""
    renderer = MarkdownRenderer(theme='dark')
    content = """# Heading 1
## Heading 2
### Heading 3

Some text with **bold** and *italic*

```
code block
```

> This is a quote
"""
    output = renderer._render_markdown_simple(content)
    assert "Heading 1" in output
    assert "Heading 2" in output
    assert "Heading 3" in output
    print("✓ _render_markdown_simple 函数正常")


def test_get_file_extension():
    """测试文件扩展名获取"""
    assert get_file_extension('test.md') == '.md'
    assert get_file_extension('test.txt') == '.txt'
    assert get_file_extension('test.MD') == '.md'
    assert get_file_extension('path/to/file.md') == '.md'
    print("✓ get_file_extension 函数正常")


def test_read_file_not_found():
    """测试文件不存在时的错误处理"""
    try:
        read_file('/nonexistent/path/file.txt')
        assert False, "应该抛出异常"
    except SystemExit:
        pass
    print("✓ read_file 错误处理正常")


def test_read_file_with_content():
    """测试正常读取文件"""
    import tempfile
    tmp_dir = tempfile.mkdtemp()
    try:
        test_file = os.path.join(tmp_dir, "test.txt")
        test_content = "Hello, World!"
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_content)

        content = read_file(test_file)
        assert content == test_content
        print("✓ read_file 正常读取文件")
    finally:
        import shutil
        shutil.rmtree(tmp_dir)


if __name__ == '__main__':
    print("=" * 50)
    print("开始运行单元测试...")
    print("=" * 50)

    try:
        test_colors_exist()
        test_themes_exist()
        test_wrap_color()
        test_strip_ansi()
        test_markdown_renderer_init()
        test_render_plain_text()
        test_render_markdown_simple()
        test_get_file_extension()
        test_read_file_not_found()
        test_read_file_with_content(__import__('tempfile').TemporaryDirectory())

        print("=" * 50)
        print("✓ 所有测试通过!")
        print("=" * 50)
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        sys.exit(1)
