import os
import argparse

parser = argparse.ArgumentParser(description="文件转换")
parser.add_argument("source", type=str, help="输入文件")
parser.add_argument("target", type=str, help="输入文件")
args = parser.parse_args()
source = args.source
target = args.target

for filename in os.listdir(source):
    if not filename.endswith(".txt"):
        continue
    source_file = os.path.join(source, filename)
    target_file = os.path.join(target, filename)
    if not os.path.exists(target_file):
        print(f"目标文件无效: {target_file}")
        continue
    with open(source_file, "r", encoding="utf-8") as source_stream, open(
        target_file, "r", encoding="utf-8"
    ) as target_stream:
        source_lines = [x if ":++++:" not in x else x.split(":++++:")[1] for x in [
            line.strip() for line in source_stream.readlines() if line.strip()
        ]]
        target_lines = [x if ":++++:" not in x else x.split(":++++:")[1] for x in [
            line.strip() for line in target_stream.readlines() if line.strip()
        ]]
        if sorted(list(set(source_lines))) != sorted(list(set(target_lines))):
            print(f"文件 {filename} 匹配失败")
            source_set = set(source_lines)
            target_set = set(target_lines)
            print(target_set - source_set)
            print(source_set - target_set)
