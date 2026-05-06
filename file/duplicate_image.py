import os
import cv2
import numpy as np
import argparse

from skimage.metrics import structural_similarity as ssim

"""
图片去重
"""

parser = argparse.ArgumentParser(description="图片去重")
parser.add_argument(
    "--source", type=str, default=["./"], help="输入文件路径", nargs="+"
)
parser.add_argument(
    "--suffix",
    type=str,
    default=[".gif", ".png", ".jpg", ".jpeg"],
    help="输入文件后缀: .gif .png .jpg .jpeg",
    nargs="+",
)
parser.add_argument("--hist_limit", type=float, default=0.8, help="输入HIST比较阈值")
parser.add_argument("--ssim_limit", type=float, default=0.2, help="输入SSIM比较阈值")
args = parser.parse_args()
source = list(set(args.source))
suffix = list(set(args.suffix))
hist_limit = args.hist_limit
ssim_limit = args.ssim_limit


def hist_similarity(path):
    # mat = cv2.imread(path)
    buf = np.fromfile(path, dtype=np.uint8)
    mat = cv2.imdecode(buf, cv2.IMREAD_COLOR)
    mat = cv2.resize(mat, (320, 180))
    hsv = cv2.cvtColor(mat, cv2.COLOR_BGR2HSV)
    hist = cv2.calcHist([hsv], [0, 1], None, [180, 256], [0, 180, 0, 256])
    cv2.normalize(hist, hist, 0, 1, cv2.NORM_MINMAX)
    return hist


def ssim_similarity(path_source, path_target):
    mat_source = cv2.imdecode(np.fromfile(path_source, dtype=np.uint8), 0)
    mat_target = cv2.imdecode(np.fromfile(path_target, dtype=np.uint8), 0)
    mat_source = cv2.resize(mat_source, (320, 180))
    mat_target = cv2.resize(mat_target, (320, 180))
    return round(ssim(mat_source, mat_target), 4)


file_list = {}


def similarity(key, path):
    hist = hist_similarity(path)
    for other_key, other_path_hist in file_list.items():
        if key == other_key:
            continue
        for other_path, other_hist in other_path_hist:
            hist_value = round(cv2.compareHist(hist, other_hist, cv2.HISTCMP_CORREL), 4)
            if hist_value > hist_limit:
                ssim_value = ssim_similarity(path, other_path)
                if ssim_value > ssim_limit:
                    print(f"""图片比较相似:
{key} | {other_key}
{path} | {other_path}
{ssim_value} | {hist_value}
""")
    if key not in file_list:
        file_list[key] = []
    file_list[key].append((path, hist))


def list_file(key, path):
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            if any(filename.endswith(value) for value in suffix):
                similarity(key, file_path)
        elif os.path.isdir(file_path):
            if len(os.listdir(file_path)) == 0:
                print(f"空文件夹: {file_path}")
                continue
            list_file(key, file_path)
        else:
            print(f"未知文件类型: {filename}")


for path in source:
    for filename in os.listdir(path):
        # 系统保护文件
        if filename == "System Volume Information":
            continue
        file_path = os.path.join(path, filename)
        if os.path.isdir(file_path):
            list_file(filename, file_path)
