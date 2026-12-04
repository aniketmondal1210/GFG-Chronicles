# Column With Maximum Number of Zeros

## Problem Description

Given a square binary matrix `mat[][]` of size $N \times N$ consisting only of `0`s and `1`s, find the 0-based index of the column that contains the **maximum number of `0`s**.

- If multiple columns tie for the maximum number of `0`s, return the index of the **leftmost** column (smallest column index).
- If no column contains any `0` (all entries in the matrix are `1`), return `-1`.

---

## Examples

### Example 1
- **Input:** `mat[][] = [[0, 0, 0], [1, 0, 1], [0, 1, 1]]`
- **Output:** `0`
- **Explanation:**
  - Column `0` has two `0`s (`mat[0][0]`, `mat[2][0]`).
  - Column `1` has two `0`s (`mat[0][1]`, `mat[1][1]`).
  - Column `2` has one `0` (`mat[0][2]`).
  - Columns `0` and `1` tie with `2` zeros, and column `0` is leftmost.

### Example 2
- **Input:** `mat[][] = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]`
- **Output:** `-1`
- **Explanation:** Every cell is `1`, so no column contains any `0`.

---

## Constraints

- $1 \le \text{mat.size()} \le 10^3$
- $0 \le \text{mat}[i][j] \le 1$

---
