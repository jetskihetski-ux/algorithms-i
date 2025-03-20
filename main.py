"""
Algorithms I — BCS 309
Sorting, searching, divide & conquer, greedy, and complexity analysis.
"""

import time
import random

# ── Sorting Algorithms ────────────────────────────────────────────────────

def quick_sort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[len(arr) // 2]
    return quick_sort([x for x in arr if x < pivot]) + \
           [x for x in arr if x == pivot] + \
           quick_sort([x for x in arr if x > pivot])

def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    L, R = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    res, i, j = [], 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]: res.append(L[i]); i += 1
        else:             res.append(R[j]); j += 1
    return res + L[i:] + R[j:]

def heap_sort(arr):
    a = arr[:]
    n = len(a)
    def heapify(i, size):
        largest, l, r = i, 2*i+1, 2*i+2
        if l < size and a[l] > a[largest]: largest = l
        if r < size and a[r] > a[largest]: largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            heapify(largest, size)
    for i in range(n//2-1, -1, -1): heapify(i, n)
    for i in range(n-1, 0, -1):
        a[0], a[i] = a[i], a[0]; heapify(0, i)
    return a

def counting_sort(arr, max_val=None):
    if not arr: return arr
    mv = max_val or max(arr)
    count = [0] * (mv + 1)
    for x in arr: count[x] += 1
    return [x for x, c in enumerate(count) for _ in range(c)]

# ── Searching ─────────────────────────────────────────────────────────────

def binary_search(arr, target):
    lo, hi, comparisons = 0, len(arr)-1, 0
    while lo <= hi:
        comparisons += 1
        mid = (lo + hi) // 2
        if arr[mid] == target:   return mid, comparisons
        elif arr[mid] < target:  lo = mid + 1
        else:                    hi = mid - 1
    return -1, comparisons

# ── Greedy Algorithms ─────────────────────────────────────────────────────

def activity_selection(activities):
    """Select max non-overlapping activities. activities = [(start, end, name)]"""
    sorted_acts = sorted(activities, key=lambda x: x[1])
    selected = [sorted_acts[0]]
    for act in sorted_acts[1:]:
        if act[0] >= selected[-1][1]:
            selected.append(act)
    return selected

def fractional_knapsack(capacity, items):
    """items = [(weight, value)]. Returns max value."""
    ratios = sorted(items, key=lambda x: x[1]/x[0], reverse=True)
    total, remaining = 0.0, capacity
    taken = []
    for w, v in ratios:
        if remaining <= 0: break
        take = min(w, remaining)
        total += take * (v / w)
        taken.append((w, v, take))
        remaining -= take
    return total, taken

# ── Divide & Conquer ──────────────────────────────────────────────────────

def max_subarray(arr):
    """Kadane's algorithm — O(n)"""
    max_sum = cur = arr[0]
    start = end = temp_start = 0
    for i in range(1, len(arr)):
        if arr[i] > cur + arr[i]:
            cur = arr[i]; temp_start = i
        else:
            cur += arr[i]
        if cur > max_sum:
            max_sum = cur; start = temp_start; end = i
    return max_sum, arr[start:end+1]

def benchmark(fn, data, label):
    arr = data[:]
    t0 = time.perf_counter()
    fn(arr)
    t1 = time.perf_counter()
    print(f"  {label:<20} {(t1-t0)*1000:.3f} ms")

if __name__ == "__main__":
    data = random.sample(range(10000), 1000)

    print("=== Sorting Benchmark (n=1000) ===")
    benchmark(quick_sort,    data, "Quick Sort")
    benchmark(merge_sort,    data, "Merge Sort")
    benchmark(heap_sort,     data, "Heap Sort")
    benchmark(sorted,        data, "Python built-in")

    print("\n=== Binary Search ===")
    arr = sorted(data)
    for target in [arr[250], arr[750], 99999]:
        idx, comps = binary_search(arr, target)
        print(f"  search({target}): index={idx}  comparisons={comps}")

    print("\n=== Greedy: Activity Selection ===")
    acts = [(1,4,"A"),(3,5,"B"),(0,6,"C"),(5,7,"D"),(3,9,"E"),(5,9,"F"),(6,10,"G"),(8,11,"H"),(8,12,"I"),(2,14,"J")]
    selected = activity_selection(acts)
    print(f"  Selected ({len(selected)}): {[a[2] for a in selected]}")

    print("\n=== Greedy: Fractional Knapsack ===")
    items = [(2,6),(3,10),(5,14),(7,12),(1,5)]
    value, taken = fractional_knapsack(10, items)
    print(f"  Max value: {value:.2f}")

    print("\n=== Max Subarray ===")
    arr2 = [-2,1,-3,4,-1,2,1,-5,4]
    total, sub = max_subarray(arr2)
    print(f"  Array  : {arr2}")
    print(f"  Max sum: {total}  subarray: {sub}")
