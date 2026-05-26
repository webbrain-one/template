#include <memory>
#include <string>
#include <iostream>
#include <functional>

#include "serve/data.h"
#include "serve/engine.h"
#include "serve/request.h"
#include "tvm/ffi/string.h"
#include "tvm/ffi/optional.h"

using namespace tvm::ffi;
using namespace tvm::runtime;
using namespace mlc::llm::serve;

int main() {
    // cpu cuda metal vulkan
    std::string engine_config_json = R"({
    "model":"",
    "model_lib":""
    })";
    FRequestStreamCallback callback = [](const Array<RequestStreamOutput> &delta_tokens) {
        for (const auto &token : delta_tokens) {
            // std::cout << token;
            std::flush(std::cout);
        }
        return true;
    };

    try {
        Device device;
        device.device_type = DLDeviceType::kDLCPU;
        device.device_id = 0;
        auto result = Engine::Create(engine_config_json, device, callback, {});
        std::cout << "[引擎创建成功]" << std::endl;
        std::string prompt = "你好，介绍一下自己！";
        std::cout << "User: " << prompt << std::endl;
        std::cout << "Assistant: ";
        auto engine = result.Unwrap();
        String id = "01";
        Array<Data> prompts{TextData(prompt)};
        engine.reloaded_engine->AddRequest(Request(
            id,
            prompts,
            engine.default_generation_cfg
        ));
        while (!engine.reloaded_engine->Empty()) {
            engine.reloaded_engine->Step();
        }
        engine.reloaded_engine->Reset();
        std::cout << "[会话结束]" << std::endl;
    }
    catch (const std::exception &e) {
        std::cerr << "错误: " << e.what() << std::endl;
        return 1;
    }
    return 0;
}
