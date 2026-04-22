---
AIGC:
    ContentProducer: Minimax Agent AI
    ContentPropagator: Minimax Agent AI
    Label: AIGC
    ProduceID: "00000000000000000000000000000000"
    PropagateID: "00000000000000000000000000000000"
    ReservedCode1: 304502206f9c8a32320570bb8665e5cd629edbae18a11714391196e37688718dfda77688022100d45b62f54bc75e831c34fd213eea85d98ccedd825d7375a05398f1f01f31c34d
    ReservedCode2: 304502204ec1dc86620b80171ddda47346cc4ffb0f999c2e7926e0a070556a1216a99590022100d60d23d1b03bd527dff6e5af4af66f911ffc321b9c6b081185efc07859211cbb
---

# ColorText Reader 使用指南

欢迎使用 **命令行彩色文本阅读器**！

## 功能特点

- 支持 `.md` 和 `.txt` 文件
- 多种颜色主题可选
- 标题自动着色 (H1-H6)
- 代码块语法高亮
- 行内代码高亮

## 使用方法

```bash
# 基本用法
python color_reader.py -f document.md

# 使用浅色主题
python color_reader.py -f document.md -t light

# 管道输入
cat file.md | python color_reader.py
```

## Markdown 示例

### 代码块
```
def hello():
    print("Hello, World!")
```

### 行内代码
Python 使用 `print()` 函数输出内容。

### 引用块
> 这是一个引用示例
> 支持多行引用

### 列表
- 第一项
- 第二项
- 第三项

1. 步骤一
2. 步骤二
3. 步骤三

### 格式化
这是 **粗体** 文字
这是 *斜体* 文字
这是 ***粗体+斜体*** 文字

### 链接
访问 [GitHub](https://github.com) 获取更多信息
