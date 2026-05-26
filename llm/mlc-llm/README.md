# mlc-llm

```
# pip install mlc-llm-nightly mlc-ai-nightly -f https://mlc.ai/wheels

https://github.com/mlc-ai/package/releases
mlc_ai_nightly*
mlc_llm_nightly*
pip install --pre mlc_ai_nightly*.whl mlc_llm_nightly*.whl -i https://pypi.tuna.tsinghua.edu.cn/simple

git lfs install
git clone https://atomgit.com/hf_mirrors/Qwen/Qwen2.5-0.5B-Instruct.git

mkdir qwen2.5-0.5b-instruct-q4f16_1-MLC

python -m mlc_llm build         \
  --model Qwen2.5-0.5B-Instruct \
  --target cpu                  \
  --quantization q4f16_1        \
  --output qwen2.5-0.5b-instruct-q4f16_1-MLC
```
