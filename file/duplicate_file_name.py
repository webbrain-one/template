import os
import re
import argparse

"""
查找文件名称重复文件
"""

parser = argparse.ArgumentParser(description="查找文件名称重复文件")
parser.add_argument("path", type=str, default=["./"], help="输入文件目录", nargs="+")
parser.add_argument(
    "--suffix",
    type=str,
    default=[
        # --
        ".avi",
        ".flv",
        ".mp4",
        ".mkv",
        ".mov",
        # --
        ".zip",
    ],
    help="输入校验文件后缀",
    nargs="+",
)
args = parser.parse_args()
path = list(set(args.path))
suffix = list(set(args.suffix))


def file_name(filename):
    ret = re.split(
        r"[_\s\,\.\-\+\=\*\!\#\$\%\[\]\<\>\{\}\(\)、！，。【】《》（）]", filename
    )
    ret = sorted(ret)
    return f"{''.join(ret)}"


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            if not filename.lower().endswith(tuple(suffix)):
                continue
            global file_count
            file_count += 1
            true_file_name = file_name(filename)
            size = os.path.getsize(file_path)
            if true_file_name not in file_list_group:
                file_list_group[true_file_name] = []
            file_list_group[true_file_name].append((filename, size))
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


file_count = 0
duplicate_file_count = 0
file_list_group = {}

for v in path:
    list_file(v)

for true_file_name, file_list in file_list_group.items():
    if len(file_list) == 1:
        continue
    duplicate_file_count += 1
    print(f"name: {true_file_name}")
    for name, size in file_list:
        print(f"  {size} = {name}")

print(
    f"文件数量: {file_count} 重复文件数量: {duplicate_file_count} 去重后文件数量: {file_count - duplicate_file_count}"
)
