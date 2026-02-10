"""
创建测试文件

用于测试文件重命名工具
"""

from pathlib import Path


def create_test_files():
    """创建一些测试文件"""
    
    # 创建测试目录
    test_dir = Path('test_files')
    test_dir.mkdir(exist_ok=True)
    
    # 创建各种测试文件
    test_files = [
        'old_document.txt',
        'old_report.txt',
        'old_data.csv',
        'project_old_version.py',
        'backup_old_file.txt',
        'image_old.jpg',
        'video_old.mp4',
        'script_v1.js',
        'style_v1.css',
        'config_v1.json',
    ]
    
    for filename in test_files:
        file_path = test_dir / filename
        file_path.write_text(f'这是测试文件: {filename}\n')
    
    print(f"✅ 已创建 {len(test_files)} 个测试文件在 {test_dir}/ 目录下")
    print("\n测试文件列表:")
    for f in sorted(test_dir.iterdir()):
        print(f"  - {f.name}")


if __name__ == '__main__':
    create_test_files()
