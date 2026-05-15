import os
import argparse

parser = argparse.ArgumentParser(description="文件转换")
parser.add_argument("file", type=str, help="输入文件")
parser.add_argument("path", type=str, help="输入目录", nargs="+")
args = parser.parse_args()
file = args.file
path = list(set(args.path))

filename_list = []

for v in path:
    for root, dirs, files in os.walk(v):
        for filename in dirs:
            filename_list.append(filename)
        for filename in files:
            filename_list.append(os.path.splitext(filename)[0])

print(f"共 {len(filename_list)} 个文件")


def check_filename(filename):
    global filename_list
    if not any(filename.lower() == v.lower() for v in filename_list):
        return False
    return True


with open(file, "r", encoding="utf-8") as stream:
    for line in stream.readlines():
        line = line.strip()
        if not line:
            continue
        line_list = line.split(":++++:")
        if len(line_list) == 1:
            if not check_filename(line_list[0]):
                print(f"丢失文件: {line}")
        else:
            if not check_filename(line_list[-1]):
                print(f"丢失文件: {line}")
