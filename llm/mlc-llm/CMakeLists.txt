cmake_minimum_required(VERSION 3.25)
project(mlc-chat VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)

set(MLC_LLM_BUILD_TESTS OFF CACHE BOOL "")
set(MLC_LLM_BUILD_EXAMPLES OFF CACHE BOOL "")
set(MLC_LLM_INSTALL_STATIC_LIB ON CACHE BOOL "")
set(MLC_LLM_BUILD_PYTHON_MODULE OFF CACHE BOOL "")

set(MLC_LLM_ENABLE_CUDA OFF CACHE BOOL "")
set(MLC_LLM_ENABLE_VULKAN ON CACHE BOOL "")

add_subdirectory(mlc-llm)

add_executable(${PROJECT_NAME} chat.cpp)
target_link_libraries(${PROJECT_NAME} PRIVATE tvm_runtime mlc_llm_static)
target_include_directories(${PROJECT_NAME}
    PRIVATE
    ${CMAKE_SOURCE_DIR}/mlc-llm/include
    ${CMAKE_SOURCE_DIR}/mlc-llm/3rdparty/tvm/include
)
