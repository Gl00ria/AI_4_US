### PTH

- Default storage format for **PyTorch**.
- Security Risk: Because it's being loaded using a _VM_ with a punch of instructions & it can easily take over your machine. Something locally for yourself? good... But never from the internet.

---

### Safetensors

- HuggingFace's Standard.
- Replaces **PTH**
- Uses JSON fields
- Supports **Lazy Loading**
- Supports **Quantization**

---

### ONNX

- **Portability:** Export Once then it runs on Inference Engines
- Compatible with (PyTorch & TensorFlow)

---

### GGUF

- The Defacto for local inference
- Heavily Optimized
