cmake_minimum_required(VERSION 3.16)

set(IDF_TARGET "esp32s3" CACHE STRING "KAORI Seeed target")
if(NOT IDF_TARGET STREQUAL "esp32s3")
    message(FATAL_ERROR "KAORI Seeed starter targets ESP32-S3 only")
endif()

include($ENV{IDF_PATH}/tools/cmake/project.cmake)
project(kaori_seeed)

if(NOT IDF_VERSION_MAJOR EQUAL 5 OR NOT IDF_VERSION_MINOR EQUAL 4 OR NOT IDF_VERSION_PATCH EQUAL 5)
    message(FATAL_ERROR "Use the baseline ESP-IDF v5.4.5 toolchain")
endif()
