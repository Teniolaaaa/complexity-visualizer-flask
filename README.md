# Complexity Visualizer Flask App

Welcome! This project is a simple, interactive web API that helps you visualize and understand the time complexity of classic algorithms.

## What does it do?
You can ask the app to analyze how long it takes to run different algorithms (like bubble sort or binary search) for different input sizes. The app will:
- Run the algorithm for a range of input sizes
- Measure how long each run takes
- Return a JSON response with all your input, the total time, and a base64-encoded image of a graph showing the results

## Supported Algorithms
- **bubble** or **bubblesort**: Bubble Sort (slow, O(n²))
- **linear** or **linearsearch**: Linear Search (O(n))
- **binary** or **binarysearch**: Binary Search (O(log n))
- **nested** or **exponential**: Nested Loops (O(n²))

## How to Use
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the app:**
   ```bash
   python app.py
   ```
3. **Open your browser and visit:**
   ```
   http://localhost:3000/analyze?algo=bubble&n=1000&steps=10
   ```
   - Change `algo`, `n`, and `steps` as you like!

## What does the response look like?
You’ll get a JSON object like this:

```
{
  "algo": "bubble",
  "n": 1000,
  "steps": 10,
  "total_time": 0.123,
  "image_base64": "..."
}
```

## How do I see the graph?
1. Copy the `image_base64` string from the response.
2. Open the file `view_base64_image.html` in your browser.
3. Paste the string into the box and click "Show Image"—your graph will appear!

## Why is this useful?
This tool is great for learning, teaching, or demonstrating how algorithm performance changes as the input size grows. You can easily compare different algorithms and see their growth curves visually.

---
Made with ❤️ using Flask and matplotlib.
