# 第一阶段：Python 基础

> 学习时间：1-2 个月  
> 每日投入：2-3 小时

## 🎯 学习目标

- ✅ 掌握 Python 基础语法（利用 JS 背景快速上手）
- ✅ 理解 Python 与 JavaScript 的核心差异
- ✅ 完成 3-5 个小项目
- ✅ 建立 Python 编程思维

## 📚 学习内容

### Week 1-2: Python 基础语法

**核心概念**（对比 JavaScript 学习）

| JavaScript | Python | 说明 |
|------------|--------|------|
| `const arr = [1,2,3]` | `arr = [1, 2, 3]` | 列表定义 |
| `const obj = {key: 'value'}` | `obj = {'key': 'value'}` | 字典（类似对象）|
| `arr.map(x => x*2)` | `[x*2 for x in arr]` | 列表推导式 |
| `arr.filter(x => x > 0)` | `[x for x in arr if x > 0]` | 带条件的推导式 |
| `async/await` | `async/await` | Python 也支持异步 |
| `null/undefined` | `None` | 空值 |
| `true/false` | `True/False` | 布尔值（注意大写）|
| `typeof x` | `type(x)` | 类型检查 |
| `console.log()` | `print()` | 输出 |

**学习重点**：
- 基础语法：变量、数据类型、运算符
- 控制流：if/elif/else、for/while、列表推导式
- 函数：def、参数、返回值、装饰器
- 数据结构：列表、元组、字典、集合
- 文件操作：读写文件、路径处理（pathlib）

### Week 3-4: 面向对象 + 模块化

**学习重点**：
- 类和对象（对比 JS 的 class）
- 继承、多态、封装
- 模块导入（对比 ES6 import/export）
- 异常处理（try/except，对比 try/catch）
- 上下文管理器（with 语句）

## 🚀 项目列表

### 项目 1：文件批量重命名工具 ⭐

**难度**：入门  
**学习要点**：文件操作、路径处理、字符串处理

```bash
cd project1-file-rename
python main.py
```

**功能**：
- 批量重命名指定目录下的文件
- 支持正则表达式替换
- 添加前缀/后缀
- 文件扩展名转换

### 项目 2：JSON 数据处理工具 ⭐⭐

**难度**：入门  
**学习要点**：面向对象、JSON 处理、数据筛选

```bash
cd project2-json-processor
python main.py
```

**功能**：
- 读取和解析 JSON 文件
- 数据筛选和过滤
- 数据转换和导出
- 支持嵌套数据处理

### 项目 3：命令行待办事项管理 ⭐⭐

**难度**：初级  
**学习要点**：持久化存储、命令行交互

```bash
cd project3-todo-cli
python todo.py add "学习 Python"
python todo.py list
python todo.py done 1
```

### 练习题

在 `exercises/` 目录下有 30+ 个练习题，涵盖：
- 基础语法练习
- 列表和字典操作
- 函数编程
- 面向对象编程

## 📖 学习资源

### 官方文档
- [Python 官方教程（中文）](https://docs.python.org/zh-cn/3/tutorial/)
- [Python 标准库](https://docs.python.org/zh-cn/3/library/)

### 推荐书籍
- 《Python 编程快速上手》 - 适合有编程基础的人
- 《Python 编程：从入门到实践》 - 零基础友好

### 在线练习
- [LeetCode Easy 难度](https://leetcode.cn/) - 用 Python 刷题
- [HackerRank Python Track](https://www.hackerrank.com/domains/python)

## ✅ 学习检查清单

### 基础语法
- [ ] 理解 Python 的缩进规则
- [ ] 掌握基本数据类型（int、float、str、bool）
- [ ] 熟练使用列表、元组、字典、集合
- [ ] 掌握列表推导式和生成器表达式
- [ ] 理解可变与不可变对象

### 控制流
- [ ] if/elif/else 条件判断
- [ ] for 和 while 循环
- [ ] break、continue、pass 语句
- [ ] enumerate() 和 zip() 函数

### 函数
- [ ] 定义和调用函数
- [ ] 参数传递（位置参数、关键字参数、默认参数）
- [ ] *args 和 **kwargs
- [ ] lambda 表达式
- [ ] 装饰器基础

### 面向对象
- [ ] 类的定义和实例化
- [ ] __init__ 构造函数
- [ ] 实例方法、类方法、静态方法
- [ ] 继承和多态
- [ ] 特殊方法（__str__、__repr__）

### 文件操作
- [ ] 读写文本文件
- [ ] JSON 文件处理
- [ ] 使用 pathlib 处理路径
- [ ] with 上下文管理器

### 异常处理
- [ ] try/except/else/finally
- [ ] 捕获特定异常
- [ ] 自定义异常

## 💡 前端开发者学习技巧

### 1. 对比学习法

每学习一个 Python 概念，对比 JavaScript：

```javascript
// JavaScript
const numbers = [1, 2, 3, 4, 5];
const doubled = numbers.map(x => x * 2);
const evens = numbers.filter(x => x % 2 === 0);
```

```python
# Python
numbers = [1, 2, 3, 4, 5]
doubled = [x * 2 for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
```

### 2. 注意关键差异

| 特性 | JavaScript | Python |
|------|------------|--------|
| 缩进 | 可选（用于美观） | **必须**（语法要求）|
| 变量声明 | const/let/var | 直接赋值 |
| 字符串 | 单引号/双引号 | 单引号/双引号（习惯单引号）|
| 数组/列表 | 只有数组 | 列表（可变）+ 元组（不可变）|
| 对象/字典 | 对象 | 字典 |
| 函数 | function/箭头函数 | def |
| 类 | class | class（语法略不同）|

### 3. 避坑指南

⚠️ **常见错误**：

```python
# ❌ 错误：缩进不一致
def hello():
  print("Hello")
    print("World")  # 缩进错误！

# ✅ 正确
def hello():
    print("Hello")
    print("World")

# ❌ 错误：可变默认参数
def add_item(item, items=[]):
    items.append(item)
    return items

# ✅ 正确
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

## 🎯 本阶段完成标准

完成以下任务即可进入下一阶段：

1. ✅ 独立完成至少 2 个项目
2. ✅ 完成 20+ 个练习题
3. ✅ 能够用 Python 解决日常工作中的小问题
4. ✅ 理解 Python 的编程哲学（The Zen of Python）

```python
import this  # 运行看看 Python 之禅
```

## 📝 学习建议

- **每天坚持 2-3 小时**
- **边学边练**：看完一个知识点立即动手写代码
- **对比学习**：充分利用你的 JavaScript 背景
- **记笔记**：在 `learning-notes/` 目录记录学习心得
- **不求完美**：先完成，再完美

## 下一步

完成本阶段学习后，进入 `phase2-data-analysis/` 开始数据分析之旅！🚀
