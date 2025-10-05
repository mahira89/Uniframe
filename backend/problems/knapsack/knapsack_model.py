class KnapsackItem:
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight

    def __repr__(self):
        return f"Item(value={self.value}, weight={self.weight})"

class KnapsackProblem:
    def __init__(self, capacity, items):
        self.capacity = capacity
        self.items = items
        self.num_items = len(items)

    def calculate_value(self, solution):
        total_value = 0
        for i, included in enumerate(solution):
            if included:
                total_value += self.items[i].value
        return total_value

    def calculate_weight(self, solution):
        total_weight = 0
        for i, included in enumerate(solution):
            if included:
                total_weight += self.items[i].weight
        return total_weight

    def is_valid(self, solution):
        return self.calculate_weight(solution) <= self.capacity