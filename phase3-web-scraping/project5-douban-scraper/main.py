"""
豆瓣电影 Top250 爬虫

功能：
1. 爬取豆瓣 Top250 电影信息
2. 数据清洗和处理
3. 导出为 CSV 和 JSON 格式

学习要点：
- Requests HTTP 请求
- BeautifulSoup HTML 解析
- 数据提取和清洗
- 异常处理
- 礼貌爬虫

⚠️ 免责声明：
本代码仅用于学习目的，请遵守豆瓣的 robots.txt 和服务条款
不要频繁请求，避免对服务器造成压力

作者：Python 学习者
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from pathlib import Path
from typing import List, Dict
import json


class DoubanMovieScraper:
    """豆瓣电影爬虫"""
    
    def __init__(self):
        """初始化爬虫"""
        self.base_url = "https://movie.douban.com/top250"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        }
        self.movies: List[Dict] = []
    
    def fetch_page(self, page_num: int) -> str:
        """
        获取指定页面的 HTML 内容
        
        Args:
            page_num: 页码（从0开始，每页25部电影）
        
        Returns:
            HTML 内容
        """
        params = {'start': page_num * 25}
        
        try:
            print(f"正在爬取第 {page_num + 1} 页...")
            response = requests.get(
                self.base_url,
                headers=self.headers,
                params=params,
                timeout=10
            )
            response.raise_for_status()  # 检查 HTTP 错误
            response.encoding = 'utf-8'
            return response.text
            
        except requests.exceptions.RequestException as e:
            print(f"❌ 请求失败: {e}")
            return ""
    
    def parse_movie_info(self, html: str) -> List[Dict]:
        """
        解析页面中的电影信息
        
        Args:
            html: HTML 内容
        
        Returns:
            电影信息列表
        """
        soup = BeautifulSoup(html, 'html.parser')
        movies = []
        
        # 找到所有电影条目
        items = soup.find_all('div', class_='item')
        
        for item in items:
            try:
                # 排名
                rank = item.find('em').text.strip()
                
                # 电影信息区域
                info = item.find('div', class_='info')
                
                # 标题（中文名和原名）
                title_div = info.find('div', class_='hd')
                titles = title_div.find_all('span', class_='title')
                chinese_title = titles[0].text.strip()
                original_title = titles[1].text.strip(' /') if len(titles) > 1 else chinese_title
                
                # 其他名称
                other = title_div.find('span', class_='other')
                other_titles = other.text.strip(' /') if other else ''
                
                # 评分
                rating_div = info.find('div', class_='bd').find('div', class_='star')
                rating = rating_div.find('span', class_='rating_num').text.strip()
                
                # 评价人数
                rating_people = rating_div.find_all('span')[-1].text.strip()
                rating_people = rating_people.replace('人评价', '')
                
                # 电影详细信息（导演、演员、年份、国家、类型）
                bd_p = info.find('div', class_='bd').find('p', class_='')
                movie_info = bd_p.text.strip()
                
                # 一句话评价
                quote_span = info.find('p', class_='quote')
                quote = quote_span.find('span', class_='inq').text.strip() if quote_span else ''
                
                movie = {
                    '排名': int(rank),
                    '中文名': chinese_title,
                    '原名': original_title,
                    '其他名称': other_titles,
                    '评分': float(rating),
                    '评价人数': int(rating_people),
                    '详细信息': movie_info.replace('\n', ' ').replace('  ', ' '),
                    '一句话评价': quote
                }
                
                movies.append(movie)
                print(f"  ✓ {rank}. {chinese_title} - {rating}分")
                
            except Exception as e:
                print(f"  ❌ 解析电影信息失败: {e}")
                continue
        
        return movies
    
    def scrape_all(self, delay: float = 1.0):
        """
        爬取所有 Top250 电影
        
        Args:
            delay: 每次请求的延迟时间（秒），避免频繁请求
        """
        print("🎬 开始爬取豆瓣电影 Top250\n")
        print("⚠️ 请注意：")
        print("  1. 仅用于学习目的")
        print("  2. 遵守豆瓣服务条款")
        print("  3. 控制请求频率，做礼貌的爬虫\n")
        
        # Top250 共10页，每页25部电影
        for page in range(10):
            html = self.fetch_page(page)
            
            if html:
                movies = self.parse_movie_info(html)
                self.movies.extend(movies)
            
            # 延迟，避免请求过快
            if page < 9:  # 最后一页不需要延迟
                print(f"  ⏳ 等待 {delay} 秒...\n")
                time.sleep(delay)
        
        print(f"\n✅ 爬取完成！共获取 {len(self.movies)} 部电影信息")
    
    def save_to_csv(self, filename: str = 'douban_top250.csv'):
        """
        保存为 CSV 文件
        
        Args:
            filename: 输出文件名
        """
        if not self.movies:
            print("❌ 没有数据可保存")
            return
        
        output_path = Path('output')
        output_path.mkdir(exist_ok=True)
        
        filepath = output_path / filename
        df = pd.DataFrame(self.movies)
        df.to_csv(filepath, index=False, encoding='utf-8-sig')
        
        print(f"✅ CSV 文件已保存: {filepath}")
    
    def save_to_json(self, filename: str = 'douban_top250.json'):
        """
        保存为 JSON 文件
        
        Args:
            filename: 输出文件名
        """
        if not self.movies:
            print("❌ 没有数据可保存")
            return
        
        output_path = Path('output')
        output_path.mkdir(exist_ok=True)
        
        filepath = output_path / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=2)
        
        print(f"✅ JSON 文件已保存: {filepath}")
    
    def show_statistics(self):
        """显示统计信息"""
        if not self.movies:
            print("❌ 没有数据")
            return
        
        df = pd.DataFrame(self.movies)
        
        print("\n" + "="*60)
        print("📊 豆瓣电影 Top250 统计")
        print("="*60)
        
        print(f"\n基本信息:")
        print(f"  电影总数: {len(df)}")
        print(f"  平均评分: {df['评分'].mean():.2f}")
        print(f"  最高评分: {df['评分'].max()}")
        print(f"  最低评分: {df['评分'].min()}")
        print(f"  平均评价人数: {df['评价人数'].mean():.0f}")
        
        print(f"\n评分最高的5部电影:")
        top_5 = df.nlargest(5, '评分')[['排名', '中文名', '评分', '评价人数']]
        for _, movie in top_5.iterrows():
            print(f"  {movie['排名']:3d}. {movie['中文名']:30s} - {movie['评分']}分 ({movie['评价人数']}人评价)")
        
        print(f"\n最受欢迎的5部电影（评价人数最多）:")
        popular_5 = df.nlargest(5, '评价人数')[['排名', '中文名', '评分', '评价人数']]
        for _, movie in popular_5.iterrows():
            print(f"  {movie['排名']:3d}. {movie['中文名']:30s} - {movie['评分']}分 ({movie['评价人数']}人评价)")
        
        print("\n" + "="*60)


def main():
    """主函数"""
    # 创建爬虫实例
    scraper = DoubanMovieScraper()
    
    # 爬取所有电影
    scraper.scrape_all(delay=1.5)  # 每次请求间隔1.5秒
    
    # 显示统计信息
    scraper.show_statistics()
    
    # 保存数据
    scraper.save_to_csv()
    scraper.save_to_json()
    
    print("\n✅ 所有任务完成！")


if __name__ == '__main__':
    main()
