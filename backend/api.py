import time
from flask import Flask, jsonify, request, send_from_directory

# The following line configures Flask to serve files from the 'frontend' folder
# This makes your HTML, CSS, and JS files available to the browser.
app = Flask(__name__, static_folder='../frontend')

# Your existing imports for algorithms and database
from .database.database import get_problem, get_all_problem_ids, init_db, add_problem
from .problems.knapsack.knapsack_model import KnapsackProblem, KnapsackItem
from .problems.knapsack.knapsack_loader import load_from_db
from .algorithms.greedy import greedy_knapsack
from .algorithms.dynamic_programming import dp_knapsack
from .algorithms.backtracking import backtracking_knapsack
from .algorithms.branch_and_bound import branch_and_bound_knapsack

# Map algorithm names to their functions
ALGORITHMS = {
    'greedy': greedy_knapsack,
    'dp': dp_knapsack,
    'backtracking': backtracking_knapsack,
    'branch_and_bound': branch_and_bound_knapsack
}

# Simple helper function to run an algorithm and time it
def run_algorithm(algorithm_func, problem_data):
    problem = load_from_db(problem_data)
    start_time = time.time()
    solution, value = algorithm_func(problem)
    runtime = time.time() - start_time
    return solution, value, runtime

# NEW ROUTE: This serves the index.html file for the main URL.
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# This route serves the other static files (CSS and JS)
@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/api/problems', methods=['GET'])
def list_problems():
    """Returns a list of all available problem IDs."""
    problem_ids = get_all_problem_ids()
    return jsonify(problem_ids)

@app.route('/api/run_algorithm', methods=['POST'])
def run_algorithm_api():
    """Runs a specified algorithm on a specified problem."""
    data = request.get_json()
    problem_id = data.get('problemId')
    algorithm_name = data.get('algorithm')
    
    if not problem_id or not algorithm_name:
        return jsonify({"error": "Missing problem ID or algorithm name"}), 400
    
    if algorithm_name not in ALGORITHMS:
        return jsonify({"error": "Invalid algorithm name"}), 400
        
    problem_data = get_problem(problem_id)
    if not problem_data:
        return jsonify({"error": "Problem not found"}), 404
        
    solution, value, runtime = run_algorithm(ALGORITHMS[algorithm_name], problem_data)
    
    return jsonify({
        "solution": solution,
        "totalValue": value,
        "runtime": f"{runtime:.6f}"
    })

# Run this to initialize the database and add a sample problem
# You can comment this out after the first run
def setup_initial_data():
    init_db()
    
    # Add a sample knapsack problem
    items = [
        {'value': 10, 'weight': 20},
        {'value': 30, 'weight': 50},
        {'value': 25, 'weight': 30},
        {'value': 50, 'weight': 70},
        {'value': 45, 'weight': 40},
        {'value': 35, 'weight': 60},
        {'value': 5, 'weight': 15},
        {'value': 60, 'weight': 25},
        {'value': 20, 'weight': 55},
        {'value': 70, 'weight': 65},
        {'value': 15, 'weight': 10},
        {'value': 40, 'weight': 30}
    ]
    add_problem(150, items)

if __name__ == '__main__':
    setup_initial_data()
    app.run(debug=True)


# import time
# from flask import Flask, jsonify, request, send_from_directory
# from flask_cors import CORS

# app = Flask(__name__, static_folder='../frontend')
# CORS(app)

# # All necessary imports from sub-packages
# from .database.database import get_problem, get_all_problem_ids, init_db, add_problem
# from .problems.knapsack.knapsack_loader import load_from_db
# from .algorithms.greedy import greedy_knapsack
# from .algorithms.dynamic_programming import dp_knapsack
# from .algorithms.backtracking import backtracking_knapsack
# from .algorithms.branch_and_bound import branch_and_bound_knapsack

# ALGORITHMS = {
#     'greedy': greedy_knapsack, 'dp': dp_knapsack,
#     'backtracking': backtracking_knapsack, 'branch_and_bound': branch_and_bound_knapsack
# }

# def run_algorithm(algorithm_func, problem_data):
#     problem = load_from_db(problem_data)
#     start_time = time.time()
#     solution, value = algorithm_func(problem)
#     runtime = time.time() - start_time
#     return solution, value, runtime

# # NEW: Route to list all problems (for the dropdown)
# @app.route('/api/problems', methods=['GET'])
# def list_problems():
#     problem_ids = get_all_problem_ids()
#     return jsonify(problem_ids)

# # NEW: Route to run ALL algorithms for comparison
# @app.route('/api/run_comparison', methods=['POST'])
# def run_comparison_api():
#     data = request.get_json()
#     problem_id = data.get('problemId')

#     try:
#         problem_id = int(problem_id)
#     except (TypeError, ValueError):
#         return jsonify({"error": "Invalid problem ID format"}), 400

#     problem_data = get_problem(problem_id)
#     if not problem_data:
#         return jsonify({"error": f"Problem with ID {problem_id} not found"}), 404

#     results = []
#     for name, func in ALGORITHMS.items():
#         solution, value, runtime = run_algorithm(func, problem_data)
#         results.append({
#             "algorithm": name, "solution": solution,
#             "totalValue": value, "runtime": f"{runtime:.6f}"
#         })

#     best_result = max(results, key=lambda x: x['totalValue'])

#     return jsonify({
#         "results": results,
#         "best_algorithm": best_result['algorithm']
#     })

# # Root Route: Serves index.html
# @app.route('/')
# def serve_index():
#     return send_from_directory(app.static_folder, 'index.html')

# # Static Route: Serves CSS, JS
# @app.route('/<path:filename>')
# def serve_static(filename):
#     return send_from_directory(app.static_folder, filename)

# # Data Setup Function (Needed to populate database)
# def setup_initial_data():
#     init_db()
    
#     # Problem 1 (Complex)
#     items_1 = [
#         {'value': 10, 'weight': 20}, {'value': 30, 'weight': 50}, {'value': 25, 'weight': 30},
#         {'value': 50, 'weight': 70}, {'value': 45, 'weight': 40}, {'value': 35, 'weight': 60},
#         {'value': 5, 'weight': 15}, {'value': 60, 'weight': 25}, {'value': 20, 'weight': 55},
#         {'value': 70, 'weight': 65}, {'value': 15, 'weight': 10}, {'value': 40, 'weight': 30}
#     ]
#     add_problem(150, items_1)

#     # Problem 2 (Greedy Test)
#     items_2 = [
#         {'value': 60, 'weight': 20}, {'value': 100, 'weight': 50}, {'value': 120, 'weight': 50}
#     ]
#     add_problem(100, items_2)
    
#     # Problem 3 (Simple)
#     items_3 = [
#         {'value': 10, 'weight': 20}, {'value': 20, 'weight': 10}, {'value': 30, 'weight': 15}
#     ]
#     add_problem(30, items_3)

# if __name__ == '__main__':
#     setup_initial_data()
#     app.run(debug=True, host='0.0.0.0', port=5000)