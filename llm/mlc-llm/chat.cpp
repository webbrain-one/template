#include <string>
#include <iostream>

#include "mlc/llm.h"

int main() {
    // 1. 模型目录与编译好的库
    std::string model_dir = "./qwen2.5-0.5b-instruct-q4f16_1-MLC";
    std::string lib_path = "./libs/qwen2.5-0.5b-vulkan.dll";

    // 2. 初始化 ChatModule
    mlc::llm::ChatModule cm;
    if (!cm.LoadModule(lib_path)) {
        std::cerr << "Load module failed\n";
        return 1;
    }
    if (!cm.InitModel(model_dir)) {
        std::cerr << "Init model failed\n";
        return 1;
    }

    // 3. Qwen2.5 对话
    std::string prompt = "你好，介绍一下自己";
    std::cout << "User: " << prompt << "\nAssistant: ";

    // 流式生成
    cm.SetPrompt(prompt);
    while (!cm.IsFinished()) {
        std::string piece = cm.GenerateNextPiece();
        std::cout << piece;
        fflush(stdout);
    }
    std::cout << "\n";

    return 0;
}