# 项目 2：JSON 数据处理工具

## 📝 项目描述

一个功能完整的 JSON 数据处理工具，适合前端开发者处理 API 数据、配置文件等。

## 🎯 学习目标

- ✅ 掌握面向对象编程
- ✅ JSON 文件读写操作
- ✅ 数据筛选和转换
- ✅ 异常处理
- ✅ 类型注解（Type Hints）

## 🚀 功能特性

1. **数据加载**：读取和解析 JSON 文件
2. **数据筛选**：根据条件筛选数据
3. **数据转换**：字段映射、格式转换
4. **数据统计**：计算统计信息
5. **数据导出**：保存为 JSON、CSV 格式

## 📦 使用方法

### 基础用法

```python
from main import DataProcessor

# 加载数据
processor = DataProcessor('data/users.json')

# 筛选数据
active_users = processor.filter_by_key('is_active', True)
premium_users = processor.filter_by_condition(lambda x: x.get('age', 0) > 18)

# 统计信息
stats = processor.get_statistics()

# 导出数据
processor.export('output.json')
processor.export_csv('output.csv')
```

### 命令行使用

```bash
# 筛选数据
python main.py --file data/users.json --filter "age>18" --output filtered.json

# 转换格式
python main.py --file data/users.json --to-csv users.csv

# 显示统计
python main.py --file data/users.json --stats
```

## 💻 代码示例

### 对比 JavaScript 和 Python 实现

**JavaScript**:
```javascript
const fs = require('fs');

class DataProcessor {
  constructor(filepath) {
    this.data = JSON.parse(fs.readFileSync(filepath, 'utf8'));
  }
  
  filterByKey(key, value) {
    return this.data.filter(item => item[key] === value);
  }
  
  export(filename) {
    fs.writeFileSync(filename, JSON.stringify(this.data, null, 2));
  }
}
```

**Python**:
```python
import json
from pathlib import Path

class DataProcessor:
    def __init__(self, filepath: str):
        with open(filepath, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
    
    def filter_by_key(self, key: str, value):
        return [item for item in self.data if item.get(key) == value]
    
    def export(self, filename: str):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
```

## 📚 知识点详解

### 1. 类型注解（Type Hints）

Python 3.5+ 支持类型注解，提升代码可读性：

```python
from typing import List, Dict, Optional, Any

def filter_data(
    data: List[Dict[str, Any]], 
    key: str, 
    value: Any
) -> List[Dict[str, Any]]:
    """
    筛选数据
    
    Args:
        data: 数据列表
        key: 筛选字段
        value: 筛选值
    
    Returns:
        筛选后的数据列表
    """
    return [item for item in data if item.get(key) == value]

# 使用 Optional 表示可选参数
def get_user(user_id: int) -> Optional[Dict[str, Any]]:
    # 可能返回 None
    return None
```

### 2. 列表推导式

Python 的列表推导式相当于 JS 的 map/filter：

```python
# JavaScript
const numbers = [1, 2, 3, 4, 5];
const doubled = numbers.map(x => x * 2);
const evens = numbers.filter(x => x % 2 === 0);

# Python - 更简洁！
numbers = [1, 2, 3, 4, 5]
doubled = [x * 2 for x in numbers]
evens = [x for x in numbers if x % 2 == 0]

# 组合条件
even_doubled = [x * 2 for x in numbers if x % 2 == 0]
```

### 3. 字典操作

```python
# 创建字典（类似 JS 对象）
user = {'name': 'Alice', 'age': 25}

# 访问值（安全）
name = user.get('name')  # 'Alice'
email = user.get('email', 'no-email')  # 提供默认值

# 更新字典
user.update({'email': 'alice@example.com'})

# 字典推导式
squared = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

### 4. lambda 函数

```python
# JavaScript
const add = (a, b) => a + b;
const numbers = [1, 2, 3];
const doubled = numbers.map(x => x * 2);

# Python
add = lambda a, b: a + b
numbers = [1, 2, 3]
doubled = list(map(lambda x: x * 2, numbers))

# 但推荐使用列表推导式（更 Pythonic）
doubled = [x * 2 for x in numbers]
```

### 5. 上下文管理器

`with` 语句自动管理资源（文件自动关闭）：

```python
# ❌ 不推荐（需要手动关闭）
f = open('data.json', 'r')
data = json.load(f)
f.close()

# ✅ 推荐（自动关闭）
with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
# 文件在 with 块结束时自动关闭

# 类似 JavaScript 的 try-finally，但更优雅
try {
  const f = open('file.txt');
  // 操作文件
} finally {
  f.close();
}
```

## 📂 示例数据

项目提供了示例数据文件：

### users.json
```json
[
  {
    "id": 1,
    "name": "张三",
    "age": 25,
    "email": "zhangsan@example.com",
    "is_active": true,
    "role": "developer"
  },
  {
    "id": 2,
    "name": "李四",
    "age": 30,
    "email": "lisi@example.com",
    "is_active": false,
    "role": "designer"
  }
]
```

### products.json
```json
[
  {
    "id": 1,
    "name": "MacBook Pro",
    "price": 12999,
    "category": "电脑",
    "in_stock": true
  },
  {
    "id": 2,
    "name": "iPhone 15",
    "price": 5999,
    "category": "手机",
    "in_stock": true
  }
]
```

## 🧪 测试用例

```bash
# 运行测试
python test_processor.py
```

## 🎓 练习任务

完成以下增强功能：

1. **深度筛选** ⭐⭐
   - 支持嵌套对象的筛选（如 `user.address.city == "北京"`）

2. **数据聚合** ⭐⭐
   - 实现 GROUP BY 功能（按字段分组统计）

3. **数据合并** ⭐⭐
   - 合并多个 JSON 文件

4. **数据验证** ⭐⭐⭐
   - 使用 Pydantic 进行数据验证

5. **Excel 支持** ⭐⭐⭐
   - 支持导出为 Excel 格式（使用 openpyxl）

## 📖 扩展阅读

- [JSON 模块文档](https://docs.python.org/zh-cn/3/library/json.html)
- [类型注解（Type Hints）](https://docs.python.org/zh-cn/3/library/typing.html)
- [列表推导式详解](https://docs.python.org/zh-cn/3/tutorial/datastructures.html#list-comprehensions)

## 下一步

完成本项目后，继续 `project3-todo-cli/`！
