import os
import argparse

"""
查找大文件
"""

parser = argparse.ArgumentParser(description="查找大文件")
parser.add_argument("path", type=str, default=["./"], help="输入目录", nargs="+")
parser.add_argument("--size", type=float, default=3, help="输入大文件大小（GB）")
args = parser.parse_args()
path = list(set(args.path))
size = args.size * (1024**3)


def format_file_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024**2:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024**3:
        return f"{size_bytes / (1024**2):.2f} MB"
    else:
        return f"{size_bytes / (1024**3):.2f} GB"


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            file_size = os.path.getsize(file_path)
            if file_size > size:
                global file_count, total_size
                file_count += 1
                total_size += file_size
                print(f"大文件: {format_file_size(file_size):>10} = {filename}")
            continue
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


file_count = 0
total_size = 0

for v in path:
    list_file(v)

print(f"大文件数量: {file_count} 总大小: {format_file_size(total_size)}")
