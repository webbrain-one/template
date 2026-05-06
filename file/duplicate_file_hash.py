import os
import hashlib
import argparse

"""
文件哈希查找重复文件
"""

parser = argparse.ArgumentParser(description="文件哈希查找重复文件")
parser.add_argument(
    "--source", type=str, default=["./"], help="输入文件路径", nargs="+"
)
parser.add_argument(
    "--suffix",
    type=str,
    default=[".torrent"],
    help="输入文件后缀：.jpg .png .mp4 .mkv .torrent",
    nargs="+",
)
args = parser.parse_args()
source = list(set(args.source))
suffix = list(set(args.suffix))


def get_file_hash(file_path):
    with open(file_path, "rb") as stream:
        hash = hashlib.md5(stream.read()).hexdigest().lower()
    return hash


file_count = 0
duplicate_count = 0
file_hash_group = {}


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            if any(filename.lower().endswith(value) for value in suffix):
                global file_count
                file_count += 1
                size = os.path.getsize(file_path)
                hash = get_file_hash(file_path)
                if hash not in file_hash_group:
                    file_hash_group[hash] = []
                file_hash_group[hash].append((filename, size))
        elif os.path.isdir(file_path):
            if len(os.listdir(file_path)) == 0:
                print(f"空文件夹: {file_path}")
                continue
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


for path in source:
    list_file(path)
for hash, file_list in file_hash_group.items():
    if len(file_list) == 1:
        continue
    duplicate_count += 1
    print(f"hash: {hash}")
    for name, size in file_list:
        print(f"  {size} = {name}")
print(
    f"共 {file_count} 个文件 重复 {duplicate_count} 个 去重后 {file_count - duplicate_count} 个"
)
