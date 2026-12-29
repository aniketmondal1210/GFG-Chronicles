# Design Hash Map (`MyMap`)

## Problem Description

Implement a `MyMap` class supporting key-value integer mappings with the following operations:

- `insert(int x, int y)`: Insert `(x, y)` into the map, or update `x`'s value to `y` if `x` already exists.
- `get(int x)`: Return the value associated with key `x`, or `-1` if absent.
- `size()`: Return the current number of entries in the map.
- `remove(int x)`: Remove key `x` if present; otherwise leave the map unchanged.

Queries are provided in numeric form:
- `[1, x, y]` $\rightarrow$ `insert(x, y)`
- `[2, x]` $\rightarrow$ `get(x)`
- `[3]` $\rightarrow$ `size()`
- `[4, x]` $\rightarrow$ `remove(x)`

---

## Examples

### Example 1
- **Input:** `queries = [[1, 1, 2], [1, 66, 3], [2, 66], [4, 1], [3]]`
- **Output:** `[3, 1]`
- **Explanation:**
  - `insert(1, 2)` $\rightarrow$ `{1: 2}`
  - `insert(66, 3)` $\rightarrow$ `{1: 2, 66: 3}`
  - `get(66)` $\rightarrow$ `3`
  - `remove(1)` $\rightarrow$ `{66: 3}`
  - `size()` $\rightarrow$ `1`

### Example 2
- **Input:** `queries = [[2, 5], [1, 10, 100], [1, 10, 500], [2, 10], [4, 10], [3]]`
- **Output:** `[-1, 500, 0]`
- **Explanation:**
  - `get(5)` $\rightarrow$ `-1`
  - `insert(10, 100)` $\rightarrow$ `{10: 100}`
  - `insert(10, 500)` $\rightarrow$ `{10: 500}`
  - `get(10)` $\rightarrow$ `500`
  - `remove(10)` $\rightarrow$ `{}`
  - `size()` $\rightarrow$ `0`

---

## Constraints

- $1 \le \text{queries.size()} \le 10^3$
- $1 \le \text{queries}[i].\text{size()} \le 3$
- $0 \le \text{queries}[i][j] \le 10^3$

---
