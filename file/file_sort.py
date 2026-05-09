import os
import sys
import argparse

"""
文件内容去重排序
"""

parser = argparse.ArgumentParser(description="文件内容去重排序")
parser.add_argument("path", type=str, help="输入文件或目录")
parser.add_argument(
    "--suffix",
    type=str,
    default=[".txt"],
    help="输入文件后缀: .txt",
    nargs="+",
)
args = parser.parse_args()
path = args.path
suffix = list(set(args.suffix))


def sort_file(file):
    if not os.path.isfile(file):
        return
    filename = os.path.basename(file)
    if filename.startswith("sorted."):
        return
    if not filename.lower().endswith(tuple(suffix)):
        return
    print("-" * 32)
    with open(file, "r", encoding="utf-8") as stream:
        lines = stream.readlines()
    lines = [line.strip() for line in lines]
    if not lines:
        print(f"文件为空: {file}")
        return
    else:
        print(f"排序文件: {file}")
    blocks = []
    current_block = []
    for line in lines:
        if line == "":
            if current_block:
                blocks += sorted(list(set(current_block)))
                blocks.append("")
                current_block = []
        else:
            current_block.append(line)
    if current_block:
        blocks += sorted(list(set(current_block)))
        current_block = []
    with open(
        os.path.join(os.path.dirname(file), f"sorted.{filename}"),
        "w",
        encoding="utf-8",
    ) as stream:
        stream.write("\n".join(blocks))
    print(
        f"行数变化: {len(lines)} -> {len(blocks)} 剩余行数: {len(blocks)} 重复行数: {len(lines) - len(blocks)}"
    )


if os.path.isfile(path):
    sort_file(path)
elif os.path.isdir(path):
    for filename in os.listdir(path):
        sort_file(os.path.join(path, filename))
else:
    print(f"路径无效: {path}")
print("-" * 32)
