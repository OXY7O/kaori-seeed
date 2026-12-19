#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mapfile -d '' sources < <(git ls-files -z -- 'firmware/*.c' 'firmware/*.cpp' 'firmware/*.h' 'firmware/*.hpp')
(("${#sources[@]}" > 0)) || { echo "No firmware sources"; exit 1; }
clang-format-18 --dry-run --Werror "${sources[@]}"
cppcheck --enable=warning,performance,portability --error-exitcode=1 --std=c++17 --language=c++ --inline-suppr "${sources[@]}"
