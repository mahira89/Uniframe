from .knapsack_model import KnapsackItem, KnapsackProblem

def load_from_db(problem_data):
    items = []
    for item_data in problem_data['items']:
        items.append(KnapsackItem(item_data['value'], item_data['weight']))
    return KnapsackProblem(problem_data['capacity'], items)