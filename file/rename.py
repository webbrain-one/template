import os
import argparse

"""
文件重新命名
"""

parser = argparse.ArgumentParser(description="文件重新命名")
parser.add_argument(
    "--source", type=str, default=["./"], help="输入文件路径", nargs="+"
)
parser.add_argument(
    "--prefix",
    type=str,
    default=["."],
    help="输入文件前缀：.",
    nargs="+",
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
prefix = list(set(args.prefix))
suffix = list(set(args.suffix))


def rename(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            if any(filename.lower().endswith(value) for value in suffix):
                for value in prefix:
                    if filename.startswith(value):
                        target = os.path.join(path, filename[len(value) :])
                        if os.path.exists(target):
                            print(f"重命名文件已存在: {target}")
                            continue
                        print(f"rename: {filename} -> {target}")
                        os.rename(file_path, target)
                        break
        elif os.path.isdir(file_path):
            if len(os.listdir(file_path)) == 0:
                print(f"空文件夹: {file_path}")
                continue
            rename(file_path)
        else:
            print(f"未知文件类型: {filename}")


for path in source:
    rename(path)
