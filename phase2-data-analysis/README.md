# 第二阶段：数据分析

> 学习时间：2-4 个月  
> 每日投入：2-3 小时

## 🎯 学习目标

- ✅ 掌握数据分析三件套：NumPy、Pandas、Matplotlib
- ✅ 能够独立完成数据清洗、分析、可视化
- ✅ 理解数据分析的完整流程
- ✅ 完成 3-5 个数据分析项目

## 📚 学习内容

### Month 3: 数据处理基础

#### NumPy（数组计算）
- ndarray 数组操作
- 数组运算、切片、索引
- 统计函数（mean、std、sum）
- 数组变形、合并、分割

#### Pandas（数据处理核心）
- DataFrame 和 Series
- 数据读取：CSV、Excel、JSON
- 数据清洗：缺失值、重复值、异常值
- 数据筛选：条件过滤、loc/iloc
- 数据分组：groupby()
- 数据合并：merge()、concat()

### Month 4: 数据可视化

#### Matplotlib（基础绘图）
- 折线图、柱状图、散点图、饼图
- 图表美化：标题、标签、图例
- 子图布局

#### Seaborn（高级可视化）
- 统计图表：箱线图、热力图
- 分布图、关系图

#### Plotly（交互式可视化）
- 交互式图表（前端开发者的最爱！）
- Dashboard 构建

## 🚀 项目列表

### 项目 3：电商数据分析 ⭐⭐

**难度**：中级  
**学习要点**：Pandas 数据处理、数据清洗、统计分析

```bash
cd project3-ecommerce-analysis
python main.py
```

**分析内容**：
- 销售趋势分析
- 用户行为分析
- 商品热度排名
- 地区销售分布

### 项目 4：股票数据可视化 ⭐⭐

**难度**：中级  
**学习要点**：时间序列分析、数据可视化

```bash
cd project4-stock-visualization
python main.py
```

**功能**：
- 股价走势图
- 移动平均线
- 成交量分析
- 交互式图表

### 项目 5：COVID-19 数据分析 ⭐⭐⭐

**难度**：中高级  
**学习要点**：地图可视化、时间序列

```bash
cd project5-covid-analysis
python main.py
```

## 📖 学习资源

### 官方文档
- [NumPy 官方文档](https://numpy.org/doc/)
- [Pandas 官方文档](https://pandas.pydata.org/docs/)
- [10 Minutes to Pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Matplotlib 官方文档](https://matplotlib.org/)

### 推荐课程
- [Kaggle Learn - Pandas](https://www.kaggle.com/learn/pandas)
- [DataCamp - Data Manipulation with pandas](https://www.datacamp.com/)

### 数据集来源
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/index.php)
- [国家统计局](http://www.stats.gov.cn/)

## ✅ 学习检查清单

### NumPy
- [ ] 理解 ndarray 和普通列表的区别
- [ ] 掌握数组创建方法（zeros、ones、arange、linspace）
- [ ] 熟练使用数组索引和切片
- [ ] 掌握数组运算（广播机制）
- [ ] 会使用常用统计函数

### Pandas
- [ ] 理解 Series 和 DataFrame 数据结构
- [ ] 掌握数据读取和导出
- [ ] 熟练进行数据清洗
- [ ] 掌握 loc 和 iloc 选择数据
- [ ] 会使用 groupby 分组统计
- [ ] 理解 merge 和 concat 的区别
- [ ] 掌握时间序列处理

### 数据可视化
- [ ] 会绘制基础图表（折线、柱状、散点）
- [ ] 掌握图表美化技巧
- [ ] 会使用子图布局
- [ ] 了解 Seaborn 常用图表
- [ ] 会制作交互式图表（Plotly）

## 💡 学习技巧

### 1. Pandas 类比 JS/SQL

```javascript
// JavaScript - Array 操作
const filtered = data.filter(x => x.age > 25);
const mapped = data.map(x => x.name);
const grouped = data.reduce((acc, x) => {
  acc[x.category] = acc[x.category] || [];
  acc[x.category].push(x);
  return acc;
}, {});
```

```python
# Pandas - 更强大！
import pandas as pd

df = pd.DataFrame(data)

# 筛选
filtered = df[df['age'] > 25]

# 选择列
names = df['name']

# 分组
grouped = df.groupby('category')
```

```sql
-- SQL
SELECT category, AVG(price) as avg_price
FROM products
WHERE price > 100
GROUP BY category
ORDER BY avg_price DESC;
```

```python
# Pandas - 类似 SQL 语法
result = (df[df['price'] > 100]
          .groupby('category')['price']
          .mean()
          .sort_values(ascending=False))
```

### 2. 数据分析流程

```mermaid
graph LR
    A[数据获取] --> B[数据清洗]
    B --> C[数据探索]
    C --> D[数据分析]
    D --> E[数据可视化]
    E --> F[结论报告]
```

### 3. 常用 Pandas 操作速查

```python
import pandas as pd

# 1. 读取数据
df = pd.read_csv('data.csv')
df = pd.read_excel('data.xlsx')
df = pd.read_json('data.json')

# 2. 快速查看
df.head()          # 前5行
df.tail()          # 后5行
df.info()          # 数据信息
df.describe()      # 统计描述

# 3. 数据清洗
df.dropna()        # 删除缺失值
df.fillna(0)       # 填充缺失值
df.drop_duplicates()  # 删除重复值

# 4. 数据筛选
df[df['age'] > 25]  # 条件筛选
df.loc[0:5, ['name', 'age']]  # 按标签选择
df.iloc[0:5, 0:2]   # 按位置选择

# 5. 数据分组
df.groupby('category')['price'].mean()  # 分组统计

# 6. 数据排序
df.sort_values('age', ascending=False)

# 7. 新增列
df['total'] = df['price'] * df['quantity']

# 8. 导出数据
df.to_csv('output.csv', index=False)
```

## 🎯 本阶段完成标准

完成以下任务即可进入下一阶段：

1. ✅ 独立完成至少 2 个数据分析项目
2. ✅ 能够处理真实数据集（包含缺失值、异常值）
3. ✅ 能够用 Pandas 进行复杂的数据操作
4. ✅ 能够制作专业的数据可视化图表
5. ✅ 理解数据分析的完整流程

## 📝 学习建议

- **每天坚持练习**：数据分析是个熟练活
- **使用真实数据**：从 Kaggle 下载数据集
- **参考他人代码**：Kaggle Notebooks 有很多优秀案例
- **记录学习笔记**：整理常用的代码片段
- **可视化很重要**：好的图表胜过千言万语

## 下一步

完成本阶段学习后，进入 `phase3-web-scraping/` 学习爬虫技术！🚀
