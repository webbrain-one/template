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


with open(file, "r", encoding="utf-8") as stream, open(
    f"{file}.convert", "w", encoding="utf-8"
) as output:
    miss = 0
    total = 0
    for line in stream.readlines():
        total += 1
        line = line.strip()
        if not line:
            output.write("\n")
            continue
        line_list = line.split("：")
        if len(line_list) == 1:
            if not check_filename(line_list[0]):
                miss += 1
                print(f"丢失文件: {line}")
            output.write(f"{line_list[0]}\n")
        else:
            true_filename = False
            for i in range(len(line_list)):
                if check_filename("：".join(line_list[i:])):
                    if i == 0:
                        output.write(
                            f"""{"：".join(line_list[i:])}\n"""
                        )
                    else:
                        output.write(
                            f"""{"+".join(line_list[:i])}:++++:{"：".join(line_list[i:])}\n"""
                        )
                    true_filename = True
                    break
            if not true_filename:
                miss += 1
                print(f"丢失文件: {line}")
                output.write(f"""{"+".join(line_list[:-1])}:++++:{line_list[-1]}\n""")
    print(f"共 {total} 个文件 丢失 {miss} 个文件")
