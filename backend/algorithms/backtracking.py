def backtracking_knapsack(problem):
    best_value = 0
    best_solution = [0] * problem.num_items

    def solve(index, current_weight, current_value, current_solution):
        nonlocal best_value
        nonlocal best_solution

        if index == problem.num_items:
            if current_value > best_value:
                best_value = current_value
                best_solution = list(current_solution)
            return

        if current_weight + problem.items[index].weight <= problem.capacity:
            current_solution[index] = 1
            solve(index + 1, current_weight + problem.items[index].weight, current_value + problem.items[index].value, current_solution)

        current_solution[index] = 0
        solve(index + 1, current_weight, current_value, current_solution)
    
    solve(0, 0, 0, [0] * problem.num_items)
    return best_solution, best_value