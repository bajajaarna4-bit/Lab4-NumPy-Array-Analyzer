
# Lab 4 - FPL19: NumPy Array Analyzer

## Project Overview
This project is based on Python programming using the NumPy library. It reads a list of integers, converts them into a NumPy array, performs various array operations, and displays the results.

## Objective
To create a Python program that analyzes a NumPy array using built-in NumPy functions, array slicing, and vectorized operations.

## Requirements
- Python 3.x
- NumPy library

## Installation
Install NumPy using the following command:

```bash
pip install numpy
```

## Program Features
1. Reads the number of elements from the user.
2. Accepts space-separated integers as input.
3. Converts the input into a NumPy array.
4. Displays the maximum element.
5. Displays the minimum element.
6. Calculates and displays the mean.
7. Displays elements at indices 1, 3, 5, etc., using array slicing.
8. Adds 5 to every element using vectorized operations.
9. Displays the updated array.
10. Displays the mean with exactly two decimal places.

## Python Concepts Used
- NumPy arrays
- Array indexing
- Array slicing
- NumPy functions: max(), min(), mean()
- Vectorized operations
- Python input and output
- String formatting

## How to Run the Program

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Install NumPy:

```bash
pip install numpy
```

4. Run the Python file:

```bash
python numpy_array_analyzer.py
```

5. Enter the number of elements and the space-separated integers when prompted.

## Sample Input

```text
5
1 2 3 4 5
```

## Sample Output

```text
Maximum: 5
Minimum: 1
Mean: 3.00
Elements at indices 1, 3, 5, ...: [2 4]
Updated array: [ 6  7  8  9 10]
```

## Project Files

- `numpy_array_analyzer.py` - Complete Python source code.
- `sample_io.txt` - Three sample input/output test cases.
- `README.md` - Project documentation and instructions.

## Conclusion
This project demonstrates the use of NumPy for numerical data analysis, including calculating statistical values, accessing array elements through slicing, and performing vectorized arithmetic operations.

## Author
FPL19 - Lab 4 Submission
