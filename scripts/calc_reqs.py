#
# Rough estimate of memory required to run a model
#
# Quantization examples:
# BF16 / FP16 = 16-bit = 2 bytes
# Q8          = 8-bit  = 1 byte
# Q6          = 6-bit  = 0.75 byte
# Q5          = 5-bit  = 0.625 byte
# Q4          = 4-bit  = 0.5 byte
# Q3          = 3-bit  = 0.375 byte
# Q2          = 2-bit  = 0.25 byte
#


def model_memory_estimate(
    total_params,
    bits_per_parameter,
    num_layers,
    context_tokens=60000,
    kv_cache_gb=None,

    # Example MoE: 3 means 3B active params
    active_params_b=None,

    # If provided, this is more accurate than params * bits
    model_size_gb=18.94, # from the model's card on HF

    vram_gb=8,
    ram_gb=32
):

    #
    # MODEL WEIGHTS
    #
    if model_size_gb is not None:
        weights_gb = model_size_gb
        size_source = "GGUF file size"
    else:
        weights_gb = (
            total_params
            * bits_per_parameter
            / 8
            / 1e9
        )
        size_source = "parameter estimate"


    #
    # KV CACHE
    #
    # Approximation only.
    # KV cache depends on architecture:
    # layers, KV heads, head dimension, dtype, etc.
    #
    if kv_cache_gb is None:
        kv_cache_gb = (
            num_layers
            * (context_tokens / 8192)
            * 0.01
        )


    total_gb = weights_gb + kv_cache_gb


    #
    # ESTIMATE GPU LAYERS (-ngl)
    #
    # Keep some VRAM for CUDA buffers/runtime
    #
    usable_vram = vram_gb * 0.92

    available_for_layers = (
        usable_vram - kv_cache_gb
    )


    if available_for_layers > 0:

        weight_per_layer = (
            weights_gb / num_layers
        )

        estimated_ngl = int(
            available_for_layers
            / weight_per_layer
        )

        estimated_ngl = min(
            estimated_ngl,
            num_layers
        )

        estimated_ngl = max(
            estimated_ngl,
            0
        )

    else:
        estimated_ngl = 0


    #
    # FIT CHECK
    #
    if total_gb <= vram_gb:
        status = "Fits fully in VRAM"

    elif total_gb <= ram_gb:
        status = (
            "CPU offload required "
            "(partial GPU layers)"
        )

    else:
        status = (
            "Does NOT fit system RAM"
        )


    #
    # OUTPUT
    #
    print("\n========= INPUT =========")

    print(
        f"Total Params: {total_params:,}"
    )

    print(
        f"Layers: {num_layers}"
    )

    print(
        f"Quantization: {bits_per_parameter}-bit"
    )

    print(
        f"Context: {context_tokens:,} tokens"
    )

    print(
        f"GPU VRAM: {vram_gb} GB"
    )

    if active_params_b is None:
        print(
            "Model Type: Dense"
        )
    else:
        print(
            f"Model Type: MoE "
            f"(active params: {active_params_b}B)"
        )


    print("\n===== MEMORY ESTIMATE =====")

    print(
        f"Weights: {weights_gb:.2f} GB "
        f"({size_source})"
    )

    print(
        f"KV Cache: {kv_cache_gb:.2f} GB"
    )

    print(
        f"TOTAL: {total_gb:.2f} GB"
    )


    print("\n===== llama.cpp ESTIMATE =====")

    print(
        f"Suggested -ngl: "
        f"{estimated_ngl}/{num_layers}"
    )


    print("\n===== SYSTEM CHECK =====")

    print(status)

model_memory_estimate(
    vram_gb=8,
    ram_gb=32,
    total_params=26_000_000_000,
    bits_per_parameter=4,
    num_layers=42,
    context_tokens=64000,
    active_params_b=8,


    # If provided, this is more accurate than params * bits
    model_size_gb=14.2, # from the model's card on HF
)
