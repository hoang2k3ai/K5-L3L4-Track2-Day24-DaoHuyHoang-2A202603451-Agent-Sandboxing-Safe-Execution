# Day24: force llama.cpp to 8 threads (the 6C/12T CPU oversubscribes at 12).
# Loaded via PYTHONPATH; lab/run_lab.py itself is not modified.
try:
    import llama_cpp
    _Orig = llama_cpp.Llama
    if not getattr(_Orig, "_day24_patched", False):
        class Llama(_Orig):
            _day24_patched = True

            def __init__(self, *args, **kwargs):
                kwargs.setdefault("n_threads", 8)
                super().__init__(*args, **kwargs)

        llama_cpp.Llama = Llama
except Exception:
    pass
