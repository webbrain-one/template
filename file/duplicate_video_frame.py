import os
import cv2
import time
import argparse

"""
视频帧去重
"""

parser = argparse.ArgumentParser(description="视频帧去重")
parser.add_argument("path", type=str, default=["./"], help="输入文件目录", nargs="+")
parser.add_argument("--frame", type=int, default=8, help="视频提取帧数")
parser.add_argument("--limit", type=int, default=4, help="相同判定帧数")
parser.add_argument("--threshold", type=float, default=0.8, help="输入比较阈值")
parser.add_argument(
    "--suffix",
    type=str,
    default=[".avi", ".flv", ".mp4", ".mkv", ".mov"],
    help="输入文件后缀: .avi .flv .mp4 .mkv .mov",
    nargs="+",
)
args = parser.parse_args()
path = list(set(args.path))
frame = args.frame
limit = args.limit
suffix = list(set(args.suffix))


def mat_hist(mat):
    mat = cv2.resize(mat, (320, 180))
    hsv = cv2.cvtColor(mat, cv2.COLOR_BGR2HSV)
    hist = cv2.calcHist([hsv], [0, 1], None, [180, 256], [0, 180, 0, 256])
    cv2.normalize(hist, hist, 0, 1, cv2.NORM_MINMAX)
    return hist


def file_frame(video_path):
    cap = cv2.VideoCapture()
    cap.open(video_path)
    if not cap.isOpened():
        print(f"无法打开视频: {video_path}")
        return
    global frame
    global file_list
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    total_seconds = (total_frames - fps * 2) / fps
    hist_list = []
    for i in range(frame):
        msec = total_seconds * 1000 / frame * i + 1
        cap.set(cv2.CAP_PROP_POS_MSEC, msec)
        ret, mat = cap.read()
        # cv2.imshow("mat", mat)
        # cv2.waitKey(0)
        if not ret:
            break
        hist_list.append(mat_hist(mat))
    cap.release()
    file_list.append((video_path, hist_list))
    print(f"视频: {video_path} 提取帧数: {len(hist_list)}")
    cap.release()


file_list = []

a_time = time.time()
for v in path:
    for root, _, files in os.walk(v):
        for filename in files:
            file_path = os.path.join(root, filename)
            if filename.lower().endswith(tuple(suffix)):
                file_frame(file_path)
z_time = time.time()
print(f"提取视频帧耗时: {z_time - a_time}")

with open("duplicate_video_frame.log", "w", encoding="utf-8") as stream:
    for i in range(len(file_list)):
        for j in range(i + 1, len(file_list)):
            a_video_path, a_hist_list = file_list[i]
            z_video_path, z_hist_list = file_list[j]
            if os.path.dirname(a_video_path) == os.path.dirname(z_video_path):
                continue
            index = 0
            hist_sum = 0
            for a_hist, z_hist in zip(a_hist_list, z_hist_list):
                hist_value = round(
                    cv2.compareHist(a_hist, z_hist, cv2.HISTCMP_CORREL), 4
                )
                hist_sum += hist_value
                if hist_value > args.threshold:
                    index += 1
            if index >= limit:
                log = f"视频帧比较相似: {index} {(hist_sum / frame):.4f} = {a_video_path} | {z_video_path}"
                print(log)
                stream.write(f"{log}\n")
