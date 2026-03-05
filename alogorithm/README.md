# Shell Sort Visualizer (Tkinter)

A Python-based visualization tool for the **Shell Sort** algorithm using the **Tkinter** library. This project provides a dynamic bar chart interface to help developers intuitively understand the "Gap" reduction strategy and the process of interleaved insertion sorts.

## Features

-   **Real-time Visualization**: Watch the bars shift and reorder as the algorithm executes.
-   **Gap Tracking**: The current "Gap" (increment) value is displayed in real-time on the interface.
-   **Color-Coded States**:
    -   **Sky Blue**: Default state for unsorted elements.
    -   **Red**: Highlights elements currently being compared or swapped.
    -   **Light Green**: Indicates that the entire sequence is successfully sorted.
-   **Random Data Generation**: Automatically generates a randomized dataset upon startup.

## Getting Started

### Prerequisites
-   Python 3.x
-   Tkinter (Included in most Python standard distributions. For Linux, you might need to run `sudo apt-get install python3-tk`).

### Installation & Execution
1.  Save the visualization code as `shell_sort_visualizer.py`.
2.  Open your terminal or command prompt and run:
    ```bash
    python shell_sort_visualizer.py
    ```
3.  Click the **"Start Shell Sort"** button in the popup window.

## How it Works

Shell Sort is an optimization of the Insertion Sort algorithm. 
1.  **Grouping**: It splits the list into several sub-lists based on a specific `gap`.
2.  **Local Sort**: Each sub-list is sorted using a standard Insertion Sort.
3.  **Refinement**: The `gap` is gradually reduced until it reaches 1. By the time the `gap` is 1, the list is nearly sorted, making the final pass extremely efficient.

## Configuration

You can customize the visualization by modifying these variables in the script:
- `self.data_count`: Change the number of bars (default is 50).
- `time.sleep(0.05)`: Adjust the animation speed (lower values make it faster).
- `self.width` / `self.height`: Resize the canvas dimensions.

---
*Developed for educational purposes to demonstrate algorithm efficiency.*
