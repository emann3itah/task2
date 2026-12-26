from time import perf_counter
topics = [
    {"name": "Programming", "hours": 3, "marks": 30},
    {"name": "Math", "hours": 2, "marks": 25},
    {"name": "Database", "hours": 2, "marks": 20},
    {"name": "English", "hours": 1, "marks": 10},
    {"name": "Algorithms", "hours": 4, "marks": 40}
]
available_hours = 6
def solve_dp(topics, hours):
    n = len(topics)
    dp = [[0] * (hours + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for h in range(hours + 1):
            dp[i][h] = dp[i - 1][h]
            if topics[i - 1]["hours"] <= h:
                marks = topics[i - 1]["marks"] + dp[i - 1][h - topics[i - 1]["hours"]]
                dp[i][h] = max(dp[i][h], marks)

    selected = []
    h = hours
    for i in range(n, 0, -1):
        if dp[i][h] != dp[i - 1][h]:
            selected.append(topics[i - 1])
            h -= topics[i - 1]["hours"]

    return dp[n][hours], selected


def solve_naive(topics, index, hours):
    if index == len(topics) or hours == 0:
        return 0

    skip = solve_naive(topics, index + 1, hours)
    take = 0

    if topics[index]["hours"] <= hours:
        take = topics[index]["marks"] + solve_naive(
            topics, index + 1, hours - topics[index]["hours"]
        )

    return max(skip, take)

best_marks, selected_topics = solve_dp(topics, available_hours)
print("STUDY PLAN")
for topic in selected_topics:
    print(topic["name"], "-", topic["hours"], "hours")
print("Total study hours:", sum(t["hours"] for t in selected_topics))
print("Maximum expected marks:", best_marks)
naive_marks = solve_naive(topics, 0, available_hours)
assert best_marks == naive_marks
print("Test passed: DP and Naive give the same answer.")

print("\nPERFORMANCE COMPARISON")
print("Topics | DP Time | Naive Time")
for size in range(2, len(topics) + 1):
    sample = topics[:size]

    start = perf_counter()
    solve_dp(sample, available_hours)
    dp_time = perf_counter() - start

    start = perf_counter()
    solve_naive(sample, 0, available_hours)
    naive_time = perf_counter() - start

    print(size, "|", round(dp_time, 6), "|", round(naive_time, 6))

print("\nDP Time Complexity: O(n * H)")
print("Naive Time Complexity: O(2^n)")
