# Shared, per-process NVIDIA options. No registry or prefix edits.
nvidia_profile_valid() {
    case "$1" in default|nvapi|recommended|recommended-rr|quality|balanced|performance|dlaa|reflex|gl-quality) return 0;; *) return 1;; esac
}
nvidia_profile_nvapi() {
    case "$1" in default|gl-quality) return 1;; *) return 0;; esac
}
nvidia_profile_apply() {
    local profile="$1"
    nvidia_profile_valid "$profile" || return 2
    if nvidia_profile_nvapi "$profile"; then
        unset PROTON_DISABLE_NVAPI
        export PROTON_ENABLE_NVAPI=1 DXVK_ENABLE_NVAPI=1
    fi
    case "$profile" in
      recommended|recommended-rr|quality|balanced|performance|dlaa)
        export DXVK_NVAPI_DRS_NGX_DLSS_SR_OVERRIDE=on
        export DXVK_NVAPI_DRS_NGX_DLSS_SR_OVERRIDE_RENDER_PRESET_SELECTION=render_preset_latest
        ;;
    esac
    case "$profile" in
      recommended-rr)
        export DXVK_NVAPI_DRS_NGX_DLSS_RR_OVERRIDE=on
        export DXVK_NVAPI_DRS_NGX_DLSS_RR_OVERRIDE_RENDER_PRESET_SELECTION=render_preset_latest;;
      quality|balanced|performance|dlaa)
        export DXVK_NVAPI_DRS_NGX_DLSS_SR_MODE="$profile";;
      reflex)
        # Actual installed Proton supports its optional native Vulkan Reflex layer.
        export DXVK_NVAPI_VKREFLEX=1
        ;;
      gl-quality)
        # Only OpenGL consumes these variables; never force AA or clocks.
        export __GL_LOG_MAX_ANISO=4 __GL_SHADER_DISK_CACHE=1
        export __GL_THREADED_OPTIMIZATIONS=1
        ;;
    esac
}
