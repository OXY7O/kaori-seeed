idf_component_register(SRCS "main.cpp" PRIV_REQUIRES log esp_common)
target_compile_features(${COMPONENT_LIB} PRIVATE cxx_std_17)
