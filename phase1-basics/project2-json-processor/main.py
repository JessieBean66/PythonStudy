"""
JSON 数据处理工具

功能：
1. 加载和解析 JSON 数据
2. 数据筛选和转换
3. 数据统计
4. 导出为 JSON/CSV

作者：Python 学习者
日期：2024
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Callable, Optional
import csv


class DataProcessor:
    """
    JSON 数据处理器
    
    对比 JavaScript:
        class DataProcessor {
            constructor(filepath) {
                this.filepath = filepath;
                this.data = this.loadData();
            }
        }
    """
    
    def __init__(self, filepath: str):
        """
        初始化数据处理器
        
        Args:
            filepath: JSON 文件路径
        """
        self.filepath = Path(filepath)
        self.data: List[Dict[str, Any]] = []
        self.original_data: List[Dict[str, Any]] = []  # 保存原始数据
        
        self.load_data()
    
    def load_data(self) -> None:
        """
        加载 JSON 数据
        
        对比 JavaScript:
            loadData() {
                const data = JSON.parse(fs.readFileSync(this.filepath, 'utf8'));
                this.data = data;
            }
        """
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
                self.original_data = self.data.copy()  # 保存副本
                
            if not isinstance(self.data, list):
                # 如果是单个对象，转换为列表
                self.data = [self.data]
                self.original_data = self.data.copy()
                
            print(f"✅ 成功加载 {len(self.data)} 条数据")
            
        except FileNotFoundError:
            print(f"❌ 文件不存在: {self.filepath}")
            raise
        except json.JSONDecodeError as e:
            print(f"❌ JSON 解析错误: {e}")
            raise
        except Exception as e:
            print(f"❌ 加载数据失败: {e}")
            raise
    
    def filter_by_key(self, key: str, value: Any) -> List[Dict[str, Any]]:
        """
        根据键值对筛选数据
        
        Args:
            key: 字段名
            value: 字段值
        
        Returns:
            筛选后的数据列表
        
        对比 JavaScript:
            filterByKey(key, value) {
                return this.data.filter(item => item[key] === value);
            }
        """
        filtered = [item for item in self.data if item.get(key) == value]
        print(f"📊 筛选结果: {len(filtered)} 条数据（{key}={value}）")
        return filtered
    
    def filter_by_condition(self, condition: Callable[[Dict], bool]) -> List[Dict[str, Any]]:
        """
        根据自定义条件筛选数据
        
        Args:
            condition: 条件函数（lambda 或普通函数）
        
        Returns:
            筛选后的数据列表
        
        示例:
            processor.filter_by_condition(lambda x: x.get('age', 0) > 18)
        
        对比 JavaScript:
            filterByCondition(condition) {
                return this.data.filter(condition);
            }
        """
        filtered = [item for item in self.data if condition(item)]
        print(f"📊 筛选结果: {len(filtered)} 条数据")
        return filtered
    
    def transform(self, mapper: Callable[[Dict], Dict]) -> List[Dict[str, Any]]:
        """
        转换数据
        
        Args:
            mapper: 转换函数
        
        Returns:
            转换后的数据列表
        
        示例:
            # 提取特定字段
            processor.transform(lambda x: {'name': x['name'], 'age': x['age']})
        
        对比 JavaScript:
            transform(mapper) {
                return this.data.map(mapper);
            }
        """
        transformed = [mapper(item) for item in self.data]
        print(f"🔄 数据转换完成: {len(transformed)} 条")
        return transformed
    
    def group_by(self, key: str) -> Dict[Any, List[Dict[str, Any]]]:
        """
        按字段分组
        
        Args:
            key: 分组字段
        
        Returns:
            分组后的字典 {key_value: [items]}
        
        对比 JavaScript:
            groupBy(key) {
                return this.data.reduce((groups, item) => {
                    const value = item[key];
                    groups[value] = groups[value] || [];
                    groups[value].push(item);
                    return groups;
                }, {});
            }
        """
        groups: Dict[Any, List[Dict[str, Any]]] = {}
        
        for item in self.data:
            group_value = item.get(key)
            if group_value not in groups:
                groups[group_value] = []
            groups[group_value].append(item)
        
        print(f"📊 分组完成: {len(groups)} 个分组（按 {key}）")
        return groups
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        获取数据统计信息
        
        Returns:
            统计信息字典
        """
        if not self.data:
            return {'count': 0}
        
        stats = {
            'count': len(self.data),
            'fields': list(self.data[0].keys()) if self.data else []
        }
        
        # 统计数值字段
        numeric_fields = []
        for field in stats['fields']:
            values = [item.get(field) for item in self.data if isinstance(item.get(field), (int, float))]
            if values:
                numeric_fields.append({
                    'field': field,
                    'min': min(values),
                    'max': max(values),
                    'avg': sum(values) / len(values),
                    'sum': sum(values)
                })
        
        if numeric_fields:
            stats['numeric_stats'] = numeric_fields
        
        return stats
    
    def print_statistics(self) -> None:
        """打印统计信息"""
        stats = self.get_statistics()
        
        print("\n📊 数据统计信息")
        print("=" * 50)
        print(f"记录数: {stats['count']}")
        print(f"字段数: {len(stats.get('fields', []))}")
        print(f"字段列表: {', '.join(stats.get('fields', []))}")
        
        if 'numeric_stats' in stats:
            print("\n数值字段统计:")
            for stat in stats['numeric_stats']:
                print(f"\n  {stat['field']}:")
                print(f"    最小值: {stat['min']}")
                print(f"    最大值: {stat['max']}")
                print(f"    平均值: {stat['avg']:.2f}")
                print(f"    总和: {stat['sum']}")
        
        print("=" * 50)
    
    def export(self, output_file: str, data: Optional[List[Dict]] = None) -> None:
        """
        导出为 JSON 文件
        
        Args:
            output_file: 输出文件路径
            data: 要导出的数据（默认为当前数据）
        """
        export_data = data if data is not None else self.data
        
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(
                export_data,
                f,
                ensure_ascii=False,  # 支持中文
                indent=2  # 格式化输出
            )
        
        print(f"✅ 数据已导出到: {output_path}")
    
    def export_csv(self, output_file: str, data: Optional[List[Dict]] = None) -> None:
        """
        导出为 CSV 文件
        
        Args:
            output_file: 输出文件路径
            data: 要导出的数据（默认为当前数据）
        """
        export_data = data if data is not None else self.data
        
        if not export_data:
            print("❌ 没有数据可导出")
            return
        
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 获取所有字段（合并所有记录的键）
        fields = set()
        for item in export_data:
            fields.update(item.keys())
        fields = sorted(fields)
        
        with open(output_path, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(export_data)
        
        print(f"✅ 数据已导出到: {output_path}")
    
    def reset(self) -> None:
        """重置为原始数据"""
        self.data = self.original_data.copy()
        print("🔄 数据已重置为原始数据")


def demo():
    """演示功能"""
    print("🎯 JSON 数据处理工具演示\n")
    
    # 创建示例数据
    demo_data = [
        {"id": 1, "name": "张三", "age": 25, "role": "developer", "salary": 15000},
        {"id": 2, "name": "李四", "age": 30, "role": "designer", "salary": 12000},
        {"id": 3, "name": "王五", "age": 28, "role": "developer", "salary": 18000},
        {"id": 4, "name": "赵六", "age": 35, "role": "manager", "salary": 25000},
        {"id": 5, "name": "钱七", "age": 26, "role": "developer", "salary": 16000},
    ]
    
    # 保存示例数据
    demo_file = Path('data/demo_users.json')
    demo_file.parent.mkdir(exist_ok=True)
    with open(demo_file, 'w', encoding='utf-8') as f:
        json.dump(demo_data, f, ensure_ascii=False, indent=2)
    
    # 加载数据
    processor = DataProcessor('data/demo_users.json')
    
    # 1. 筛选开发者
    print("\n1️⃣ 筛选所有开发者:")
    developers = processor.filter_by_key('role', 'developer')
    for dev in developers:
        print(f"  - {dev['name']} (年龄: {dev['age']}, 薪资: {dev['salary']})")
    
    # 2. 筛选年龄大于 27 的员工
    print("\n2️⃣ 筛选年龄 > 27 的员工:")
    seniors = processor.filter_by_condition(lambda x: x.get('age', 0) > 27)
    for person in seniors:
        print(f"  - {person['name']} (年龄: {person['age']})")
    
    # 3. 按角色分组
    print("\n3️⃣ 按角色分组:")
    groups = processor.group_by('role')
    for role, members in groups.items():
        print(f"  {role}: {len(members)} 人")
    
    # 4. 数据转换（仅保留姓名和薪资）
    print("\n4️⃣ 提取姓名和薪资:")
    simplified = processor.transform(lambda x: {
        'name': x['name'],
        'salary': x['salary']
    })
    for item in simplified:
        print(f"  - {item['name']}: ¥{item['salary']}")
    
    # 5. 统计信息
    processor.print_statistics()
    
    # 6. 导出数据
    processor.export('output/processed_data.json', developers)
    processor.export_csv('output/developers.csv', developers)
    
    print("\n✅ 演示完成！")


if __name__ == '__main__':
    """
    Python 入口点
    
    对比 JavaScript:
        if (require.main === module) {
            demo();
        }
    """
    demo()
