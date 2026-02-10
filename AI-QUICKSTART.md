# 🚀 AI 学习快速开始指南

> 从零开始的 AI/机器学习之旅

## 📋 开始前的准备

### 1. 环境准备

```powershell
# 检查 Python 版本（需要 3.9+）
python --version

# 创建 AI 专用虚拟环境
python -m venv venv_ai
venv_ai\Scripts\activate  # Windows

# 升级 pip
python -m pip install --upgrade pip
```

### 2. 安装核心库

```powershell
# 第一阶段：基础库
pip install numpy pandas matplotlib seaborn jupyter

# 第二阶段：机器学习
pip install scikit-learn

# 第三阶段：深度学习
pip install tensorflow  # 或者 pip install torch torchvision

# 可选：GPU 加速（如果有 NVIDIA 显卡）
# pip install tensorflow-gpu
```

## 🎯 第一周学习计划

### Day 1-2: Python 基础复习

```powershell
# 复用已创建的内容
cd phase1-basics
# 快速过一遍 js-vs-python-cheatsheet.md

# 重点关注：NumPy 数组操作
```

**必学 NumPy 操作**：

```python
import numpy as np

# 创建数组
arr = np.array([1, 2, 3, 4, 5])
matrix = np.array([[1, 2, 3], [4, 5, 6]])

# 数组运算（向量化！）
arr * 2  # [2, 4, 6, 8, 10]
arr + 10  # [11, 12, 13, 14, 15]

# 矩阵运算（机器学习的核心！）
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
C = np.dot(A, B)  # 矩阵乘法

# 统计函数
np.mean(arr)  # 平均值
np.std(arr)   # 标准差
np.max(arr)   # 最大值
```

### Day 3-4: 数据处理（Pandas）

```python
import pandas as pd

# 创建 DataFrame
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'score': [85, 90, 95]
})

# 基本操作
df.head()       # 查看前几行
df.describe()   # 统计描述
df['age'].mean()  # 计算平均年龄

# 数据筛选
df[df['age'] > 27]  # 年龄大于 27 的行

# 分组统计
df.groupby('name')['score'].mean()
```

### Day 5-7: 第一个机器学习项目

**目标**：用线性回归预测房价

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# 1. 准备数据（示例：房屋面积 vs 价格）
data = {
    'area': [50, 60, 70, 80, 90, 100, 110, 120],  # 平方米
    'price': [150, 180, 210, 240, 270, 300, 330, 360]  # 万元
}
df = pd.DataFrame(data)

# 2. 准备训练数据
X = df[['area']].values  # 特征
y = df['price'].values   # 目标

# 3. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. 创建并训练模型
model = LinearRegression()
model.fit(X_train, y_train)

# 5. 进行预测
y_pred = model.predict(X_test)

# 6. 评估模型
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"均方误差 (MSE): {mse:.2f}")
print(f"R² 得分: {r2:.2f}")
print(f"模型参数: y = {model.coef_[0]:.2f}x + {model.intercept_:.2f}")

# 7. 可视化结果
plt.scatter(X, y, color='blue', label='实际数据')
plt.plot(X, model.predict(X), color='red', label='预测线')
plt.xlabel('面积 (平方米)')
plt.ylabel('价格 (万元)')
plt.legend()
plt.title('房价预测')
plt.show()

# 8. 预测新数据
new_area = np.array([[75]])
predicted_price = model.predict(new_area)
print(f"预测 75 平方米的房价: {predicted_price[0]:.2f} 万元")
```

**运行结果分析**：
- MSE：均方误差，越小越好
- R²：决定系数，越接近 1 越好（0-1 之间）
- 模型参数：斜率和截距

## 🎓 第二周学习计划

### 学习经典数据集

```python
from sklearn.datasets import load_iris, load_boston, load_digits

# 鸢尾花数据集（分类）
iris = load_iris()
X, y = iris.data, iris.target
print(f"特征: {iris.feature_names}")
print(f"类别: {iris.target_names}")

# 数字识别数据集
digits = load_digits()
print(f"图像形状: {digits.images.shape}")  # (1797, 8, 8)
```

### 实践项目：鸢尾花分类

```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# 1. 加载数据
iris = load_iris()
X, y = iris.data, iris.target

# 2. 划分数据集
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 3. 训练分类模型
clf = LogisticRegression(max_iter=200)
clf.fit(X_train, y_train)

# 4. 预测和评估
y_pred = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"准确率: {accuracy:.2f}")
print("\n分类报告:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# 5. 预测新样本
new_sample = [[5.1, 3.5, 1.4, 0.2]]  # 新的花朵数据
prediction = clf.predict(new_sample)
print(f"预测类别: {iris.target_names[prediction[0]]}")
```

## 📚 推荐学习资源（第一个月）

### 在线课程（选一个坚持学完）

1. **吴恩达机器学习课程**（强烈推荐！）
   - [Coursera](https://www.coursera.org/learn/machine-learning)
   - 中文字幕
   - 理论 + 实践

2. **Fast.ai - Practical Deep Learning**
   - [官网](https://www.fast.ai/)
   - 从实践出发
   - 适合工程师

3. **李宏毅机器学习（中文）**
   - [YouTube](https://www.youtube.com/playlist?list=PLJV_el3uVTsPy9oCRY30oBPNLCo89yu49)
   - 台大教授
   - 讲解清晰

### 书籍推荐

1. **《Python 机器学习基础教程》**
   - 作者：Andreas C. Müller
   - 适合入门
   - Scikit-learn 官方推荐

2. **《动手学深度学习》**
   - 李沐团队
   - [在线免费](https://zh.d2l.ai/)
   - 代码实践为主

### 每日学习安排（2-3 小时）

```
09:00 - 10:00  │ 观看教学视频/阅读教程
10:00 - 11:00  │ 跟着教程敲代码
11:00 - 11:30  │ 做练习题/小项目
11:30 - 12:00  │ 总结笔记
```

## 🛠️ 实用工具

### Google Colab（强烈推荐！）

**优势**：
- ✅ 免费 GPU/TPU
- ✅ 无需安装环境
- ✅ 随时随地学习

**如何使用**：
1. 访问 [colab.research.google.com](https://colab.research.google.com)
2. 新建笔记本
3. 开始编码！

```python
# 在 Colab 中检查 GPU
import tensorflow as tf
print("GPU 可用:", tf.test.is_gpu_available())

# 安装额外的库
!pip install scikit-learn
```

### Kaggle Notebooks

- 免费 GPU
- 大量数据集
- 学习他人代码

### Jupyter Lab（本地）

```bash
pip install jupyterlab
jupyter lab
```

## 📊 学习检查清单（第一个月）

### Week 1
- [ ] 熟悉 NumPy 数组操作
- [ ] 掌握 Pandas 数据处理
- [ ] 完成第一个线性回归项目

### Week 2
- [ ] 理解分类和回归的区别
- [ ] 完成鸢尾花分类项目
- [ ] 学会数据可视化

### Week 3
- [ ] 学习决策树算法
- [ ] 理解过拟合和欠拟合
- [ ] 掌握交叉验证

### Week 4
- [ ] 学习集成学习（随机森林）
- [ ] 完成 Kaggle 入门竞赛
- [ ] 总结第一个月学习

## 💡 学习技巧

### 1. 动手实践最重要

❌ 只看视频/书籍
✅ 看完立即动手写代码

### 2. 理解原理，不要死记硬背

```python
# 不要只记 API，要理解背后的原理

# 线性回归的本质是什么？
# → 找一条直线，使得预测值和真实值的误差最小

# 如何衡量误差？
# → 均方误差 (MSE) = 平均((预测值 - 真实值)²)

# 如何找到最佳参数？
# → 梯度下降：沿着误差减小的方向调整参数
```

### 3. 可视化帮助理解

```python
# 可视化决策边界
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def plot_decision_boundary(model, X, y):
    # 创建网格
    h = 0.02
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                         np.arange(y_min, y_max, h))
    
    # 预测
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    
    # 绘图
    plt.contourf(xx, yy, Z, alpha=0.8, cmap=ListedColormap(['#FFAAAA', '#AAFFAA', '#AAAAFF']))
    plt.scatter(X[:, 0], X[:, 1], c=y, edgecolors='k', cmap=ListedColormap(['#FF0000', '#00FF00', '#0000FF']))
    plt.show()
```

### 4. 参加 Kaggle 竞赛

**入门竞赛推荐**：
- Titanic（泰坦尼克号生存预测）
- House Prices（房价预测）
- Digit Recognizer（手写数字识别）

### 5. 记录学习笔记

```powershell
# 在 learning-notes/ 目录创建笔记
cd learning-notes

# 记录每天的学习内容
# - 学到了什么
# - 遇到了什么问题
# - 如何解决的
```

## 🎯 第一个月目标

**完成这些，你就成功入门了**：

1. ✅ 熟练使用 NumPy 和 Pandas
2. ✅ 理解机器学习的基本流程
3. ✅ 完成 3 个小项目（回归、分类、聚类）
4. ✅ 提交第一个 Kaggle 竞赛
5. ✅ 开始阅读《机器学习》相关书籍

## 🚀 开始行动

```powershell
# 1. 激活虚拟环境
venv_ai\Scripts\activate

# 2. 启动 Jupyter
jupyter lab

# 3. 创建第一个笔记本
# File → New → Notebook

# 4. 开始你的第一行 ML 代码
import numpy as np
print("Hello, Machine Learning!")
```

## 💪 激励语

> "每个 AI 大牛都是从 print('Hello World') 开始的。"
>
> "第一个模型准确率 50%？恭喜你，你已经开始了！"
>
> "坚持每天 2-3 小时，12 个月后你会感谢现在的自己。"

**现在就开始吧！不要等到"准备好"才开始，边学边做！** 🚀

---

📖 **更多详细内容请查看**：[AI-LEARNING-PATH.md](AI-LEARNING-PATH.md)
