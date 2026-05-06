import os
import sys
import argparse

"""
文件内容去重
"""

parser = argparse.ArgumentParser(description="文件内容去重")
parser.add_argument("filename", type=str, help="输入文件路径")
args = parser.parse_args()
filename = args.filename
if not os.path.exists(filename):
    print(f"文件无效: {filename}")
    sys.exit(0)
print(f"开始排序: {filename}")
with open(filename, "r", encoding="utf-8") as stream:
    lines = stream.readlines()
lines = [line.strip() for line in lines]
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
    os.path.join(os.path.dirname(filename), f"sorted.{os.path.basename(filename)}"),
    "w",
    encoding="utf-8",
) as stream:
    stream.write("\n".join(blocks))
print(f"排序完成: {len(lines)} -> {len(blocks)} 重复数量 {len(lines) - len(blocks)}")
