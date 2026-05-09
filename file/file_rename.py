import os
import argparse

"""
文件重新命名
"""

parser = argparse.ArgumentParser(description="文件重新命名")
parser.add_argument("path", type=str, default=["./"], help="输入文件目录", nargs="+")
parser.add_argument(
    "--prefix",
    type=str,
    default=["."],
    help="输入文件前缀: .",
    nargs="+",
)
parser.add_argument(
    "--suffix",
    type=str,
    default=[".torrent"],
    help="输入文件后缀: .torrent",
    nargs="+",
)
args = parser.parse_args()
path = list(set(args.path))
prefix = list(set(args.prefix))
suffix = list(set(args.suffix))


def rename(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            if filename.lower().endswith(tuple(suffix)):
                for value in prefix:
                    if filename.startswith(value):
                        target = os.path.join(path, filename[len(value) :])
                        if os.path.exists(target):
                            global rename_fail_count
                            rename_fail_count += 1
                            print(f"重命名文件已存在: {target}")
                            continue
                        global rename_success_count
                        rename_success_count += 1
                        print(f"rename: {filename} -> {target}")
                        os.rename(file_path, target)
                        break
        elif os.path.isdir(file_path):
            rename(file_path)
        else:
            print(f"未知文件类型: {filename}")


rename_fail_count = 0
rename_success_count = 0

for v in path:
    rename(v)

print(f"成功: {rename_success_count} 失败: {rename_fail_count}")
