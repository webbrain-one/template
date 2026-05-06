import os
import sys
import argparse

"""
查找太大文件
"""

parser = argparse.ArgumentParser(description="查找太大文件")
parser.add_argument("--size", type=float, default=3, help="输入最大文件大小（GB）")
parser.add_argument(
    "--source", type=str, default=["./"], help="输入目录路径", nargs="+"
)
args = parser.parse_args()
size = args.size * (1024 ** 3)
source = list(set(args.source))


def format_file_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024**2:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024**3:
        return f"{size_bytes / (1024**2):.2f} MB"
    else:
        return f"{size_bytes / (1024**3):.2f} GB"

file_count = 0
total_size = 0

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
                print(f"太大文件: {filename} = {format_file_size(file_size)}")
            continue
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


for path in source:
    list_file(path)

print(f"共 {file_count} 个太大文件 共 {format_file_size(total_size)}")
