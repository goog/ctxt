#!/usr/bin/env python3
"""
命令行彩色文本阅读器
支持读取并彩色显示 .md 和 .txt 文件
使用 rich 库实现
支持长文本翻页
跨平台支持 (Windows/Linux/macOS)
"""
import argparse
import sys
import os
import unicodedata
# 跨平台导入
try:
    import tty
    import termios
    HAS_TERMUX = True
except ImportError:
    HAS_TERMUX = False
try:
    import msvcrt
    HAS_MSVCRT = True
except ImportError:
    HAS_MSVCRT = False
from rich.console import Console
from rich.theme import Theme
from rich.markdown import Markdown as RichMarkdown
from rich.text import Text
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
#from rich.progress import Progress, BarColumn, TextColumn, TaskProgressColumn

# 自定义 rich 主题
custom_theme = Theme({
    "h1": "bold #ff6b6b",
    "h2": "bold #51cf66",
    "h3": "bold #fcc419",
    "h4": "bold #339af0",
    "h5": "bold #cc5de8",
    "h6": "bold #22b8cf",
    "code": "#20c997",
    "code_inline": "yellow",
    "link": "blue underline",
    "bold": "bold white",
    "italic": "italic #868e96",
    "quote": "italic #868e96",
    "list_marker": "#15aabf",
    "plain": "white",
})

console = Console(theme=custom_theme)

MAX_LINE_WIDTH = 80  # 每行最大显示宽度

def char_width(ch: str) -> int:
    """Returns the display column width of a single character."""
    eaw = unicodedata.east_asian_width(ch)
    return 2 if eaw in ('W', 'F') else 1

def str_display_width(s: str) -> int:
    """Returns the total display column width of a string."""
    return sum(char_width(c) for c in s)


def wrap_text(text: str, width: int = MAX_LINE_WIDTH) -> list[str]:
    lines = []
    for original_line in text.splitlines():
        if str_display_width(original_line) <= width:
            lines.append(original_line)
        else:
            words = []
            current_word = ""
            for char in original_line:
                if char in (' ', '\t'):
                    if current_word:
                        words.append(current_word)
                        current_word = ""
                    words.append(char)
                else:
                    current_word += char
            if current_word:
                words.append(current_word)

            current_line = ""
            for word in words:
                word_width = str_display_width(word)
                current_line_width = str_display_width(current_line)
                if word_width > width:
                    if current_line:
                        lines.append(current_line)
                        current_line = ""
                    chars_remaining = word
                    while chars_remaining:
                        temp_line = ""
                        for ch in chars_remaining:
                            if str_display_width(temp_line) + char_width(ch) <= width:
                                temp_line += ch
                            else:
                                break
                        if temp_line:
                            lines.append(temp_line)
                        chars_remaining = chars_remaining[len(temp_line):]
                elif current_line_width + word_width > width:
                    if current_line.strip():
                        lines.append(current_line)
                    current_line = word.lstrip() if word in (' ', '\t') else word
                else:
                    current_line += word
            if current_line.strip():
                lines.append(current_line)
    return lines

def read_file(file_path: str) -> str:
    """读取文件内容"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        console.print(f"[red]错误: 文件不存在 - {file_path}[/red]")
        sys.exit(1)
    except PermissionError:
        console.print(f"[red]错误: 没有权限读取文件 - {file_path}[/red]")
        sys.exit(1)
    except Exception as e:
        console.print(f"[red]错误: 读取文件失败 - {e}[/red]")
        sys.exit(1)

def get_file_extension(file_path: str) -> str:
    """获取文件扩展名"""
    return os.path.splitext(file_path)[1].lower()

def get_terminal_height() -> int:
    """获取终端高度"""
    try:
        size = os.get_terminal_size()
        return size.lines
    except OSError:
        return 24

def get_key_unix() -> str:
    """Unix/Linux/macOS 获取按键"""
    old_settings = termios.tcgetattr(sys.stdin)
    try:
        tty.setraw(sys.stdin.fileno())
        ch = sys.stdin.read(1)
        # 检查是否是 ANSI 转义序列 (方向键)
        if ch == '\x1b':
            # 读取接下来的两个字符
            extra = sys.stdin.read(2)
            ch += extra
        return ch
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

def get_key_windows() -> str:
    """Windows 获取按键"""
    ch = msvcrt.getch()
    if ch == b'\xe0':  # 方向键前缀
        key = msvcrt.getch()
        if key == b'H':  # 上
            return '\x1b[A'
        elif key == b'P':  # 下
            return '\x1b[B'
        elif key == b'K':  # 左
            return '\x1b[D'
        elif key == b'M':  # 右
            return '\x1b[C'
    elif ch == b'q' or ch == b'Q':
        return 'q'
    elif ch == b'j':
        return 'j'
    elif ch == b'k':
        return 'k'
    elif ch == b' ':
        return ' '
    elif ch == b'g':
        return 'g'
    elif ch == b'G':
        return 'G'
    return ch.decode('utf-8', errors='ignore')

def render_plain_text_paged(content: str, dark_mode: bool = True) -> None:
    """渲染纯文本文件 - 冷色渐变 + 翻页"""
    from rich.layout import Layout
    from rich.console import Group

    # 先将内容按80字符宽度换行
    lines = wrap_text(content, MAX_LINE_WIDTH)
    total_lines = len(lines)

    # 冷色调渐变配色 (6色循环)
    if dark_mode:
        colors = [
            "#E9ECEF",  #
            "#22b8cf",  # 青色
            "#51cf66",  # 绿色
            "#51cf60",  #
            "#CED4DA",  # 黄色
            "#ff6b6b",  # 红色
        ]
    else:
        colors = [
            "#1c7ed6",  # 深蓝
            "#1098ad",  # 深青
            "#2f9e44",  # 深绿
            "#ae3ec9",  # 深紫
            "#e67700",  # 深黄
            "#e03131",  # 深红
        ]

    # Layout 将终端严格切成两个区域：
    #   "main"   — 内容区，占满剩余高度
    #   "status" — 状态栏，固定 1 行
    # 这样无论内容多少，状态栏始终钉在底部可见处。
    STATUS_ROWS = 1   # 状态栏占用的行数（不含 Panel 边框）
    PANEL_CHROME = 4  # Panel 上下边框 + 标题行 + padding = 4 行开销
    term_height = get_terminal_height()

    # 内容区可用行数 = 终端高度 - Panel边框开销 - 状态栏行数
    page_height = max(5, term_height - PANEL_CHROME - STATUS_ROWS)
    total_pages = max(1, (total_lines + page_height - 1) // page_height)
    current_page = 0

    def make_content_panel(page_num: int) -> Panel:
        """生成内容区 Panel"""
        start = page_num * page_height
        end = min(start + page_height, total_lines)
        texts = []
        for i in range(start, end):
            line = lines[i]
            if line.strip():
                texts.append(Text(line, style=colors[i % len(colors)]))
            else:
                texts.append(Text(""))
        return Panel(
            Group(*texts),
            title="[bold]📖 ColorText Reader[/bold]",
            border_style="cyan",
            padding=(0, 2),
        )

    def make_status_bar(page_num: int) -> Table:
        """生成状态栏 Table（单行）"""
        progress = (page_num + 1) / total_pages
        bar_width = 20
        filled = int(progress * bar_width)
        progress_bar = (
            f"[cyan]{'█' * filled}[/cyan]"
            f"[dim]{'▒' * (bar_width - filled)}[/dim]"
        )
        start_line = page_num * page_height + 1
        end_line = min((page_num + 1) * page_height, total_lines)
        table = Table(box=None, show_header=False, padding=(0, 0))
        table.add_column("left",   justify="left",   width=30)
        table.add_column("center", justify="center")
        table.add_column("right",  justify="right",  width=40)
        table.add_row(
            "[dim]↑↓/j k: 翻页  q: 退出[/dim]",
            f"[bold cyan]第 {page_num + 1} / {total_pages} 页 {progress * 100:5.1f}%[/bold cyan]",
            f"[dim]{progress_bar}  行 {start_line}-{end_line}/{total_lines}[/dim]",
        )
        return table

    def build_layout(page_num: int) -> Layout:
        """用 Layout 精确分配屏幕高度，保证状态栏固定可见"""
        layout = Layout()
        layout.split_column(
            Layout(name="main",   ratio=1),       # 弹性填充
            Layout(name="status", size=STATUS_ROWS),  # 固定 1 行
        )
        layout["main"].update(make_content_panel(page_num))
        layout["status"].update(make_status_bar(page_num))
        return layout

    with Live(
        build_layout(current_page),
        console=console,
        refresh_per_second=10,
        screen=True,   # 关键：占满整个终端屏幕，防止内容溢出滚动
    ) as live:
        while True:
            try:
                if HAS_TERMUX:
                    ch = get_key_unix()
                elif HAS_MSVCRT:
                    ch = get_key_windows()
                else:
                    console.print("\n[yellow]当前环境不支持实时按键检测，已退出翻页模式[/yellow]")
                    break
                if ch in ('q', 'Q'):
                    break
                elif ch in ('j', '\x1b[B', ' ', '\x06'):  # 下一页
                    if current_page < total_pages - 1:
                        current_page += 1
                        live.update(build_layout(current_page))
                elif ch in ('k', '\x1b[A', '\x02'):        # 上一页
                    if current_page > 0:
                        current_page -= 1
                        live.update(build_layout(current_page))
                elif ch == 'g':   # 首页
                    current_page = 0
                    live.update(build_layout(current_page))
                elif ch == 'G':   # 末页
                    current_page = total_pages - 1
                    live.update(build_layout(current_page))
            except (KeyboardInterrupt, EOFError):
                break
    console.print("[dim]已退出阅读模式[/dim]")

def render_plain_text(content: str, dark_mode: bool = True) -> None:
    """渲染纯文本文件 - 冷色渐变 (无翻页)"""
    # 先将内容按80字符宽度换行
    lines = wrap_text(content, MAX_LINE_WIDTH)

    # 冷色调渐变配色 (6色循环)
    if dark_mode:
        colors = [
            "#339af0",  # 蓝色
            "#22b8cf",  # 青色
            "#51cf66",  # 绿色
            "#cc5de8",  # 紫色
            "#fcc419",  # 黄色
            "#ff6b6b",  # 红色
        ]
    else:
        colors = [
            "#1c7ed6",  # 深蓝
            "#1098ad",  # 深青
            "#2f9e44",  # 深绿
            "#ae3ec9",  # 深紫
            "#e67700",  # 深黄
            "#e03131",  # 深红
        ]

    for i, line in enumerate(lines):
        if line.strip():
            color = colors[i % len(colors)]
            console.print(Text(line, style=color))
        else:
            console.print("")

def render_markdown(content: str) -> None:
    """渲染 Markdown 文件"""
    md = RichMarkdown(content, code_theme="monokai")
    console.print(md)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='命令行彩色文本阅读器 - 支持 .md 和 .txt 文件',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
使用示例:
  %(prog)s -f document.md              读取 Markdown 文件
  %(prog)s -f notes.txt                 读取文本文件 (自动翻页)
  %(prog)s -f document.md --light       使用浅色主题
  %(prog)s -f notes.txt --no-pager      禁用翻页
  %(prog)s < document.md                管道输入
  cat file.md | %(prog)s                从管道读取
翻页操作:
  j / ↓   - 下一页
  k / ↑   - 上一页
  空格    - 下一页
  g       - 首页
  G       - 末页
  q       - 退出
        '''
    )
    parser.add_argument(
        '-f', '--file',
        type=str,
        help='要读取的文件路径'
    )
    parser.add_argument(
        '-t', '--theme',
        choices=['dark', 'light'],
        default='dark',
        help='颜色主题 (默认: dark)'
    )
    parser.add_argument(
        '--no-pager',
        action='store_true',
        help='禁用翻页模式 (txt 文件)'
    )
    args = parser.parse_args()

    dark_mode = args.theme == 'dark'

    # 优先使用命令行参数指定的文件
    if args.file:
        ext = get_file_extension(args.file)
        if ext not in ['.md', '.txt']:
            console.print("[yellow]警告: 仅支持 .md 和 .txt 文件，已尝试读取[/yellow]")
        content = read_file(args.file)
        if ext == '.md':
            render_markdown(content)
        else:
            # txt 文件根据行数和翻页设置决定是否启用翻页
            line_count = len(content.splitlines())
            terminal_height = get_terminal_height()
            if args.no_pager or line_count <= terminal_height:
                render_plain_text(content, dark_mode)
            else:
                render_plain_text_paged(content, dark_mode)
        return

    # 检查是否有管道输入
    if not sys.stdin.isatty():
        content = sys.stdin.read()
        if '```' in content or '#' in content or '**' in content or '_' in content:
            render_markdown(content)
        else:
            line_count = len(content.splitlines())
            terminal_height = get_terminal_height()
            if args.no_pager or line_count <= terminal_height:
                render_plain_text(content, dark_mode)
            else:
                render_plain_text_paged(content, dark_mode)
        return

    # 无输入时显示帮助
    parser.print_help()
    console.print("\n[yellow]提示: 请使用 -f 参数指定文件，或通过管道输入内容[/yellow]")

if __name__ == '__main__':
    main()
