import collections

Node = collections.namedtuple('Node', ['level', 'profit', 'weight', 'bound'])

def calculate_bound(node, capacity, items):
    if node.weight >= capacity:
        return 0
    
    bound_value = node.profit
    current_weight = node.weight
    level = node.level + 1
    
    while level < len(items) and current_weight + items[level].weight <= capacity:
        current_weight += items[level].weight
        bound_value += items[level].value
        level += 1
    
    if level < len(items):
        bound_value += (capacity - current_weight) * (items[level].value / items[level].weight)
        
    return bound_value

def branch_and_bound_knapsack(problem):
    items = sorted(problem.items, key=lambda i: i.value / i.weight, reverse=True)
    
    queue = collections.deque()
    
    root = Node(level=-1, profit=0, weight=0, bound=0)
    root = root._replace(bound=calculate_bound(root, problem.capacity, items))
    queue.append(root)
    
    max_profit = 0
    
    while queue:
        node = queue.popleft()
        
        if node.bound > max_profit:
            level = node.level + 1
            
            if level < len(items):
                next_node_with_item = Node(
                    level=level,
                    profit=node.profit + items[level].value,
                    weight=node.weight + items[level].weight,
                    bound=0
                )
                
                if next_node_with_item.weight <= problem.capacity:
                    next_node_with_item = next_node_with_item._replace(
                        bound=calculate_bound(next_node_with_item, problem.capacity, items)
                    )
                    
                    if next_node_with_item.bound > max_profit:
                        max_profit = max(max_profit, next_node_with_item.profit)
                        queue.append(next_node_with_item)
                
                next_node_without_item = Node(
                    level=level,
                    profit=node.profit,
                    weight=node.weight,
                    bound=calculate_bound(node, problem.capacity, items)
                )
                
                if next_node_without_item.bound > max_profit:
                    queue.append(next_node_without_item)
    
    return None, max_profit