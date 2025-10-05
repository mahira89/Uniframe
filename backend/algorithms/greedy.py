def greedy_knapsack(problem):
    items_with_ratios = []
    for i, item in enumerate(problem.items):
        ratio = item.value / item.weight
        items_with_ratios.append({'index': i, 'ratio': ratio, 'item': item})

    items_with_ratios.sort(key=lambda x: x['ratio'], reverse=True)

    solution = [0] * problem.num_items
    current_weight = 0
    total_value = 0

    for entry in items_with_ratios:
        item = entry['item']
        if current_weight + item.weight <= problem.capacity:
            solution[entry['index']] = 1
            current_weight += item.weight
            total_value += item.value

    return solution, total_value