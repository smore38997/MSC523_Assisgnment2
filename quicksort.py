import random
import time
import tracemalloc
import sys

sys.setrecursionlimit(10000)  

# -------------------------------
# Merge Sort Implementation
# -------------------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# -------------------------------
# Quick Sort Implementation
# -------------------------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


# -------------------------------
# Performance Measurement Helper
# -------------------------------
def measure_performance(sort_func, data):
    tracemalloc.start()
    start_time = time.perf_counter()
    sort_func(list(data))
    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return end_time - start_time, peak / 1024  # time in sec, memory in KB


# -------------------------------
# Generate Test Datasets
# -------------------------------
def generate_datasets(size=5000):
    sorted_data = list(range(size))
    reverse_data = list(range(size, 0, -1))
    random_data = [random.randint(0, size) for _ in range(size)]
    return sorted_data, reverse_data, random_data


# -------------------------------
# Run Experiments
# -------------------------------
def run_experiments():
    sizes = [1000, 5000, 10000]
    results = []
    for n in sizes:
        print(f"\n--- Dataset Size: {n} ---")
        sorted_data, reverse_data, random_data = generate_datasets(n)

        datasets = {
            "Sorted": sorted_data,
            "Reverse Sorted": reverse_data,
            "Random": random_data,
        }

        for dtype, data in datasets.items():
            for algo, func in [("Merge Sort", merge_sort), ("Quick Sort", quick_sort)]:
                time_taken, mem_used = measure_performance(func, data)
                results.append((n, dtype, algo, time_taken, mem_used))
                print(f"{algo:12} | {dtype:14} | Time: {time_taken:.5f}s | Memory: {mem_used:.1f} KB")
    return results


if __name__ == "__main__":
    results = run_experiments()
