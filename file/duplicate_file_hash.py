import os
import hashlib
import argparse

"""
查找文件哈希重复文件
"""

parser = argparse.ArgumentParser(description="查找文件哈希重复文件")
parser.add_argument("path", type=str, default=["./"], help="输入文件目录", nargs="+")
parser.add_argument(
    "--suffix",
    type=str,
    default=[".torrent"],
    help="输入文件后缀: .avi .flv .mp4 .mkv .mov",
    nargs="+",
)
args = parser.parse_args()
path = list(set(args.path))
suffix = list(set(args.suffix))


def file_hash(file_path):
    with open(file_path, "rb") as stream:
        hash = hashlib.md5(stream.read()).hexdigest().lower()
    return hash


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
            hash = file_hash(file_path)
            size = os.path.getsize(file_path)
            if hash not in file_hash_group:
                file_hash_group[hash] = []
            file_hash_group[hash].append((filename, size))
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


file_count = 0
duplicate_file_count = 0
file_hash_group = {}

for v in path:
    list_file(v)

for hash, file_list in file_hash_group.items():
    if len(file_list) == 1:
        continue
    duplicate_file_count += 1
    print(f"hash: {hash}")
    for name, size in file_list:
        print(f"  {size} = {name}")

print(
    f"文件数量: {file_count} 重复文件数量: {duplicate_file_count} 去重后文件数量: {file_count - duplicate_file_count}"
)
