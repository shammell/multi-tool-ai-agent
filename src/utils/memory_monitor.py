import tracemalloc
import psutil
import os


def get_memory_usage() -> float:
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)


def check_memory_constraint(max_mb: int = 60) -> bool:
    current = get_memory_usage()
    if current > max_mb:
        raise MemoryError(f"Memory usage {current:.2f}MB exceeds limit {max_mb}MB")
    return True


def start_trace():
    tracemalloc.start()


def stop_trace() -> dict:
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {
        "current_mb": current / (1024 * 1024),
        "peak_mb": peak / (1024 * 1024),
    }
