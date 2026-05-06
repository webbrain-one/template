import os
import re
import argparse

"""
文件名称查找重复文件
"""

parser = argparse.ArgumentParser(description="文件名称查找重复文件")
parser.add_argument(
    "--source", type=str, default=["./"], help="输入文件路径", nargs="+"
)
parser.add_argument(
    "--check_suffix",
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
parser.add_argument(
    "--uknow_suffix",
    type=str,
    default=[
        # --
        ".gif",
        ".png",
        ".jpg",
        ".jpeg",
        # --
        ".avi",
        ".flv",
        ".mp4",
        ".mkv",
        ".mov",
        # --
        ".ass",
        ".srt",
        ".txt",
        ".pdf",
        ".doc",
        ".docx",
        ".zip",
        ".torrent",
    ],
    help="输入已知文件后缀",
    nargs="+",
)
args = parser.parse_args()
source = list(set(args.source))
check_suffix = list(set(args.check_suffix))
uknow_suffix = list(set(args.uknow_suffix + args.check_suffix))


def get_file_name(filename):
    ret = re.split(
        r"[_\s\,\.\-\+\=\*\!\#\$\%\[\]\<\>\{\}\(\)、！，。【】《》（）]", filename
    )
    ret = sorted(ret)
    suffix = os.path.splitext(filename)[1].lower()
    if suffix not in uknow_suffix:
        print(f"未知文件类型: {filename}")
    if suffix not in check_suffix:
        return None
    return f"{''.join(ret)}"


file_count = 0
duplicate_count = 0
file_list_group = {}


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            true_file_name = get_file_name(filename)
            if true_file_name is not None:
                global file_count
                file_count += 1
                size = os.path.getsize(file_path)
                if true_file_name not in file_list_group:
                    file_list_group[true_file_name] = []
                file_list_group[true_file_name].append((filename, size))
        elif os.path.isdir(file_path):
            if len(os.listdir(file_path)) == 0:
                print(f"空文件夹: {file_path}")
                continue
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


for path in source:
    list_file(path)
for true_file_name, file_list in file_list_group.items():
    if len(file_list) == 1:
        continue
    duplicate_count += 1
    print(f"name: {true_file_name}")
    for name, size in file_list:
        print(f"  {size} = {name}")
print(
    f"共 {file_count} 个文件 重复 {duplicate_count} 个 去重后 {file_count - duplicate_count} 个"
)
