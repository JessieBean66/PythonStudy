# Python 学习项目仓库

> 从前端到 Python 数据分析的完整学习路径

## 📚 项目结构

```
python/
├── phase1-basics/          # 第一阶段：Python 基础（1-2 个月）
├── phase2-data-analysis/   # 第二阶段：数据分析（2-4 个月）
├── phase3-web-scraping/    # 第三阶段：网络爬虫
├── phase4-advanced/        # 第四阶段：高级应用
├── learning-notes/         # 学习笔记
├── requirements.txt        # 依赖管理
└── README.md              # 本文件
```

## 🚀 快速开始

### 1. 安装 Python

确保安装了 Python 3.11 或更高版本：

```bash
python --version  # 应该显示 Python 3.11.x 或更高
```

### 2. 创建虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 安装依赖

```bash
# 基础阶段
pip install -r phase1-basics/requirements.txt

# 后续阶段根据需要安装
pip install -r phase2-data-analysis/requirements.txt
pip install -r phase3-web-scraping/requirements.txt
```

## 📖 学习路径

### 第一阶段：Python 基础（1-2 个月）

**目标**：掌握 Python 语法，理解与 JavaScript 的差异

**项目**：
- ✅ 项目 1：文件批量重命名工具
- ✅ 项目 2：JSON 数据处理工具

**学习要点**：
- [ ] 基础语法：变量、数据类型、运算符
- [ ] 控制流：if/elif/else、for/while
- [ ] 函数和模块
- [ ] 面向对象编程
- [ ] 文件操作

📂 进入目录：`phase1-basics/`

### 第二阶段：数据分析（2-4 个月）

**目标**：掌握 NumPy、Pandas、Matplotlib

**项目**：
- ✅ 项目 3：电商数据分析
- ✅ 项目 4：股票数据可视化

**学习要点**：
- [ ] NumPy 数组操作
- [ ] Pandas 数据处理
- [ ] 数据清洗与分析
- [ ] Matplotlib/Seaborn 可视化
- [ ] Plotly 交互式图表

📂 进入目录：`phase2-data-analysis/`

### 第三阶段：网络爬虫（1 个月）

**目标**：掌握网络爬虫技术

**项目**：
- ✅ 项目 5：豆瓣电影 Top250 爬虫
- ✅ 项目 6：电商价格监控

**学习要点**：
- [ ] Requests HTTP 请求
- [ ] BeautifulSoup HTML 解析
- [ ] Selenium 浏览器自动化
- [ ] 异步爬虫 aiohttp

📂 进入目录：`phase3-web-scraping/`

### 第四阶段：高级应用（2 个月）

**目标**：综合应用，构建完整系统

**项目**：
- ✅ 项目 7：自动化数据报表系统
- ✅ 项目 8：综合数据分析平台

**学习要点**：
- [ ] 数据库操作（SQLAlchemy）
- [ ] 任务调度（APScheduler）
- [ ] 性能优化
- [ ] 项目部署

📂 进入目录：`phase4-advanced/`

## 💡 学习建议

### 每日学习计划（2-3 小时）

- **1 小时**：理论学习（视频/书籍/文档）
- **1 小时**：代码实践（跟着教程敲代码）
- **30 分钟**：项目推进（逐步完成阶段性项目）
- **30 分钟**：复盘总结（写学习笔记、整理代码）

### 前端开发者优势

作为前端开发者，您已经具备：
- ✅ 编程思维和逻辑能力
- ✅ 异步编程概念（Promise/async）
- ✅ 数组操作（map/filter/reduce）
- ✅ 模块化开发经验

这些知识可以直接迁移到 Python！

### JavaScript vs Python 对比

| JavaScript | Python | 说明 |
|------------|--------|------|
| `const arr = [1,2,3]` | `arr = [1, 2, 3]` | 列表定义 |
| `arr.map(x => x*2)` | `[x*2 for x in arr]` | 列表推导式 |
| `async/await` | `async/await` | 异步语法相似 |
| `null/undefined` | `None` | 空值 |
| `true/false` | `True/False` | 布尔值（注意大小写）|

## 📚 推荐资源

### 官方文档
- [Python 官方文档（中文）](https://docs.python.org/zh-cn/3/)
- [Pandas 官方文档](https://pandas.pydata.org/docs/)
- [Matplotlib 官方文档](https://matplotlib.org/stable/index.html)

### 在线平台
- [Kaggle](https://www.kaggle.com/) - 数据集 + 竞赛
- [Real Python](https://realpython.com/) - 高质量教程
- [LeetCode](https://leetcode.cn/) - 算法练习

### 书籍推荐
1. 《Python 编程快速上手》 - 入门首选
2. 《利用 Python 进行数据分析》 - Pandas 官方作者
3. 《流畅的 Python》 - 进阶必读

## 🎯 学习检验标准

- **入门**：能独立写脚本处理日常任务
- **进阶**：能爬取数据并完成分析可视化
- **高级**：能构建完整的数据分析系统
- **专家**：能设计数据架构，带领团队

## 📝 学习笔记

建议在 `learning-notes/` 目录下记录学习笔记：

```bash
learning-notes/
├── week01-python-basics.md
├── week02-oop.md
├── week03-numpy-pandas.md
└── ...
```

## 🤝 获取帮助

- 遇到问题先查看项目中的 `README.md` 和代码注释
- 参考 `AGENTS.md` 中的编码规范和最佳实践
- 善用 AI 助手（GitHub Copilot、ChatGPT）
- 加入 Python 社区：Stack Overflow、知乎、GitHub

## 🎉 开始学习

现在就开始你的 Python 学习之旅吧！

```bash
cd phase1-basics
python project1-file-rename/main.py
```

祝学习愉快！💪
