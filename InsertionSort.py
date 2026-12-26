import random
import time
import matplotlib.pyplot as plt


def insertion_sort(arr):
    comparisons = 0
    shifts = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break

        arr[j + 1] = key

    return comparisons, shifts


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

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


sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
cases = ["Sorted", "Reverse", "Random"]
results = {case: [] for case in cases}

print("SIZE   CASE       TIME(s)    COMPARISONS    SHIFTS")

for n in sizes:
    random_data = [random.randint(1, 10000) for _ in range(n)]

    data_sets = {
        "Sorted": list(range(n)),
        "Reverse": list(range(n, 0, -1)),
        "Random": random_data
    }

    for case in cases:
        data = data_sets[case].copy()

        start = time.perf_counter()
        comparisons, shifts = insertion_sort(data)
        elapsed = time.perf_counter() - start

        results[case].append(elapsed)
        print(f"{n:<6} {case:<10} {elapsed:<10.6f} {comparisons:<14} {shifts}")


# Compare Insertion Sort with Merge Sort on random data
print("\nMERGE SORT COMPARISON (random data)")
print("SIZE   INSERTION(s)   MERGE(s)")

for n in sizes:
    data = [random.randint(1, 10000) for _ in range(n)]

    start = time.perf_counter()
    insertion_sort(data.copy())
    insertion_time = time.perf_counter() - start

    start = time.perf_counter()
    merge_sort(data.copy())
    merge_time = time.perf_counter() - start

    print(f"{n:<6} {insertion_time:<14.6f} {merge_time:.6f}")


# Plot measured running times
for case in cases:
    plt.plot(sizes, results[case], marker="o", label=case)

# Reference growth curves, scaled to the measured random-case time
linear = [n for n in sizes]
quadratic = [n * n for n in sizes]
scale_linear = results["Random"][-1] / linear[-1]
scale_quadratic = results["Random"][-1] / quadratic[-1]

plt.plot(sizes, [x * scale_linear for x in linear],
         "--", label="O(n) reference")
plt.plot(sizes, [x * scale_quadratic for x in quadratic],
         "--", label="O(n^2) reference")

plt.title("Insertion Sort - Running Time Analysis")
plt.xlabel("Input Size (n)")
plt.ylabel("Running Time (seconds)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("insertion_sort_analysis.png")
plt.show()
