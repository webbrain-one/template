import os
import sys
import argparse

"""
查找文件大小分布情况
"""

parser = argparse.ArgumentParser(description="查找文件大小分布情况")
parser.add_argument("source", type=str, default=["./"], help="输入目录路径", nargs="+")
args = parser.parse_args()
source = list(set(args.source))

file_count = 0
file_size_distribution = {
    "8-MB": 0,
    "64-MB": 0,
    "512-MB": 0,
    "1-GB": 0,
    "2-GB": 0,
    "3-GB": 0,
    "4-GB": 0,
    "4+GB": 0,
}
file_type_distribution = {
    "文档": 0,
    "图片": 0,
    "视频": 0,
}
file_type_mapping = {
    "文档": [".ass", ".srt", ".txt", ".pdf", ".doc", ".docx", ".zip", ".torrent"],
    "图片": [".gif", ".png", ".jpg", ".jpeg"],
    "视频": [".avi", ".flv", ".mp4", ".mkv", ".mov"],
}


def list_file(path):
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            global file_count
            file_count += 1
            suffix = os.path.splitext(filename)[1].lower()
            bool_file_type = False
            for file_type, suffix_list in file_type_mapping.items():
                if suffix in suffix_list:
                    file_type_distribution[file_type] += 1
                    bool_file_type = True
                    break
            if not bool_file_type:
                print(f"未知文件类型: {suffix}")
                continue
            file_size = os.path.getsize(file_path)
            if file_size < 8 * (1024**2):
                file_size_distribution["8-MB"] += 1
            elif file_size < 64 * (1024**2):
                file_size_distribution["64-MB"] += 1
            elif file_size < 512 * (1024**2):
                file_size_distribution["512-MB"] += 1
            elif file_size < 1024**3:
                file_size_distribution["1-GB"] += 1
            elif file_size < 2 * (1024**3):
                file_size_distribution["2-GB"] += 1
            elif file_size < 3 * (1024**3):
                file_size_distribution["3-GB"] += 1
            elif file_size < 4 * (1024**3):
                file_size_distribution["4-GB"] += 1
            else:
                file_size_distribution["4+GB"] += 1
        elif os.path.isdir(file_path):
            list_file(file_path)
        else:
            print(f"未知文件类型: {filename}")


for path in source:
    list_file(path)
print("-----------------文件大小分布-----------------")
for size, count in file_size_distribution.items():
    print(f"{size:<6}: {count:>4}")
print("-----------------文件类型分布-----------------")
for file_type, count in file_type_distribution.items():
    print(f"{file_type:<6}: {count:>4}")
print("-----------------")
print(f"共 {file_count} 个文件")
