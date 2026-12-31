# SPDX-License-Identifier: Apache-2.0
"""Pin numerical threads before NumPy loads and record the numerical environment of a scoring run.

Import this module and call ``pin_threads()`` before importing NumPy, SciPy, pandas or any
other numerical library. OpenBLAS, MKL and OpenMP read their thread counts when they load, so a
later pin has no effect on an already loaded library. ``child_environment()`` returns the same
pin for worker processes. ``record()`` observes the loaded libraries without importing new ones.
"""

import os
import platform
import sys
from importlib import metadata

RECORD_VERSION = "1.0.0"
PINNED_THREADS = 1
THREAD_VARIABLES = (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMEXPR_NUM_THREADS",
)
THREADS = dict.fromkeys(THREAD_VARIABLES, str(PINNED_THREADS))
NUMERICAL_MODULES = ("numpy", "scipy", "pandas", "sklearn", "torch", "lightgbm", "numexpr")
# Distribution names of the scoring dependencies whose versions a receipt records.
PACKAGES = ("numpy", "scipy", "pandas", "scikit-learn", "threadpoolctl", "torch", "lightgbm",
            "rdkit", "numexpr", "psutil")

_state = {"pinned": False, "loaded_before_pin": None}


def child_environment(base=None):
    """Return a copy of ``base`` (default ``os.environ``) with every thread variable pinned."""
    return {**(os.environ if base is None else base), **THREADS}


def pin_threads():
    """Pin every thread variable to one thread. Return the numerical modules that were already loaded.

    If a numerical module loaded first, also cap the loaded thread pools at runtime through
    threadpoolctl when it is installed. ``record()`` reports the modules that loaded first.
    """
    os.environ.update(THREADS)
    loaded = sorted(name for name in NUMERICAL_MODULES if name in sys.modules)
    if loaded:
        try:
            from threadpoolctl import threadpool_limits
        except ImportError:
            pass
        else:
            threadpool_limits(limits=PINNED_THREADS)
    if not _state["pinned"]:
        _state.update(pinned=True, loaded_before_pin=loaded)
    return loaded


def _version(distribution):
    try:
        return metadata.version(distribution)
    except metadata.PackageNotFoundError:
        return None


def _threadpools():
    try:
        from threadpoolctl import threadpool_info
    except ImportError:
        return None
    keys = ("user_api", "internal_api", "prefix", "version", "num_threads", "threading_layer", "architecture")
    pools = []
    for pool in threadpool_info():
        entry = {key: pool.get(key) for key in keys}
        # The library file name identifies the build without recording a local path.
        entry["library"] = os.path.basename(pool.get("filepath") or "") or None
        pools.append(entry)
    return sorted(pools, key=lambda pool: (str(pool["user_api"]), str(pool["internal_api"]), str(pool["library"])))


def _build(module):
    """Return the curated build configuration of a loaded NumPy or SciPy, without build paths.

    Return None when the module is not loaded, or when its show_config() cannot return a dictionary
    (NumPy before 1.26, SciPy before 1.11). The receipt schema defines None as "build unavailable";
    the threadpool entries still record the BLAS backend, version and CPU architecture.
    """
    if module not in sys.modules:
        return None
    try:
        config = sys.modules[module].show_config(mode="dicts")
    except TypeError:  # Older releases have no mode argument and only print.
        return None
    compilers = {name: {key: value for key, value in info.items() if key in ("name", "version")}
                 for name, info in config.get("Compilers", {}).items()}
    libraries = {}
    for name in ("blas", "lapack"):
        info = config.get("Build Dependencies", {}).get(name)
        if info:
            libraries[name] = {key: info.get(key) for key in
                               ("name", "found", "version", "detection method", "openblas configuration")
                               if key in info}
    simd = config.get("SIMD Extensions")
    return {
        "compilers": compilers,
        "machine": config.get("Machine Information", {}),
        "blas_lapack": libraries,
        "cpu_dispatch": None if simd is None else {
            "baseline": list(simd.get("baseline", [])),
            "found": list(simd.get("found", [])),
            "not_found": list(simd.get("not found", [])),
        },
    }


def _effective_threads():
    torch = sys.modules.get("torch")
    numexpr = sys.modules.get("numexpr")
    pools = _threadpools()
    return {
        "threadpools": pools,
        "threadpoolctl_available": pools is not None,
        "torch": None if torch is None else {
            "intra_op": int(torch.get_num_threads()),
            "inter_op": int(torch.get_num_interop_threads()),
        },
        "numexpr": None if numexpr is None else int(numexpr.get_num_threads()),
    }


def _cpu_model():
    if sys.platform == "linux":
        try:
            with open("/proc/cpuinfo", encoding="utf-8") as stream:
                for line in stream:
                    if line.startswith("model name"):
                        return line.split(":", 1)[1].strip()
        except OSError:
            pass
    return os.environ.get("PROCESSOR_IDENTIFIER") or platform.processor() or None


def record():
    """Describe the numerical environment of this process for a receipt.

    Call it after scoring, so the effective thread counts describe the libraries the run used.
    """
    affinity = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None
    return {
        "record_version": RECORD_VERSION,
        "requested_threads": PINNED_THREADS,
        "thread_environment": {name: os.environ.get(name) for name in THREAD_VARIABLES},
        "pinned_before_numerical_imports": _state["pinned"] and not _state["loaded_before_pin"],
        "loaded_before_pin": _state["loaded_before_pin"],
        "effective_threads": _effective_threads(),
        "python": {
            "version": platform.python_version(),
            "implementation": sys.implementation.name,
            "compiler": platform.python_compiler(),
            "build": list(platform.python_build()),
        },
        "packages": {name: _version(name) for name in PACKAGES},
        "builds": {name: _build(name) for name in ("numpy", "scipy")},
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "platform": platform.platform(),
            "cpu": _cpu_model(),
            "cpu_count": os.cpu_count(),
            "affinity_cpu_count": affinity,
            "byteorder": sys.byteorder,
        },
    }


if __name__ == "__main__":
    import json

    print(json.dumps(record(), indent=2, sort_keys=True))
