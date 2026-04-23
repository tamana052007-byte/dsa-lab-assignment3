import random
import time

# -----------------------------
# Sorting Algorithms
# -----------------------------

# Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Merge Sort
def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


# Quick Sort
def partition(arr, low, high):
    pivot = arr[(low + high) // 2]   # middle pivot
    i = low
    j = high

    while i <= j:
        while arr[i] < pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

    return i


def quick_sort(arr, low, high):
    if low < high:
        index = partition(arr, low, high)

        quick_sort(arr, low, index - 1)
        quick_sort(arr, index, high)

    return arr

def quick_sort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)

        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)

    return arr


# -----------------------------
# Timing Function
# -----------------------------
def measure_time(sort_function, arr, quick=False):
    copied_arr = arr.copy()

    start_time = time.perf_counter()

    if quick:
        sort_function(copied_arr, 0, len(copied_arr) - 1)
    else:
        sort_function(copied_arr)

    end_time = time.perf_counter()

    return (end_time - start_time) * 1000  # milliseconds


# -----------------------------
# Dataset Generator
# -----------------------------
def generate_datasets():
    random.seed(42)

    sizes = [1000, 5000, 10000]
    datasets = {}

    for size in sizes:
        random_list = [random.randint(1, 100000) for _ in range(size)]

        datasets[("Random", size)] = random_list
        datasets[("Sorted", size)] = sorted(random_list)
        datasets[("Reverse Sorted", size)] = sorted(random_list, reverse=True)

    return datasets


# -----------------------------
# Correctness Check
# -----------------------------
def correctness_check():
    test_list = [5, 2, 9, 1, 5, 6]
    expected = [1, 2, 5, 5, 6, 9]

    insertion_result = insertion_sort(test_list.copy())
    merge_result = merge_sort(test_list.copy())

    quick_result = test_list.copy()
    quick_sort(quick_result, 0, len(quick_result) - 1)

    print("Correctness Check")
    print("--------------------")
    print("Original:", test_list)
    print("Expected:", expected)
    print("Insertion Sort Correct:", insertion_result == expected)
    print("Merge Sort Correct:", merge_result == expected)
    print("Quick Sort Correct:", quick_result == expected)
    print()


# -----------------------------
# Run Experiments
# -----------------------------
def run_experiments():
    datasets = generate_datasets()

    print("Sorting Performance Analyzer")
    print("=" * 85)

    print(
        f"{'Input Type':<20}{'Size':<10}{'Insertion(ms)':<18}{'Merge(ms)':<18}{'Quick(ms)':<18}"
    )

    print("-" * 85)

    for (input_type, size), data in datasets.items():

        insertion_time = measure_time(insertion_sort, data)
        merge_time = measure_time(merge_sort, data)
        quick_time = measure_time(quick_sort, data, quick=True)

        print(
            f"{input_type:<20}{size:<10}{insertion_time:<18.3f}{merge_time:<18.3f}{quick_time:<18.3f}"
        )


# -----------------------------
# Main Program
# -----------------------------
if __name__ == "__main__":
    correctness_check()
    run_experiments()