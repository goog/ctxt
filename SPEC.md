---
AIGC:
    ContentProducer: Minimax Agent AI
    ContentPropagator: Minimax Agent AI
    Label: AIGC
    ProduceID: "00000000000000000000000000000000"
    PropagateID: "00000000000000000000000000000000"
    ReservedCode1: 3045022100b452df2bf74ec15563c1b66ffc752fb7fc612e965cdef03fe7e07961fd17cd9202206589e4b34819ee53090cb1eb7eb6a5ad654ea791dd97eb3cb63a6ea0b04af2e9
    ReservedCode2: 3046022100a66f2bd1542b7ae49e580f370042ab881dba2886e386e6a4ac9625bdec4dfe09022100a2608f9519313ed33807a191651f9cef4098c174dccfaee4420051f190d07d56
---

# 命令行彩色文本阅读器 (ColorText Reader)

## 1. Project Overview

**项目名称**: ColorText Reader
**项目类型**: 命令行工具 (CLI Tool)
**核心功能**: 支持读取并彩色显示 .md 和 .txt 文件的命令行阅读器
**目标用户**: 开发者、技术写作者、文档阅读者

## 2. Technical Specifications

### 技术栈
- Python 3.8+
- 标准库: argparse, sys, os, re
- 第三方库: mistune (Markdown 解析)

### 核心功能
1. **文件读取**: 支持读取 .md 和 .txt 文件
2. **彩色输出**:
   - Markdown 标题 (H1-H6) 显示为不同颜色/大小
   - 代码块语法高亮
   - 链接显示为特殊颜色
   - 粗体/斜体文字着色
   - 普通文本默认颜色
3. **命令行参数**:
   - `-f, --file`: 指定要读取的文件路径
   - `-t, --theme`: 选择颜色主题 (dark/light)
   - `-h, --help`: 显示帮助信息

### 颜色主题 (ANSI 颜色码)

#### Dark 主题 (默认，适合终端深色背景)
| 元素 | 颜色 |
|------|------|
| H1 标题 | 亮红 (1;31) |
| H2 标题 | 亮绿 (1;32) |
| H3 标题 | 亮黄 (1;33) |
| H4 标题 | 亮蓝 (1;34) |
| H5 标题 | 亮紫 (1;35) |
| H6 标题 | 亮青 (1;36) |
| 代码块 | 青绿 (96) |
| 行内代码 | 黄底黑字 |
| 链接 | 下划线蓝色 |
| 粗体 | 亮白 |
| 斜体 | 亮灰 |
| 普通文本 | 白色 (97) |

#### Light 主题 (适合终端浅色背景)
| 元素 | 颜色 |
|------|------|
| H1 标题 | 深红 (31) |
| H2 标题 | 深绿 (32) |
| H3 标题 | 深黄 (33) |
| H4 标题 | 深蓝 (34) |
| H5 标题 | 深紫 (35) |
| H6 标题 | 深青 (36) |
| 代码块 | 青色 (36) |
| 行内代码 | 黄底黑字 |
| 链接 | 下划线蓝色 |
| 粗体 | 黑色 |
| 斜体 | 灰色 |
| 普通文本 | 黑色 |

## 3. File Structure

```
code/
└── color_reader.py    # 主程序文件

tests/
└── test_color_reader.py   # 单元测试
```

## 4. Usage Examples

```bash
# 基本用法
python color_reader.py -f document.md

# 指定主题
python color_reader.py -f document.md -t light

# 读取 txt 文件
python color_reader.py -f notes.txt

# 显示帮助
python color_reader.py -h
```

## 5. 验收标准

1. ✅ 成功读取 .md 文件并以彩色显示
2. ✅ 成功读取 .txt 文件（纯文本无格式）
3. ✅ Markdown 标题正确着色 (H1-H6)
4. ✅ 代码块正确高亮显示
5. ✅ 行内代码正确显示
6. ✅ 支持 dark/light 两种主题切换
7. ✅ 命令行参数解析正确
8. ✅ 文件不存在时显示友好错误信息
9. ✅ 支持管道输入 (`cat file.md | python color_reader.py`)
