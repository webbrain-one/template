import os
import argparse

parser = argparse.ArgumentParser(description="文件转换")
parser.add_argument("path", type=str, help="输入文件")
args = parser.parse_args()
path = args.path

with open(path, "r", encoding="utf-8") as input, open(
    f"{path}.convert", "w", encoding="utf-8"
) as output:
    lines = input.readlines()
    for line in lines:
        line = line.strip()
        line_list = line.split("：")
        if len(line_list) == 1:
            output.write(f"{line}\n")
        else:
            output.write(f"""{"+".join(line_list[:-1])}:+:+:+:{line_list[-1]}\n""")
