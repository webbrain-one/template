#include <string>
#include <vector>
#include <iostream>

#include "llama.h"

int main() {
    // https://www.modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct-GGUF/files
    const char* model_path = "D:/download/qwen2.5-0.5b-instruct-q4_k_m.gguf";
    llama_model_params mparams = llama_model_default_params();
    llama_model* model = llama_load_model_from_file(model_path, mparams);
    if (model == nullptr) {
        std::cerr << "加载模型失败" << std::endl;
        return 1;
    }
    const llama_vocab* vocab = llama_model_get_vocab(model);
    llama_context_params cparams = llama_context_default_params();
    cparams.n_ctx = 2048;
    cparams.n_threads = 4;
    llama_context* ctx = llama_init_from_model(model, cparams);
    if (ctx == nullptr) {
        std::cerr << "初始化模型上下文失败" << std::endl;
        llama_model_free(model);
        return 1;
    }
    std::string prompt = "<|im_start|>user\n你好<|im_end|>\n<|im_start|>assistant\n";
    const int n_prompt = -llama_tokenize(vocab, prompt.c_str(), prompt.size(), nullptr, 0, true, true);
    std::vector<llama_token> tokens(n_prompt);
    if (llama_tokenize(vocab, prompt.c_str(), prompt.size(), tokens.data(), tokens.size(), true, true) < 0) {
        std::cerr << "分词失败" << std::endl;
        llama_free(ctx);
        llama_model_free(model);
        return 1;
    }
    auto sparams = llama_sampler_chain_default_params();
    llama_sampler* sampler = llama_sampler_chain_init(sparams);
    llama_sampler_chain_add(sampler, llama_sampler_init_greedy());
    llama_batch batch = llama_batch_get_one(tokens.data(), tokens.size());
    llama_decode(ctx, batch);
    std::cout << "AI: ";
    int n_decode = 0;
    while (true) {
        llama_token id = llama_sampler_sample(sampler, ctx, -1);
        if (llama_vocab_is_eog(vocab, id) || id == 151643) {
            break;
        }
        char buf[128];
        int n = llama_token_to_piece(vocab, id, buf, sizeof(buf), 0, true);
        if (n < 0) {
            std::cerr << "转换token为piece失败" << std::endl;
            break;
        }
        std::string piece(buf, n);
        std::cout << piece;
        fflush(stdout);
        batch = llama_batch_get_one(&id, 1);
        llama_decode(ctx, batch);
        n_decode++;
    }
    std::cout << "\n";
    llama_sampler_free(sampler);
    llama_free(ctx);
    llama_model_free(model);
    return 0;
}