import random
import time
import tracemalloc
import statistics

# ------------------------
# Merge Sort Implementation
# ------------------------
def merge_sort(arr):
    """
    Recursive implementation of Merge Sort.
    Divides the array into halves, sorts each half,
    and merges them back together.
    """
    if len(arr) <= 1:
        return arr  # Base case: single element is already sorted
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # Sort the left half
    right = merge_sort(arr[mid:])  # Sort the right half
    return merge(left, right)

def merge(left, right):
    """
    Merge step: combines two sorted lists into one sorted list.
    """
    result = []
    i = j = 0
    # Compare elements from both lists and add the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Add any remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ------------------------
# Quick Sort Implementation
# ------------------------
def quick_sort(arr):
    """
    Recursive implementation of Quick Sort.
    Uses the middle element as the pivot.
    Partitions the array into elements <, ==, and > pivot,
    then sorts left and right partitions recursively.
    """
    if len(arr) <= 1:
        return arr  # Base case
    pivot = arr[len(arr) // 2]  # Choose middle element as pivot
    left = [x for x in arr if x < pivot]    # Elements smaller than pivot
    middle = [x for x in arr if x == pivot] # Elements equal to pivot
    right = [x for x in arr if x > pivot]   # Elements larger than pivot
    return quick_sort(left) + middle + quick_sort(right)


# ------------------------
# Performance Measurement
# ------------------------
def measure_performance(algorithm, data, trials=3):
    """
    Runs an algorithm on the given dataset multiple times,
    and measures:
      - execution time (in seconds)
      - peak memory usage (in KB)
    Uses tracemalloc to track memory.
    Averages results across 'trials' runs for stability.
    """
    times, mems = [], []
    for _ in range(trials):
        tracemalloc.start()  # Start tracking memory
        start_time = time.perf_counter()
        algorithm(data[:])   # Run algorithm on a COPY of the dataset
        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()   # Stop memory tracking
        times.append(end_time - start_time)
        mems.append(peak / 1024)  # Convert bytes to KB
    # Return average time and memory usage
    return statistics.mean(times), statistics.mean(mems)


# ------------------------
# Experiment Setup
# ------------------------
def run_experiments():
    """
    Generates datasets (sorted, reverse sorted, random) of different sizes.
    Runs Merge Sort and Quick Sort on each dataset.
    Prints execution time and memory usage results.
    """
    sizes = [1000, 5000, 10000]  # Dataset sizes to test
    algorithms = {
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort
    }
    datasets = {
        "Sorted": lambda n: list(range(n)),          # Already sorted data
        "Reverse Sorted": lambda n: list(range(n, 0, -1)),  # Worst case for Quick Sort
        "Random": lambda n: [random.randint(0, n) for _ in range(n)]  # Average case
    }

    # Loop over dataset sizes
    for n in sizes:
        print(f"\n=== Dataset Size: {n} ===")
        # Loop over dataset types
        for ds_name, generator in datasets.items():
            data = generator(n)
            print(f"\n{ds_name} Data:")
            # Run each algorithm on the dataset
            for alg_name, alg_func in algorithms.items():
                time_taken, mem_used = measure_performance(alg_func, data)
                print(f"{alg_name:12s} | Time: {time_taken:.6f} s | Memory: {mem_used:.2f} KB")


# ------------------------
# Run the experiments
# ------------------------
if __name__ == "__main__":
    run_experiments()
