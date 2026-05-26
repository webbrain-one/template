cmake_minimum_required(VERSION 3.25)
project(mlc-chat VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)

# git clone --recursive https://github.com/mlc-ai/mlc-llm.git
# cd mlc-llm
# git submodule update --init --recursive

add_compile_options("$<$<C_COMPILER_ID:MSVC>:/utf-8>")
add_compile_options("$<$<CXX_COMPILER_ID:MSVC>:/utf-8>")
add_compile_options("$<$<CXX_COMPILER_ID:MSVC>:/Zc:__cplusplus>")

add_subdirectory(mlc-llm)

add_executable(${PROJECT_NAME} chat.cpp)
target_link_libraries(${PROJECT_NAME} PRIVATE tvm_runtime tokenizers_cpp mlc_llm_static)
target_include_directories(${PROJECT_NAME}
    PRIVATE
    ${CMAKE_SOURCE_DIR}/mlc-llm/cpp
    ${CMAKE_SOURCE_DIR}/mlc-llm/3rdparty/tvm/include
    ${CMAKE_SOURCE_DIR}/mlc-llm/3rdparty/xgrammar/include
    ${CMAKE_SOURCE_DIR}/mlc-llm/3rdparty/tokenizers-cpp/include
)

# add_custom_command(
#     TARGET ${PROJECT_NAME} POST_BUILD
#     COMMAND ${CMAKE_COMMAND} -E copy_if_different $<TARGET_FILE:tvm_runtime>     $<TARGET_FILE_DIR:${PROJECT_NAME}>
#     COMMAND ${CMAKE_COMMAND} -E copy_if_different $<TARGET_FILE:mlc_llm_static>      $<TARGET_FILE_DIR:${PROJECT_NAME}>
#     COMMAND ${CMAKE_COMMAND} -E copy_if_different $<TARGET_FILE:tokenizers_cpp>  $<TARGET_FILE_DIR:${PROJECT_NAME}>
# )
