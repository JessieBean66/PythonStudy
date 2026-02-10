# 🚀 Python 学习快速开始指南

欢迎来到 Python 学习之旅！这份指南将帮助你快速上手。

## 📋 开始前的准备

### 1. 安装 Python

**Windows:**
```powershell
# 检查是否已安装
python --version

# 如果未安装，访问官网下载:
# https://www.python.org/downloads/
# 选择 Python 3.11 或更高版本
# ⚠️ 安装时务必勾选 "Add Python to PATH"
```

**推荐使用 Python 3.11+** - 性能更好，错误提示更清晰

### 2. 设置虚拟环境（重要！）

虚拟环境可以隔离项目依赖，避免冲突：

```powershell
# 在项目根目录创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# 激活后，命令行前会显示 (venv)
```

### 3. 安装依赖

```powershell
# 先安装基础工具
pip install --upgrade pip

# 根据学习阶段安装依赖

# 第一阶段：Python 基础（无需额外依赖）
pip install jupyter  # 可选：用于交互式学习

# 第二阶段：数据分析
pip install -r phase2-data-analysis/requirements.txt

# 第三阶段：爬虫
pip install requests beautifulsoup4 lxml

# 或者一次性安装所有依赖（不推荐新手）
pip install -r requirements.txt
```

## 📚 学习路径

### 第 1-2 个月：Python 基础

```powershell
# 进入第一阶段目录
cd phase1-basics

# 阅读学习指南
# 查看 README.md

# 运行第一个项目
cd project1-file-rename
python create_test_files.py  # 创建测试文件
python main.py --directory test_files --pattern "old" --replacement "new" --dry-run

# 学习 JS vs Python 对照表
# 打开 js-vs-python-cheatsheet.md
```

**学习重点**：
- ✅ Python 基础语法（对比 JavaScript）
- ✅ 数据结构（列表、字典、集合）
- ✅ 函数和类
- ✅ 文件操作

**完成标志**：能独立完成 2 个小项目

### 第 3-4 个月：数据分析

```powershell
# 进入第二阶段目录
cd phase2-data-analysis

# 安装依赖
pip install -r requirements.txt

# 运行电商数据分析项目
cd project3-ecommerce-analysis
python main.py
# 程序会自动生成示例数据并进行分析
```

**学习重点**：
- ✅ NumPy 数组操作
- ✅ Pandas 数据处理
- ✅ Matplotlib/Plotly 可视化

**推荐使用 Jupyter Notebook**：
```powershell
# 安装 Jupyter
pip install jupyter

# 启动 Jupyter
jupyter notebook

# 浏览器会自动打开，可以创建 .ipynb 文件进行交互式学习
```

### 第 5 个月：网络爬虫

```powershell
# 进入第三阶段目录
cd phase3-web-scraping

# 运行豆瓣爬虫项目
cd project5-douban-scraper
python main.py

# ⚠️ 注意：爬虫需要网络连接，请遵守网站服务条款
```

**学习重点**：
- ✅ HTTP 请求（Requests）
- ✅ HTML 解析（BeautifulSoup）
- ✅ 反爬虫应对
- ✅ 异步爬虫

### 第 6+ 个月：高级应用

```powershell
# 进入第四阶段目录
cd phase4-advanced

# 学习数据库、Web 开发、任务调度等
```

## 💡 学习建议

### 每日学习计划（2-3 小时）

```
09:00 - 10:00  理论学习（视频/书籍/文档）
10:00 - 11:00  代码实践（跟着教程敲代码）
11:00 - 11:30  项目推进（完成阶段性项目）
11:30 - 12:00  复盘总结（写学习笔记）
```

### 学习技巧

1. **对比学习法**（利用 JS 背景）
   ```javascript
   // JavaScript
   const doubled = numbers.map(x => x * 2);
   ```
   ```python
   # Python - 更简洁
   doubled = [x * 2 for x in numbers]
   ```

2. **边学边做**
   - 不要只看不动手
   - 每个知识点都要亲自敲代码验证
   - 修改示例代码，观察结果

3. **利用 AI 助手**
   - GitHub Copilot（强烈推荐！）
   - 遇到问题先思考，再查资料，再问 AI

4. **参考 AGENTS.md**
   - 项目中有完整的 Python 编码规范
   - 包含最佳实践和常见错误提醒

5. **记录学习笔记**
   ```powershell
   # 在 learning-notes/ 目录下记录笔记
   cd learning-notes
   # 创建你的第一篇笔记
   ```

## 🔧 常用命令速查

```powershell
# Python 相关
python --version          # 查看 Python 版本
pip list                  # 查看已安装的包
pip install package_name  # 安装包
pip uninstall package_name# 卸载包

# 虚拟环境
python -m venv venv      # 创建虚拟环境
venv\Scripts\activate    # 激活虚拟环境 (Windows)
deactivate               # 退出虚拟环境

# 运行 Python 文件
python script.py         # 运行脚本

# 交互式 Python
python                   # 进入交互式环境
exit()                   # 退出交互式环境

# Jupyter
jupyter notebook         # 启动 Jupyter
```

## 📖 推荐资源

### 官方文档
- [Python 官方教程（中文）](https://docs.python.org/zh-cn/3/tutorial/)
- [Pandas 文档](https://pandas.pydata.org/docs/)

### 在线平台
- [Kaggle](https://www.kaggle.com/) - 数据分析实战
- [LeetCode](https://leetcode.cn/) - 算法练习
- [Real Python](https://realpython.com/) - 高质量教程

### 书籍
- 《Python 编程快速上手》 - 入门首选
- 《流畅的 Python》 - 进阶必读
- 《利用 Python 进行数据分析》 - 数据分析

## ❓ 常见问题

### Q: pip 安装很慢怎么办？
```powershell
# 使用国内镜像
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple package_name

# 或者永久设置
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q: 遇到编码问题怎么办？
```python
# 读写文件时明确指定编码
with open('file.txt', 'r', encoding='utf-8') as f:
    content = f.read()
```

### Q: 忘记激活虚拟环境怎么办？
```powershell
# 检查是否在虚拟环境中
pip -V  # 查看 pip 路径，应该在 venv 目录下

# 如果不在，重新激活
venv\Scripts\activate
```

## 🎯 第一周任务清单

- [ ] 安装 Python 3.11+
- [ ] 创建并激活虚拟环境
- [ ] 安装 Jupyter Notebook
- [ ] 阅读 `js-vs-python-cheatsheet.md`
- [ ] 完成项目 1：文件重命名工具
- [ ] 完成项目 2：JSON 数据处理工具
- [ ] 在 `learning-notes/` 中创建第一篇笔记

## 🎉 开始学习吧！

```powershell
# 激活虚拟环境
venv\Scripts\activate

# 进入第一阶段
cd phase1-basics

# 开始你的 Python 之旅！
```

有任何问题，都可以参考：
- 📖 各阶段的 README.md
- 📝 AGENTS.md（编码规范）
- 🔍 Google / Stack Overflow / GitHub

**祝学习愉快！加油！💪**
