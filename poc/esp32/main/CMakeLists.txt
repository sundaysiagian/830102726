idf_component_register(SRCS "main.c" "../../kendali/kendali.c" INCLUDE_DIRS "../../kendali" PRIV_REQUIRES driver esp_timer)
if(UJI_QEMU)
    target_compile_definitions(${COMPONENT_LIB} PRIVATE UJI_QEMU)
endif()
