# 第三阶段：网络爬虫

> 学习时间：1-2 个月  
> 每日投入：2-3 小时

## 🎯 学习目标

- ✅ 掌握 HTTP 请求和响应机制
- ✅ 熟练使用 Requests 和 BeautifulSoup
- ✅ 理解反爬虫机制和应对策略
- ✅ 掌握异步爬虫提升效率
- ✅ 完成 3-5 个爬虫项目

## 📚 学习内容

### 基础爬虫技术

#### Requests（HTTP 请求）
- GET/POST 请求
- 请求头设置（User-Agent、Cookie）
- Session 管理
- 超时和重试

#### BeautifulSoup（HTML 解析）
- CSS 选择器
- find() 和 find_all()
- 数据提取和清洗

#### Selenium（浏览器自动化）
- 模拟浏览器操作
- 处理动态加载页面
- 等待元素加载

### 高级爬虫技术

#### 反爬虫应对
- User-Agent 池
- 代理 IP 池
- 请求频率控制
- Cookie 和 Session 管理

#### 异步爬虫
- aiohttp 异步请求
- asyncio 并发控制
- 性能优化

#### Scrapy 框架
- Scrapy 项目结构
- Spider 编写
- Pipeline 数据处理
- Middleware 中间件

## 🚀 项目列表

### 项目 5：豆瓣电影 Top250 爬虫 ⭐⭐

**难度**：中级  
**学习要点**：Requests + BeautifulSoup + 数据存储

```bash
cd project5-douban-scraper
python main.py
```

**功能**：
- 爬取豆瓣 Top250 电影信息
- 数据清洗和存储
- 导出为 CSV/JSON

### 项目 6：电商价格监控 ⭐⭐⭐

**难度**：中高级  
**学习要点**：异步爬虫 + 定时任务 + 价格对比

```bash
cd project6-price-monitor
python main.py
```

### 项目 7：新闻聚合爬虫 ⭐⭐⭐

**难度**：高级  
**学习要点**：Scrapy 框架 + 分布式爬取

## ⚠️ 爬虫注意事项

### 法律和道德规范

1. **遵守 robots.txt**：尊重网站的爬虫协议
2. **控制爬取频率**：避免对服务器造成压力
3. **不爬取个人隐私**：不采集用户敏感信息
4. **商业使用需授权**：商业用途需获得网站许可

### 礼貌爬虫原则

```python
import time
import requests

# 1. 设置合理的 User-Agent
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# 2. 控制请求频率
for url in urls:
    response = requests.get(url, headers=headers)
    # 处理数据...
    time.sleep(1)  # 每次请求间隔 1 秒

# 3. 处理异常
try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")
```

## 📖 学习资源

### 官方文档
- [Requests 文档](https://requests.readthedocs.io/)
- [BeautifulSoup 文档](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Scrapy 文档](https://docs.scrapy.org/)

### 推荐教程
- 《Python 网络爬虫实战》
- [Scrapy 入门教程](https://docs.scrapy.org/en/latest/intro/tutorial.html)

## ✅ 学习检查清单

### 基础技能
- [ ] 理解 HTTP 请求和响应
- [ ] 掌握 Requests 库的基本用法
- [ ] 会使用 BeautifulSoup 解析 HTML
- [ ] 了解 CSS 选择器和 XPath
- [ ] 掌握数据清洗和存储

### 进阶技能
- [ ] 理解反爬虫机制
- [ ] 会设置请求头和 Cookie
- [ ] 掌握代理 IP 的使用
- [ ] 理解异步爬虫原理
- [ ] 会使用 Scrapy 框架

## 🎯 本阶段完成标准

1. ✅ 独立完成至少 2 个爬虫项目
2. ✅ 能够处理常见的反爬虫机制
3. ✅ 理解异步爬虫的优势
4. ✅ 掌握数据存储和清洗
5. ✅ 了解爬虫的法律和道德规范

## 下一步

完成本阶段学习后，进入 `phase4-advanced/` 学习高级应用！🚀
