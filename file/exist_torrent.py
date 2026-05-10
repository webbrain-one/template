import os
import hashlib
import argparse
import bencodepy

"""
种子存在校验
"""

parser = argparse.ArgumentParser(description="种子存在校验")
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
        ".rmvb",
        # --
        ".zip",
    ],
    help="输入校验文件后缀",
    nargs="+",
)
args = parser.parse_args()
path = list(set(args.path))
suffix = list(set(args.suffix))


def torrent_info(file_path):
    with open(file_path, "rb") as file:
        raw = file.read()
        data = bencodepy.decode(raw)
    info = data[b"info"]
    name = info[b"name"].decode("utf-8")
    total_size = 0
    if b"length" in info:
        total_size = info[b"length"]
        files = [{"path": [name], "length": total_size}]
    else:
        files = []
        for file in info[b"files"]:
            total_size += file[b"length"]
            path = [v.decode("utf-8") for v in file[b"path"]]
            files.append({"path": path, "length": file[b"length"]})
    comment = data.get(b"comment", b"").decode("utf-8")
    info_hash = hashlib.sha1(bencodepy.encode(info)).hexdigest()
    piece_length = info[b"piece length"]
    announce = data.get(b"announce", b"").decode("utf-8")
    announce_list = [
        x.decode("utf-8") for sublist in data.get(b"announce-list", []) for x in sublist
    ]
    created_by = data.get(b"created by", b"").decode("utf-8")
    creation_date = data.get(b"creation date", 0)
    return {
        "name": name,
        "files": files,
        "comment": comment,
        "info_hash": info_hash,
        "total_size": total_size,
        "piece_length": piece_length,
        "announce": announce,
        "announce_list": announce_list,
        "created_by": created_by,
        "creation_date": creation_date,
    }


def find_exclude(path):
    exclude_count = {}
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith(".torrent"):
                result = torrent_info(os.path.join(root, file))
                for file in result["files"]:
                    filename = file["path"][-1]
                    if not filename.lower().endswith(tuple(suffix)):
                        continue
                    if filename not in exclude_count:
                        exclude_count[filename] = 0
                    exclude_count[filename] += 1
    for filename, count in exclude_count.items():
        if count > 4:
            exclude.append(filename)


def torrent_check(path, torrent_path):
    result = torrent_info(torrent_path)
    file_list = []
    for root, _, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)
            file_list.append((file, os.path.getsize(full_path)))
    miss_file = []
    for file in result["files"]:
        filename = file["path"][-1]
        filesize = file["length"]
        if filename in exclude:
            continue
        if not filename.lower().endswith(tuple(suffix)):
            continue
        if not any((filename == v[0] and filesize == v[1]) for v in file_list):
            miss_file.append((filename, filesize))
    if miss_file:
        print(f"任务名称: {result['name']} 丢失文件数量: {len(miss_file)}")
        print("=" * 32)
        for filename, filesize in miss_file:
            global miss_count
            miss_count += 1
            print(f"丢失文件路径: {filename}")
            print(f"丢失文件大小: {filesize} 字节")
            print("=" * 32)
        print("")


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path) and filename.endswith(".torrent"):
            torrent_check(path, file_path)
            return
        else:
            continue
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            continue
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


exclude = []
miss_count = 0

for v in path:
    find_exclude(v)

for v in path:
    list_file(v)

print("-" * 32)
print(f"缺失文件数量: {miss_count}")
