import os
import sys
import argparse

"""
文件存在校验
"""

parser = argparse.ArgumentParser(description="文件存在校验")
parser.add_argument("--file", type=str, default="file.txt", help="输入文件路径")
parser.add_argument("--prefix", type=str, default="：", help="输入文件前缀")
parser.add_argument(
    "--source", type=str, default=["./"], help="输入目录路径", nargs="+"
)
args = parser.parse_args()
file = args.file
prefix = args.prefix
source = list(set(args.source))

file_list = []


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


lines = []
if not os.path.exists(file):
    print(f"文件无效: {file}")
    sys.exit(0)
for path in source:
    list_file(path)
with open(file, "r", encoding="utf-8") as stream:
    lines = stream.readlines()
for line in lines:
    line = line.strip()
    if any(line == x or line in x for x in file_list):
        continue
    if prefix not in line:
        print(f"缺失文件: {line}")
        continue
    line = line[line.rfind(prefix) + len(prefix) :]
    if any(line == x or line in x for x in file_list):
        continue
    print(f"缺失文件: {line}")
