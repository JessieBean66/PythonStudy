"""
电商数据分析项目

功能：
1. 销售趋势分析
2. 用户行为分析  
3. 商品热度排名
4. 地区销售分布

学习要点：
- Pandas 数据处理
- 数据清洗和预处理
- 数据分组和聚合
- 基础可视化

作者：Python 学习者
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from pathlib import Path

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号


class EcommerceAnalyzer:
    """电商数据分析器"""
    
    def __init__(self, data_file: str):
        """
        初始化分析器
        
        Args:
            data_file: 数据文件路径
        """
        self.df = None
        self.load_data(data_file)
    
    def load_data(self, data_file: str):
        """加载数据"""
        try:
            self.df = pd.read_csv(data_file, encoding='utf-8')
            print(f"✅ 成功加载 {len(self.df)} 条订单数据")
            
            # 数据预处理
            self.preprocess_data()
            
        except FileNotFoundError:
            print(f"❌ 文件不存在: {data_file}")
            print("正在生成示例数据...")
            self.generate_sample_data()
    
    def preprocess_data(self):
        """数据预处理"""
        print("\n📊 开始数据预处理...")
        
        # 1. 转换日期格式
        if 'order_date' in self.df.columns:
            self.df['order_date'] = pd.to_datetime(self.df['order_date'])
            print("  ✓ 日期格式转换完成")
        
        # 2. 处理缺失值
        missing_before = self.df.isnull().sum().sum()
        if missing_before > 0:
            print(f"  ⚠️ 发现 {missing_before} 个缺失值")
            # 删除关键字段缺失的行
            self.df = self.df.dropna(subset=['order_id', 'user_id', 'product_name'])
            # 填充数量字段
            self.df['quantity'] = self.df['quantity'].fillna(1)
            print(f"  ✓ 缺失值处理完成")
        
        # 3. 删除重复订单
        duplicates = self.df.duplicated(subset=['order_id']).sum()
        if duplicates > 0:
            print(f"  ⚠️ 发现 {duplicates} 条重复订单")
            self.df = self.df.drop_duplicates(subset=['order_id'])
            print(f"  ✓ 重复数据删除完成")
        
        # 4. 计算总金额
        if 'total' not in self.df.columns:
            self.df['total'] = self.df['price'] * self.df['quantity']
            print("  ✓ 总金额计算完成")
        
        # 5. 提取时间特征
        self.df['year'] = self.df['order_date'].dt.year
        self.df['month'] = self.df['order_date'].dt.month
        self.df['day'] = self.df['order_date'].dt.day
        self.df['weekday'] = self.df['order_date'].dt.dayofweek
        print("  ✓ 时间特征提取完成")
        
        print("✅ 数据预处理完成\n")
    
    def generate_sample_data(self):
        """生成示例数据"""
        np.random.seed(42)
        
        # 生成1000条订单
        n_orders = 1000
        
        products = ['iPhone 15', 'MacBook Pro', 'iPad', 'AirPods', 'Apple Watch',
                   '小米手机', '华为手机', 'Switch', 'PS5', 'Surface']
        categories = ['手机', '电脑', '平板', '耳机', '手表',
                     '手机', '手机', '游戏机', '游戏机', '电脑']
        cities = ['北京', '上海', '广州', '深圳', '杭州', '成都', '重庆', '西安']
        
        # 生成日期（最近6个月）
        start_date = datetime.now() - timedelta(days=180)
        dates = [start_date + timedelta(days=np.random.randint(0, 180)) 
                for _ in range(n_orders)]
        
        data = {
            'order_id': [f'ORD{str(i).zfill(6)}' for i in range(1, n_orders + 1)],
            'order_date': dates,
            'user_id': np.random.randint(1, 201, n_orders),
            'product_name': np.random.choice(products, n_orders),
            'category': [categories[products.index(p)] for p in np.random.choice(products, n_orders)],
            'price': np.random.randint(1000, 10000, n_orders),
            'quantity': np.random.choice([1, 1, 1, 2, 3], n_orders),  # 大多数订单数量为1
            'city': np.random.choice(cities, n_orders),
        }
        
        self.df = pd.DataFrame(data)
        self.df['total'] = self.df['price'] * self.df['quantity']
        
        # 保存示例数据
        output_dir = Path('data')
        output_dir.mkdir(exist_ok=True)
        self.df.to_csv('data/ecommerce_orders.csv', index=False, encoding='utf-8-sig')
        
        print(f"✅ 已生成 {n_orders} 条示例数据")
        self.preprocess_data()
    
    def analyze_sales_trend(self):
        """销售趋势分析"""
        print("📈 销售趋势分析\n")
        
        # 按月统计销售额
        monthly_sales = self.df.groupby(self.df['order_date'].dt.to_period('M'))['total'].sum()
        
        print("月度销售额（元）:")
        for period, amount in monthly_sales.items():
            print(f"  {period}: ¥{amount:,.0f}")
        
        # 可视化
        plt.figure(figsize=(12, 5))
        
        plt.subplot(1, 2, 1)
        monthly_sales.plot(kind='line', marker='o')
        plt.title('月度销售额趋势')
        plt.xlabel('月份')
        plt.ylabel('销售额（元）')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        
        plt.subplot(1, 2, 2)
        # 按星期几统计
        weekday_sales = self.df.groupby('weekday')['total'].sum()
        weekday_names = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
        weekday_sales.index = [weekday_names[i] for i in weekday_sales.index]
        weekday_sales.plot(kind='bar', color='skyblue')
        plt.title('各星期销售额分布')
        plt.xlabel('星期')
        plt.ylabel('销售额（元）')
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.savefig('output/sales_trend.png', dpi=300, bbox_inches='tight')
        print("  ✓ 图表已保存: output/sales_trend.png")
        plt.show()
    
    def analyze_user_behavior(self):
        """用户行为分析"""
        print("\n👥 用户行为分析\n")
        
        # 用户购买统计
        user_stats = self.df.groupby('user_id').agg({
            'order_id': 'count',      # 订单数
            'total': 'sum',            # 总消费
            'order_date': ['min', 'max']  # 首次和最后购买时间
        }).round(2)
        
        user_stats.columns = ['订单数', '总消费', '首次购买', '最后购买']
        user_stats['平均客单价'] = (user_stats['总消费'] / user_stats['订单数']).round(2)
        
        # 用户分层
        user_stats['用户等级'] = pd.cut(
            user_stats['总消费'],
            bins=[0, 10000, 30000, float('inf')],
            labels=['普通用户', '重要用户', 'VIP用户']
        )
        
        print("用户分层统计:")
        print(user_stats['用户等级'].value_counts())
        
        print("\nTop 10 高价值用户:")
        top_users = user_stats.nlargest(10, '总消费')[['订单数', '总消费', '平均客单价', '用户等级']]
        print(top_users)
        
        # 可视化
        plt.figure(figsize=(12, 5))
        
        plt.subplot(1, 2, 1)
        user_stats['用户等级'].value_counts().plot(kind='pie', autopct='%1.1f%%')
        plt.title('用户等级分布')
        plt.ylabel('')
        
        plt.subplot(1, 2, 2)
        plt.scatter(user_stats['订单数'], user_stats['总消费'], alpha=0.5)
        plt.xlabel('订单数')
        plt.ylabel('总消费（元）')
        plt.title('用户订单数 vs 总消费')
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('output/user_behavior.png', dpi=300, bbox_inches='tight')
        print("\n  ✓ 图表已保存: output/user_behavior.png")
        plt.show()
    
    def analyze_product_ranking(self):
        """商品热度排名"""
        print("\n🏆 商品热度排名\n")
        
        # 商品销量和销售额
        product_stats = self.df.groupby('product_name').agg({
            'quantity': 'sum',    # 销量
            'total': 'sum',       # 销售额
            'order_id': 'count'   # 订单数
        }).round(2)
        
        product_stats.columns = ['销量', '销售额', '订单数']
        product_stats = product_stats.sort_values('销售额', ascending=False)
        
        print("Top 10 热门商品（按销售额）:")
        print(product_stats.head(10))
        
        # 可视化
        plt.figure(figsize=(12, 6))
        
        top_10 = product_stats.head(10)
        x = range(len(top_10))
        
        plt.bar(x, top_10['销售额'], color='steelblue', alpha=0.7, label='销售额')
        plt.xlabel('商品')
        plt.ylabel('销售额（元）')
        plt.title('Top 10 商品销售额')
        plt.xticks(x, top_10.index, rotation=45, ha='right')
        plt.legend()
        plt.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('output/product_ranking.png', dpi=300, bbox_inches='tight')
        print("\n  ✓ 图表已保存: output/product_ranking.png")
        plt.show()
    
    def analyze_regional_distribution(self):
        """地区销售分布"""
        print("\n🗺️ 地区销售分布\n")
        
        # 按城市统计
        city_stats = self.df.groupby('city').agg({
            'total': 'sum',
            'order_id': 'count',
            'user_id': 'nunique'
        }).round(2)
        
        city_stats.columns = ['销售额', '订单数', '用户数']
        city_stats = city_stats.sort_values('销售额', ascending=False)
        
        print("城市销售统计:")
        print(city_stats)
        
        # 可视化
        plt.figure(figsize=(12, 5))
        
        plt.subplot(1, 2, 1)
        city_stats['销售额'].plot(kind='barh', color='coral')
        plt.xlabel('销售额（元）')
        plt.title('各城市销售额')
        plt.grid(axis='x', alpha=0.3)
        
        plt.subplot(1, 2, 2)
        city_stats['用户数'].plot(kind='barh', color='lightblue')
        plt.xlabel('用户数')
        plt.title('各城市用户数')
        plt.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('output/regional_distribution.png', dpi=300, bbox_inches='tight')
        print("\n  ✓ 图表已保存: output/regional_distribution.png")
        plt.show()
    
    def generate_report(self):
        """生成分析报告"""
        print("\n" + "="*60)
        print("📊 电商数据分析报告")
        print("="*60)
        
        print(f"\n数据概况:")
        print(f"  订单总数: {len(self.df):,}")
        print(f"  用户总数: {self.df['user_id'].nunique():,}")
        print(f"  商品总数: {self.df['product_name'].nunique():,}")
        print(f"  销售总额: ¥{self.df['total'].sum():,.2f}")
        print(f"  平均客单价: ¥{self.df['total'].mean():,.2f}")
        print(f"  数据时间范围: {self.df['order_date'].min().date()} 至 {self.df['order_date'].max().date()}")
        
        print("\n" + "="*60)


def main():
    """主函数"""
    # 创建输出目录
    Path('output').mkdir(exist_ok=True)
    
    # 创建分析器
    analyzer = EcommerceAnalyzer('data/ecommerce_orders.csv')
    
    # 生成报告
    analyzer.generate_report()
    
    # 执行分析
    analyzer.analyze_sales_trend()
    analyzer.analyze_user_behavior()
    analyzer.analyze_product_ranking()
    analyzer.analyze_regional_distribution()
    
    print("\n✅ 分析完成！所有图表已保存到 output/ 目录")


if __name__ == '__main__':
    main()
