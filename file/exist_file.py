import os
import argparse

"""
文件存在校验
"""

parser = argparse.ArgumentParser(description="文件存在校验")
parser.add_argument("file", type=str, default="file.txt", help="输入文件路径")
parser.add_argument("path", type=str, default=["./"], help="输入文件目录", nargs="+")
parser.add_argument("--prefix", type=str, default="：", help="输入文件前缀")

args = parser.parse_args()
file = args.file
path = list(set(args.path))
prefix = args.prefix


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_list.append(filename)
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            continue
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


file_line = []
file_list = []
miss_count = 0

with open(file, "r", encoding="utf-8") as stream:
    file_line = stream.readlines()
    file_line = [x[x.rfind(prefix) + len(prefix):] if prefix in x else x for x in file_line]

for v in path:
    list_file(v)

for line in file_line:
    line = line.strip()
    if any((line.lower() == x.lower() or line.lower() in x.lower() or x.lower() in line.lower()) for x in file_list):
        continue
    miss_count += 1
    print(f"缺失文件: {line}")

print("-" * 32)
print(f"缺失文件数量: {miss_count}")
