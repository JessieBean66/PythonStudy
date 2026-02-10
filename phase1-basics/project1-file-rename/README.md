# 项目 1：文件批量重命名工具

## 📝 项目描述

一个实用的文件批量重命名工具，支持多种重命名模式。适合前端开发者处理项目文件。

## 🎯 学习目标

- ✅ 掌握文件系统操作
- ✅ 使用 pathlib 模块处理路径
- ✅ 字符串处理和正则表达式
- ✅ 命令行参数处理
- ✅ 异常处理

## 🚀 功能特性

1. **模式替换**：将文件名中的特定模式替换为新文本
2. **添加前缀/后缀**：批量添加前缀或后缀
3. **扩展名转换**：批量修改文件扩展名
4. **序号重命名**：按序号重命名文件（file_001.txt, file_002.txt）
5. **安全预览**：重命名前预览变更

## 📦 使用方法

### 基础用法

```bash
# 将所有 .txt 文件中的 "old" 替换为 "new"
python main.py --directory ./test_files --pattern "old" --replacement "new"

# 添加前缀
python main.py --directory ./test_files --prefix "项目_"

# 添加后缀（在扩展名前）
python main.py --directory ./test_files --suffix "_backup"

# 批量修改扩展名
python main.py --directory ./test_files --old-ext ".txt" --new-ext ".md"

# 按序号重命名
python main.py --directory ./test_files --numbered --start 1
```

### 预览模式

```bash
# 先预览，不实际重命名
python main.py --directory ./test_files --pattern "old" --replacement "new" --dry-run
```

## 💻 代码示例

### 对比 JavaScript 和 Python 实现

**JavaScript (Node.js)**:
```javascript
const fs = require('fs');
const path = require('path');

function renameFiles(directory, pattern, replacement) {
  const files = fs.readdirSync(directory);
  
  files.forEach(file => {
    if (file.includes(pattern)) {
      const newName = file.replace(pattern, replacement);
      const oldPath = path.join(directory, file);
      const newPath = path.join(directory, newName);
      fs.renameSync(oldPath, newPath);
      console.log(`${file} -> ${newName}`);
    }
  });
}
```

**Python**:
```python
from pathlib import Path

def rename_files(directory: str, pattern: str, replacement: str):
    directory_path = Path(directory)
    
    for file in directory_path.iterdir():
        if pattern in file.name:
            new_name = file.name.replace(pattern, replacement)
            new_path = file.parent / new_name
            file.rename(new_path)
            print(f"{file.name} -> {new_name}")
```

## 📚 知识点详解

### 1. pathlib vs os.path

Python 3.4+ 推荐使用 `pathlib`，更面向对象、更易读：

```python
# ❌ 旧方法（os.path）
import os
path = os.path.join('folder', 'file.txt')
exists = os.path.exists(path)

# ✅ 新方法（pathlib）
from pathlib import Path
path = Path('folder') / 'file.txt'
exists = path.exists()
```

### 2. 文件遍历

```python
from pathlib import Path

directory = Path('./test_files')

# 遍历所有文件
for file in directory.iterdir():
    if file.is_file():
        print(file.name)

# 使用 glob 模式匹配
for txt_file in directory.glob('*.txt'):
    print(txt_file)

# 递归查找
for py_file in directory.rglob('*.py'):
    print(py_file)
```

### 3. 文件重命名

```python
from pathlib import Path

file = Path('old_name.txt')

# 方法 1：使用 rename()
file.rename('new_name.txt')

# 方法 2：使用 with_name()
new_file = file.with_name('new_name.txt')
file.rename(new_file)

# 方法 3：修改扩展名
new_file = file.with_suffix('.md')
file.rename(new_file)
```

### 4. 字符串处理

```python
filename = "project_old_version.txt"

# 简单替换
new_name = filename.replace('old', 'new')

# 正则表达式替换
import re
new_name = re.sub(r'_v\d+', '_v2', filename)

# 添加前缀/后缀
name, ext = filename.rsplit('.', 1)
with_prefix = f"backup_{filename}"
with_suffix = f"{name}_backup.{ext}"
```

## 🧪 测试用例

项目包含测试文件和测试脚本：

```bash
# 创建测试文件
python create_test_files.py

# 运行测试
python test_rename.py
```

## 🎓 练习任务

完成以下增强功能：

1. **正则表达式支持** ⭐⭐
   - 使用正则表达式进行模式匹配

2. **递归处理** ⭐⭐
   - 支持处理子目录中的文件

3. **撤销功能** ⭐⭐⭐
   - 实现重命名操作的撤销（保存操作日志）

4. **GUI 界面** ⭐⭐⭐
   - 使用 tkinter 创建图形界面

5. **批量操作日志** ⭐
   - 记录所有重命名操作到日志文件

## 📖 扩展阅读

- [pathlib 官方文档](https://docs.python.org/zh-cn/3/library/pathlib.html)
- [正则表达式教程](https://docs.python.org/zh-cn/3/library/re.html)
- [argparse 参数解析](https://docs.python.org/zh-cn/3/library/argparse.html)

## 下一步

完成本项目后，继续 `project2-json-processor/`！
