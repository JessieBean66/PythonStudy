# 学习笔记

这个目录用于记录你的 Python 学习笔记。

## 📝 建议的笔记结构

### 按周记录

```
learning-notes/
├── week01-python-basics.md
├── week02-oop.md
├── week03-numpy-pandas.md
├── week04-data-visualization.md
├── week05-web-scraping.md
└── ...
```

### 按主题记录

```
learning-notes/
├── python-syntax.md          # Python 语法笔记
├── pandas-cookbook.md        # Pandas 实用技巧
├── scraping-tricks.md        # 爬虫技巧
├── common-errors.md          # 常见错误和解决方案
├── code-snippets/            # 代码片段
│   ├── data-processing.py
│   ├── web-scraping.py
│   └── visualization.py
└── projects-summary.md       # 项目总结
```

## 💡 笔记建议

### 1. 记录学习进度

```markdown
# Week 1: Python 基础

## 学习时间
- 2024-01-01 至 2024-01-07
- 每天学习 2-3 小时

## 学习内容
- ✅ Python 基础语法
- ✅ 数据类型和运算符
- ✅ 控制流（if/for/while）
- ✅ 函数定义和调用

## 重点难点
- 列表推导式理解花了一些时间
- 装饰器概念还需要深入

## 练习项目
- 完成了文件重命名工具
- 代码行数：约 150 行

## 下周计划
- 学习面向对象编程
- 完成 JSON 数据处理项目
```

### 2. 记录遇到的问题

```markdown
## 问题：列表作为默认参数的坑

### 错误代码
\`\`\`python
def add_item(item, items=[]):
    items.append(item)
    return items
\`\`\`

### 问题说明
每次调用函数时，列表会累积之前的结果。

### 解决方案
\`\`\`python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
\`\`\`

### 学到的知识
- 可变对象作为默认参数是危险的
- 默认参数在函数定义时只创建一次
```

### 3. 记录实用代码片段

```markdown
## Pandas 常用操作

### 读取 CSV 并快速查看
\`\`\`python
import pandas as pd

df = pd.read_csv('data.csv')
print(df.head())
print(df.info())
print(df.describe())
\`\`\`

### 数据清洗
\`\`\`python
# 删除缺失值
df = df.dropna()

# 填充缺失值
df['age'] = df['age'].fillna(df['age'].mean())

# 删除重复值
df = df.drop_duplicates()
\`\`\`
```

### 4. 项目复盘

```markdown
## 项目：电商数据分析

### 项目时间
2024-02-01 至 2024-02-07

### 技术栈
- Pandas
- Matplotlib
- Seaborn

### 遇到的挑战
1. 数据清洗花费时间最多
2. 图表美化需要多次调整
3. 内存占用过大

### 解决方案
1. 使用 Pandas 的链式操作提高效率
2. 学习了 Matplotlib 的样式设置
3. 使用 chunk 读取大文件

### 收获
- 熟练掌握了 Pandas 的 groupby
- 学会了制作专业的可视化图表
- 理解了数据分析的完整流程

### 改进方向
- 代码可以更模块化
- 需要添加更多注释
- 可以优化性能
```

## 📚 推荐的学习笔记工具

- **Markdown 编辑器**：Typora、VS Code
- **Jupyter Notebook**：最适合数据分析学习
- **Notion/语雀**：在线笔记，方便同步
- **GitHub**：用 Git 管理笔记，培养版本控制习惯

## 🎯 记笔记的好处

1. **巩固知识**：写下来能加深理解
2. **快速复习**：遇到问题可以查阅笔记
3. **追踪进度**：看到自己的成长
4. **分享交流**：可以帮助其他学习者
5. **面试准备**：笔记是最好的复习材料

## 开始记录吧！

从今天开始，记录你的 Python 学习之旅！✍️
