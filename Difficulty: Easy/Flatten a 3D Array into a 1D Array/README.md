# Flatten 3D NumPy Array

## Problem Description

Given a 3-dimensional NumPy array `arr`, flatten it into a 1-dimensional NumPy array in row-major (`C`) order while preserving the sequence of its elements, and return the resulting 1D array.

---

## Examples

### Example 1
- **Input:** `arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])`
- **Output:** `array([1, 2, 3, 4, 5, 6, 7, 8])`
- **Explanation:** Flattening the $2 \times 2 \times 2$ array in row-major order produces `[1, 2, 3, 4, 5, 6, 7, 8]`.

### Example 2
- **Input:** `arr = np.array([[[10, 20, 30], [40, 50, 60]], [[70, 80, 90], [100, 110, 120]]])`
- **Output:** `array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120])`
- **Explanation:** Flattening the $2 \times 2 \times 3$ array in row-major order preserves all 12 elements in order.

---

## Constraints

- $1 \le \text{dimension sizes} \le 100$ (up to $100 \times 100 \times 100 = 10^6$ elements)
- $-100 \le \text{arr}[i][j][k] \le 100$

---
