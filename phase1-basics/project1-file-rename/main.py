"""
文件批量重命名工具

功能：
1. 模式替换：将文件名中的特定文本替换
2. 添加前缀/后缀
3. 扩展名转换
4. 按序号重命名

作者：Python 学习者
日期：2024
"""

from pathlib import Path
import argparse
import re
from typing import List, Tuple


class FileRenamer:
    """文件重命名类 - 对比 JS 中的 class"""
    
    def __init__(self, directory: str, dry_run: bool = False):
        """
        初始化重命名器
        
        Args:
            directory: 目标目录路径
            dry_run: 是否为预览模式（不实际重命名）
        
        对比 JavaScript:
            constructor(directory, dryRun = false) {
                this.directory = directory;
                this.dryRun = dryRun;
            }
        """
        self.directory = Path(directory)
        self.dry_run = dry_run
        self.operations: List[Tuple[Path, Path]] = []
        
        # 验证目录是否存在
        if not self.directory.exists():
            raise ValueError(f"目录不存在: {self.directory}")
        
        if not self.directory.is_dir():
            raise ValueError(f"不是有效目录: {self.directory}")
    
    def pattern_replace(self, pattern: str, replacement: str, use_regex: bool = False):
        """
        模式替换重命名
        
        Args:
            pattern: 要替换的模式
            replacement: 替换后的文本
            use_regex: 是否使用正则表达式
        
        对比 JavaScript:
            patternReplace(pattern, replacement, useRegex = false) {
                const files = fs.readdirSync(this.directory);
                files.forEach(file => {
                    const newName = useRegex 
                        ? file.replace(new RegExp(pattern), replacement)
                        : file.replace(pattern, replacement);
                });
            }
        """
        for file_path in self.directory.iterdir():
            if not file_path.is_file():
                continue
            
            old_name = file_path.name
            
            # 根据是否使用正则表达式进行替换
            if use_regex:
                new_name = re.sub(pattern, replacement, old_name)
            else:
                new_name = old_name.replace(pattern, replacement)
            
            # 如果名称发生变化，添加到操作列表
            if new_name != old_name:
                new_path = file_path.parent / new_name
                self.operations.append((file_path, new_path))
    
    def add_prefix(self, prefix: str, extension: str = None):
        """
        添加前缀
        
        Args:
            prefix: 要添加的前缀
            extension: 仅处理特定扩展名的文件（可选）
        """
        for file_path in self.directory.iterdir():
            if not file_path.is_file():
                continue
            
            # 如果指定了扩展名，仅处理匹配的文件
            if extension and file_path.suffix.lower() != extension.lower():
                continue
            
            new_name = f"{prefix}{file_path.name}"
            new_path = file_path.parent / new_name
            self.operations.append((file_path, new_path))
    
    def add_suffix(self, suffix: str, extension: str = None):
        """
        添加后缀（在扩展名之前）
        
        Args:
            suffix: 要添加的后缀
            extension: 仅处理特定扩展名的文件（可选）
        """
        for file_path in self.directory.iterdir():
            if not file_path.is_file():
                continue
            
            if extension and file_path.suffix.lower() != extension.lower():
                continue
            
            # 分离文件名和扩展名
            stem = file_path.stem  # 不含扩展名的文件名
            ext = file_path.suffix  # 扩展名
            
            new_name = f"{stem}{suffix}{ext}"
            new_path = file_path.parent / new_name
            self.operations.append((file_path, new_path))
    
    def change_extension(self, old_ext: str, new_ext: str):
        """
        修改文件扩展名
        
        Args:
            old_ext: 原扩展名（如 .txt）
            new_ext: 新扩展名（如 .md）
        """
        # 确保扩展名以点开头
        if not old_ext.startswith('.'):
            old_ext = f'.{old_ext}'
        if not new_ext.startswith('.'):
            new_ext = f'.{new_ext}'
        
        for file_path in self.directory.iterdir():
            if not file_path.is_file():
                continue
            
            if file_path.suffix.lower() == old_ext.lower():
                new_path = file_path.with_suffix(new_ext)
                self.operations.append((file_path, new_path))
    
    def numbered_rename(self, base_name: str, start: int = 1, digits: int = 3):
        """
        按序号重命名文件
        
        Args:
            base_name: 基础文件名
            start: 起始序号
            digits: 序号位数（如 3 表示 001, 002）
        
        示例：
            file_001.txt, file_002.txt, file_003.txt
        """
        files = [f for f in self.directory.iterdir() if f.is_file()]
        files.sort()  # 按名称排序
        
        for index, file_path in enumerate(files, start=start):
            number = str(index).zfill(digits)  # 填充前导零
            ext = file_path.suffix
            new_name = f"{base_name}_{number}{ext}"
            new_path = file_path.parent / new_name
            self.operations.append((file_path, new_path))
    
    def preview(self):
        """预览重命名操作"""
        if not self.operations:
            print("❌ 没有文件需要重命名")
            return
        
        print(f"\n📋 将执行以下重命名操作（共 {len(self.operations)} 个文件）：\n")
        for old_path, new_path in self.operations:
            print(f"  {old_path.name:40} -> {new_path.name}")
        
        print()
    
    def execute(self):
        """执行重命名操作"""
        if not self.operations:
            print("❌ 没有文件需要重命名")
            return
        
        if self.dry_run:
            print("\n🔍 预览模式（不会实际重命名）")
            self.preview()
            return
        
        # 显示预览
        self.preview()
        
        # 确认执行
        confirm = input("❓ 确认执行重命名操作？(y/n): ").strip().lower()
        if confirm != 'y':
            print("❌ 操作已取消")
            return
        
        # 执行重命名
        success_count = 0
        for old_path, new_path in self.operations:
            try:
                old_path.rename(new_path)
                success_count += 1
            except Exception as e:
                print(f"❌ 重命名失败: {old_path.name} -> {e}")
        
        print(f"\n✅ 成功重命名 {success_count}/{len(self.operations)} 个文件")


def main():
    """
    主函数 - 处理命令行参数
    
    对比 JavaScript:
        在 Node.js 中，通常使用 yargs 或 commander 处理命令行参数
        Python 中使用内置的 argparse 模块
    """
    parser = argparse.ArgumentParser(
        description='文件批量重命名工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python main.py --directory ./files --pattern "old" --replacement "new"
  python main.py --directory ./files --prefix "backup_"
  python main.py --directory ./files --old-ext .txt --new-ext .md
  python main.py --directory ./files --numbered --base-name "file"
        """
    )
    
    # 必需参数
    parser.add_argument(
        '--directory', '-d',
        required=True,
        help='要处理的目录路径'
    )
    
    # 重命名模式选项
    parser.add_argument('--pattern', help='要替换的模式')
    parser.add_argument('--replacement', help='替换后的文本')
    parser.add_argument('--regex', action='store_true', help='使用正则表达式')
    
    parser.add_argument('--prefix', help='添加前缀')
    parser.add_argument('--suffix', help='添加后缀')
    
    parser.add_argument('--old-ext', help='要修改的扩展名')
    parser.add_argument('--new-ext', help='新的扩展名')
    
    parser.add_argument('--numbered', action='store_true', help='按序号重命名')
    parser.add_argument('--base-name', default='file', help='序号重命名的基础名称')
    parser.add_argument('--start', type=int, default=1, help='起始序号')
    parser.add_argument('--digits', type=int, default=3, help='序号位数')
    
    parser.add_argument('--extension', help='仅处理特定扩展名的文件')
    parser.add_argument('--dry-run', action='store_true', help='预览模式，不实际重命名')
    
    args = parser.parse_args()
    
    try:
        # 创建重命名器实例
        renamer = FileRenamer(args.directory, dry_run=args.dry_run)
        
        # 根据参数执行相应的重命名操作
        if args.pattern and args.replacement:
            renamer.pattern_replace(args.pattern, args.replacement, args.regex)
        
        elif args.prefix:
            renamer.add_prefix(args.prefix, args.extension)
        
        elif args.suffix:
            renamer.add_suffix(args.suffix, args.extension)
        
        elif args.old_ext and args.new_ext:
            renamer.change_extension(args.old_ext, args.new_ext)
        
        elif args.numbered:
            renamer.numbered_rename(args.base_name, args.start, args.digits)
        
        else:
            parser.print_help()
            return
        
        # 执行重命名
        renamer.execute()
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    """
    Python 的入口点判断
    
    对比 JavaScript:
        if (require.main === module) {
            main();
        }
    """
    exit(main())
