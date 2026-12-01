def knapsack(parcels, capacity):
    """0/1 Knapsack DP. Returns (chosen, total_weight, total_value, dp_table)."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = int(parcels[i-1]["weight"]), int(parcels[i-1]["value"])
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if w <= cap:
                dp[i][cap] = max(dp[i][cap], v + dp[i-1][cap-w])
    chosen, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            chosen.append(parcels[i-1])
            cap -= int(parcels[i-1]["weight"])
    chosen.reverse()
    return chosen, sum(int(p["weight"]) for p in chosen), sum(int(p["value"]) for p in chosen), dp
