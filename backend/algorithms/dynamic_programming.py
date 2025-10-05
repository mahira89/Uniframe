def dp_knapsack(problem):
    dp = [[0 for _ in range(problem.capacity + 1)] for _ in range(problem.num_items + 1)]

    for i in range(1, problem.num_items + 1):
        item = problem.items[i-1]
        for w in range(1, problem.capacity + 1):
            if item.weight <= w:
                dp[i][w] = max(item.value + dp[i-1][w - item.weight], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
    
    solution = [0] * problem.num_items
    w = problem.capacity
    for i in range(problem.num_items, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            solution[i-1] = 1
            w -= problem.items[i-1].weight
    
    return solution, dp[problem.num_items][problem.capacity]