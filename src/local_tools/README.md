# ProjectManager 模块

一个简单的项目文件管理工具，用于设置项目输出路径和生成项目文本文件。

## 功能特性

1. **设置项目输出路径**
   - 默认输出路径：`output/ex1`
   - 支持通过 `set_output_path()` 方法动态修改输出路径

2. **生成项目文本文件**
   - 支持指定相对输出路径的文件名
   - 自动创建不存在的目录结构
   - 支持两种文件生成模式：
     - `overwrite`（覆盖模式）：默认模式，会覆盖已存在的文件
     - `append`（追加模式）：在已有文件内容后追加新内容

## 使用示例

```python
from projectManager import ProjectManager

# 创建实例（使用默认输出路径）
manager = ProjectManager()

# 生成文件（覆盖模式）
manager.generate_file("docs/readme.txt", "这是README内容")

# 生成文件（追加模式）
manager.generate_file("logs/access.log", "新的日志记录\n", mode="append")

# 修改输出路径
manager.set_output_path("output/custom")
```

## 类和方法

### ProjectManager 类

#### 初始化
```python
ProjectManager(output_path='output/ex1')
```
- `output_path`：项目输出路径，默认为 `output/ex1`

#### 主要方法

1. **generate_file**
```python
generate_file(relative_file_path, content, mode='overwrite')
```
- `relative_file_path`：相对输出路径的文件名
- `content`：要写入的文件内容
- `mode`：写入模式，可选值为 `'overwrite'` 或 `'append'`
- 返回值：生成的文件的绝对路径

2. **set_output_path**
```python
set_output_path(output_path)
```
- `output_path`：新的项目输出路径