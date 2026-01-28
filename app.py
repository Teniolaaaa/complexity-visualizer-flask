import time
import io
import base64
from flask import Flask, request, jsonify
import matplotlib.pyplot as plt
import numpy as np

# Create the Flask app
app = Flask(__name__)

# --- Algorithm Implementations ---
def bubble_sort(n):
    """
    Simulate bubble sort on a list of n elements.
    This is a slow, O(n^2) algorithm for demonstration.
    """
    arr = list(range(n, 0, -1))
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def linear_search(n):
    """
    Simulate linear search on a list of n elements.
    Always searches for a value not present, so it checks every element.
    """
    arr = list(range(n))
    for i in range(n):
        if arr[i] == -1:
            return i
    return -1

def binary_search(n):
    """
    Simulate binary search on a sorted list of n elements.
    Always searches for a value not present, so it checks log(n) times.
    """
    arr = list(range(n))
    target = -1
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def nested_exponential(n):
    """
    Simulate a nested loop (O(n^2)) for demonstration.
    """
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

# Map user-friendly algorithm names to functions
algo_map = {
    'bubble': bubble_sort,
    'bubblesort': bubble_sort,
    'linear': linear_search,
    'linearsearch': linear_search,
    'binary': binary_search,
    'binarysearch': binary_search,
    'nested': nested_exponential,
    'exponential': nested_exponential,
}

@app.route('/analyze')
def analyze():
    """
    Analyze the time complexity of a selected algorithm.
    Query params:
      - algo: algorithm name (bubble, linear, binary, nested)
      - n: number of elements (int)
      - steps: number of steps (int)
    Returns:
      - JSON with input params, total time, and base64 image of the graph
    """
    algo = request.args.get('algo', 'bubble').lower()
    n = int(request.args.get('n', 1000))
    steps = int(request.args.get('steps', 10))

    # Validate algorithm
    if algo not in algo_map:
        return jsonify({'error': 'Unsupported algorithm'}), 400

    # Prepare n values and measure time for each
    ns = np.linspace(1, n, steps, dtype=int)
    times = []
    start_total = time.time()
    for size in ns:
        start = time.time()
        algo_map[algo](size)
        times.append(time.time() - start)
    total_time = time.time() - start_total

    # Plot the results using matplotlib
    fig, ax = plt.subplots()
    ax.plot(ns, times, marker='o')
    ax.set_title(f'{algo.title()} Complexity')
    ax.set_xlabel('n (input size)')
    ax.set_ylabel('Time (seconds)')
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    plt.close(fig)
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')

    # Return all context and the image as JSON
    return jsonify({
        'algo': algo,
        'n': n,
        'steps': steps,
        'total_time': round(total_time, 6),
        'image_base64': img_base64
    })

# Run the app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
