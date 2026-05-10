# ComfyUI

* https://docs.comfy.org/zh
* https://docs.comfy.org/zh/development/overview
* https://docs.comfy.org/zh/built-in-nodes/overview

https://docs.comfy.org/zh/tutorials/basic/image-to-image

## 安装运行

```
conda activate comfyui
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt
pip install -r manager_requirements.txt
python main.py --enable-manager --listen=0.0.0.0
```

## 参数配置

```
# 环境变量
HF_ENDPOINT=https://hf-mirror.com/
GITHUB_ENDPOINT=https://mirror.ghproxy.com/
```